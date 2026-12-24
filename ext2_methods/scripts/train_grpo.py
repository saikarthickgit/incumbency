"""EXT2 GRPO (LoRA) for one run, on the FROZEN pilot SFT files used as PROMPTS only (labels are used only by the reward).
Shared settings from configs/sft_pilot.yaml (model, LoRA, 8 prompts per step, 1 epoch, warmup 10, linear decay, AdamW, wd 0,
clip 1.0, bf16); GRPO settings from ext2_methods/configs/methods.yaml.
Per step: for each of the 8 prompts, G samples (temperature 1, max_new_tokens 96, stop at <|im_end|>) from the current policy;
reward = frozen executor success (evaluate.execute: parsable call, tool of the query's family, gold arguments);
advantage A = (r - mean_group) / (std_group + 1e-4); loss = -sum_i A_i * sum_t log pi(y_it) / (total generated tokens in step);
one gradient step per batch (on-policy, so no ratio / clipping); no KL penalty.
Logs every sampled call (prompt_id, part, tool called, reward, familiar_offered) to <out>/rollouts.jsonl, so offered,
policy-selected and successful counts of the familiar twin are recorded separately. Refuses to write into an existing dir."""
import argparse, hashlib, json, math, os, re, sys, time
import yaml

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(root, "configs/sft_pilot.yaml"))
    ap.add_argument("--methods", default=os.path.join(root, "ext2_methods/configs/methods.yaml"))
    ap.add_argument("--data", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--max_steps", type=int, default=0, help="smoke tests only")
    a = ap.parse_args()
    cfg, mc = yaml.safe_load(open(a.config)), yaml.safe_load(open(a.methods))["grpo"]
    tc = cfg["training"]
    if os.path.exists(a.out):
        sys.exit(f"refusing to write into existing {a.out}")
    import torch
    from transformers import AutoTokenizer, AutoModelForCausalLM, get_linear_schedule_with_warmup
    from peft import LoraConfig, get_peft_model
    from render import prompt_text            # frozen
    from evaluate import execute, parse_call  # frozen
    tok = AutoTokenizer.from_pretrained(cfg["model"]["base"])
    tok.padding_side = "left"
    recs = [json.loads(l) for l in open(a.data)]
    assert all(r["random_seed"] == a.seed for r in recs)
    G, bs = mc["group_size"], tc["batch_size"]
    n_steps = math.ceil(len(recs) / bs) * tc["epochs"]
    torch.manual_seed(a.seed); torch.cuda.manual_seed_all(a.seed)
    model = AutoModelForCausalLM.from_pretrained(cfg["model"]["base"], dtype=torch.bfloat16).cuda()
    model.gradient_checkpointing_enable(); model.enable_input_require_grads()
    lc = tc["lora"]
    model = get_peft_model(model, LoraConfig(r=lc["r"], lora_alpha=lc["alpha"], lora_dropout=lc["dropout"],
                                             target_modules=lc["target_modules"], task_type="CAUSAL_LM"))
    opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=mc["lr"], weight_decay=tc["weight_decay"])
    sch = get_linear_schedule_with_warmup(opt, tc["warmup_steps"], n_steps)
    end_id = tok.convert_tokens_to_ids("<|im_end|>")
    os.makedirs(a.out)
    log = open(os.path.join(a.out, "train_log.jsonl"), "w")
    rlog = open(os.path.join(a.out, "rollouts.jsonl"), "w")
    t0 = time.time(); step = 0; n_prompt_tok = n_gen_tok = 0
    for ep in range(tc["epochs"]):
        for i in range(0, len(recs), bs):
            b = recs[i:i + bs]
            prompts = [prompt_text(tok, r["query"], r["available_tools"]) for r in b]
            enc = tok(prompts, return_tensors="pt", padding=True).to("cuda")
            model.eval()
            with torch.no_grad():
                gen = model.generate(**enc, do_sample=True, temperature=mc["temperature"], top_p=mc["top_p"],
                                     top_k=0, repetition_penalty=1.0,  # Deviation 1: override Qwen generation_config (top_k 20, rep 1.1)
                                     max_new_tokens=mc["max_new_tokens"], num_return_sequences=G,
                                     eos_token_id=end_id, pad_token_id=tok.pad_token_id)
            model.train()
            P = enc.input_ids.shape[1]
            samples = []   # (prompt ids without left pad, completion ids incl. <|im_end|>, reward, record)
            for k in range(len(b) * G):
                r = b[k // G]
                pid = enc.input_ids[k // G][enc.attention_mask[k // G].bool()].tolist()
                comp = gen[k, P:].tolist()
                if end_id in comp:
                    comp = comp[:comp.index(end_id) + 1]
                else:
                    comp = [t for t in comp if t != tok.pad_token_id]
                text = tok.decode(comp, skip_special_tokens=False)
                call = parse_call(text)
                item = dict(query_family=r["query_family"], gold_args=r["arguments"])
                rew = float(execute(call, item))
                called = (call or {}).get("name") if isinstance(call, dict) else None
                samples.append((pid, comp, rew, r))
                rlog.write(json.dumps(dict(step=step + 1, prompt_id=r["prompt_id"], part=r["part"], query_family=r["query_family"],
                                           called=called, reward=rew, familiar_offered=r["familiar_offered"],
                                           familiar_called=(called is not None and called == r["familiar_tool"]),
                                           gold=r["target_tool"])) + "\n")
            adv = []
            for g in range(len(b)):
                rs = [samples[g * G + j][2] for j in range(G)]
                m = sum(rs) / G; sd = (sum((x - m) ** 2 for x in rs) / G) ** 0.5
                adv += [(x - m) / (sd + 1e-4) for x in rs]
            n_tok = sum(len(s[1]) for s in samples)
            n_gen_tok += n_tok; n_prompt_tok += sum(len(s[0]) for s in samples)
            idx = [k for k in range(len(samples)) if adv[k] != 0.0 and len(samples[k][1]) > 0]
            for j in range(0, len(idx), mc["micro_seqs"]):
                mb = idx[j:j + mc["micro_seqs"]]
                seqs = [samples[k][0] + samples[k][1] for k in mb]
                L = max(len(s) for s in seqs)
                inp = torch.full((len(mb), L), tok.pad_token_id, dtype=torch.long)
                att = torch.zeros((len(mb), L), dtype=torch.long)
                for q, s in enumerate(seqs):
                    inp[q, :len(s)] = torch.tensor(s); att[q, :len(s)] = 1
                inp, att = inp.cuda(), att.cuda()
                logits = model(input_ids=inp, attention_mask=att).logits
                loss = 0.0
                for q, k in enumerate(mb):
                    p, c = len(samples[k][0]), len(samples[k][1])
                    lp = torch.log_softmax(logits[q, p - 1:p + c - 1].float(), -1).gather(-1, inp[q, p:p + c][:, None]).sum()
                    loss = loss - adv[k] * lp
                (loss / max(n_tok, 1)).backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), tc["max_grad_norm"])
            opt.step(); sch.step(); opt.zero_grad(set_to_none=True); step += 1
            log.write(json.dumps(dict(step=step, mean_reward=sum(s[2] for s in samples) / len(samples),
                                      frac_nonzero_adv=len(idx) / len(samples), gen_tokens=n_tok, lr=sch.get_last_lr()[0])) + "\n")
            log.flush(); rlog.flush()
            if a.max_steps and step >= a.max_steps:
                break
    log.close(); rlog.close()
    model.save_pretrained(a.out)
    secs = time.time() - t0
    n_params = sum(p.numel() for p in model.parameters())
    json.dump(dict(method="grpo", config=a.config, config_sha256=sha(a.config), methods=a.methods, methods_sha256=sha(a.methods),
                   data=a.data, data_sha256=sha(a.data), seed=a.seed, prompts=len(recs), group_size=G, steps=step,
                   prompt_tokens_sampled=n_prompt_tok, generated_tokens=n_gen_tok, gpu_seconds=round(secs, 1),
                   flops_estimate_upper=6 * n_params * (n_prompt_tok + n_gen_tok), max_steps=a.max_steps, torch=torch.__version__),
              open(os.path.join(a.out, "run_meta.json"), "w"), indent=1)
    print(f"done {a.out}: {step} steps, {secs:.0f}s")


if __name__ == "__main__":
    main()
