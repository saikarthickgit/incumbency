"""EXT2 DPO (LoRA) for one run. Shared settings from the FROZEN configs/sft_pilot.yaml (model, LoRA, batch 8 prompts, 1 epoch,
warmup 10, linear decay, AdamW, wd 0, clip 1.0, bf16); DPO settings from ext2_methods/configs/methods.yaml.
Loss per pair: -log sigmoid(beta * [(log pi(c) - log ref(c)) - (log pi(r) - log ref(r))]), log-probs summed over the assistant
tokens; reference = the frozen base model (adapter disabled). Step loss = mean over the step's pairs (micro-batches weighted by
their share of pairs). Same file order as SFT (no reshuffle). Writes <out>/train_log.jsonl, run_meta.json, adapter.
Refuses to write into an existing directory. --dry_run: tokenise and print counts only (CPU)."""
import argparse, hashlib, json, math, os, sys, time
import yaml

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def build(tok, recs, max_len):
    from render import prompt_text, target_text   # frozen
    ex = []
    for r in recs:
        p = prompt_text(tok, r["query"], r["available_tools"])
        pi = tok(p).input_ids
        pair = []
        for name in (r["target_tool"], r["rejected_tool"]):
            t = target_text(tok, r["query"], r["available_tools"], name, r["arguments"])
            full = tok(p + t).input_ids
            assert full == pi + tok(t).input_ids, f"tokenisation not additive for {r['prompt_id']}"
            assert len(full) <= max_len
            pair.append(full)
        ex.append((pair[0], pair[1], len(pi)))
    return ex


def seq_logp(model, tok, seqs, plen, torch):
    L = max(len(s) for s in seqs)
    inp = torch.full((len(seqs), L), tok.pad_token_id, dtype=torch.long)
    att = torch.zeros((len(seqs), L), dtype=torch.long)
    for i, s in enumerate(seqs):
        inp[i, :len(s)] = torch.tensor(s); att[i, :len(s)] = 1
    inp, att = inp.cuda(), att.cuda()
    logits = model(input_ids=inp, attention_mask=att).logits
    out = []
    for i, s in enumerate(seqs):
        p = plen[i]
        lp = torch.log_softmax(logits[i, p - 1:len(s) - 1].float(), -1)
        out.append(lp.gather(-1, inp[i, p:len(s)][:, None]).sum())
    return torch.stack(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(root, "configs/sft_pilot.yaml"))
    ap.add_argument("--methods", default=os.path.join(root, "ext2_methods/configs/methods.yaml"))
    ap.add_argument("--data", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--max_steps", type=int, default=0, help="smoke tests only")
    ap.add_argument("--dry_run", action="store_true")
    a = ap.parse_args()
    cfg, mc = yaml.safe_load(open(a.config)), yaml.safe_load(open(a.methods))["dpo"]
    tc = cfg["training"]
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(cfg["model"]["base"])
    recs = [json.loads(l) for l in open(a.data)]
    assert all(r["random_seed"] == a.seed for r in recs)
    ex = build(tok, recs, tc["max_len"])
    n_steps = math.ceil(len(ex) / tc["batch_size"]) * tc["epochs"]
    n_tok = sum(len(c) + len(r) for c, r, _ in ex)
    if a.dry_run:
        print(json.dumps(dict(data=a.data, pairs=len(ex), steps=n_steps, tokens=n_tok)), flush=True); return
    if os.path.exists(a.out):
        sys.exit(f"refusing to write into existing {a.out}")
    import torch
    import torch.nn.functional as Fn
    from transformers import AutoModelForCausalLM, get_linear_schedule_with_warmup
    from peft import LoraConfig, get_peft_model
    torch.manual_seed(a.seed); torch.cuda.manual_seed_all(a.seed)
    model = AutoModelForCausalLM.from_pretrained(cfg["model"]["base"], dtype=torch.bfloat16).cuda()
    model.gradient_checkpointing_enable(); model.enable_input_require_grads()
    lc = tc["lora"]
    model = get_peft_model(model, LoraConfig(r=lc["r"], lora_alpha=lc["alpha"], lora_dropout=lc["dropout"],
                                             target_modules=lc["target_modules"], task_type="CAUSAL_LM"))
    opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=mc["lr"], weight_decay=tc["weight_decay"])
    sch = get_linear_schedule_with_warmup(opt, tc["warmup_steps"], n_steps)
    os.makedirs(a.out)
    log = open(os.path.join(a.out, "train_log.jsonl"), "w")
    t0 = time.time(); step = 0; beta = mc["beta"]; M = mc["micro_pairs"]
    model.train()
    for ep in range(tc["epochs"]):
        for i in range(0, len(ex), tc["batch_size"]):
            b = ex[i:i + tc["batch_size"]]
            st_loss = st_acc = st_margin = 0.0
            for j in range(0, len(b), M):
                mb = b[j:j + M]
                seqs = [c for c, _, _ in mb] + [r for _, r, _ in mb]
                pl = [p for _, _, p in mb] * 2
                with torch.no_grad(), model.disable_adapter():
                    ref = seq_logp(model, tok, seqs, pl, torch)
                pol = seq_logp(model, tok, seqs, pl, torch)
                n = len(mb)
                z = beta * ((pol[:n] - ref[:n]) - (pol[n:] - ref[n:]))
                loss = -Fn.logsigmoid(z).mean()
                (loss * n / len(b)).backward()
                st_loss += loss.item() * n / len(b); st_acc += (z > 0).float().sum().item() / len(b)
                st_margin += z.detach().sum().item() / len(b)
            torch.nn.utils.clip_grad_norm_(model.parameters(), tc["max_grad_norm"])
            opt.step(); sch.step(); opt.zero_grad(set_to_none=True); step += 1
            log.write(json.dumps(dict(step=step, loss=st_loss, reward_acc=st_acc, beta_margin=st_margin, lr=sch.get_last_lr()[0])) + "\n")
            if a.max_steps and step >= a.max_steps:
                break
    log.close()
    model.save_pretrained(a.out)
    secs = time.time() - t0
    n_params = sum(p.numel() for p in model.parameters())
    json.dump(dict(method="dpo", config=a.config, config_sha256=sha(a.config), methods=a.methods, methods_sha256=sha(a.methods),
                   data=a.data, data_sha256=sha(a.data), seed=a.seed, pairs=len(ex), steps=step, tokens_policy=n_tok,
                   gpu_seconds=round(secs, 1), flops_estimate=(6 + 2) * n_params * n_tok, max_steps=a.max_steps,
                   torch=torch.__version__), open(os.path.join(a.out, "run_meta.json"), "w"), indent=1)
    print(f"done {a.out}: {step} steps, {secs:.0f}s")


if __name__ == "__main__":
    main()
