"""LoRA SFT for one pilot run, reading configs/sft_pilot.yaml (frozen). NOT RUN until the protocol is approved.

Usage:
  python train_sft.py --data ../data/s0/offer_unit_convert_A.jsonl --seed 0 --out ../runs/offer_unit_convert_A_s0
  python train_sft.py ... --dry_run     # CPU: tokenise, build batches, check loss masks, print token/step counts; no model
Order: the data file's order (positions already shuffled by generate_data.py with a seed-only permutation), no reshuffle,
so every condition of a seed sees the background items at the same optimizer steps.
Logs: <out>/train_log.jsonl (loss per step, lr), <out>/run_meta.json (config hash, data sha256, tokens, steps,
GPU seconds, FLOPs estimate 6*N_params_active*tokens). Refuses to write into an existing output directory.
"""
import argparse, hashlib, json, math, os, sys, time
import yaml

here = os.path.dirname(os.path.abspath(__file__))
MICRO = 2   # micro-batch size (Deviation 1, 2026-12-12: OOM at 8 prompts per forward pass)


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def build_examples(tok, recs, max_len):
    from render import prompt_text, target_text
    ex = []
    for r in recs:
        p = prompt_text(tok, r["query"], r["available_tools"])
        t = target_text(tok, r["query"], r["available_tools"], r["target_tool"], r["arguments"])
        pi, ti = tok(p).input_ids, tok(t).input_ids
        full = tok(p + t).input_ids
        assert full == pi + ti, f"tokenisation not additive for {r['prompt_id']}"
        assert len(full) <= max_len, f"{r['prompt_id']} longer than max_len"
        ex.append((full, len(pi)))
    return ex


def batches(ex, bs):
    for i in range(0, len(ex), bs):
        yield ex[i:i + bs]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(here, "../configs/sft_pilot.yaml"))
    ap.add_argument("--data", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--dry_run", action="store_true")
    a = ap.parse_args()
    cfg = yaml.safe_load(open(a.config))
    tc = cfg["training"]
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(cfg["model"]["base"])
    recs = [json.loads(l) for l in open(a.data)]
    assert all(r["random_seed"] == a.seed for r in recs), "seed mismatch between data and --seed"
    ex = build_examples(tok, recs, tc["max_len"])
    n_steps = math.ceil(len(ex) / tc["batch_size"]) * tc["epochs"]
    n_tok = sum(len(f) for f, _ in ex)
    n_loss = sum(len(f) - p for f, p in ex)
    if a.dry_run:
        print(json.dumps(dict(data=a.data, items=len(ex), steps=n_steps, tokens=n_tok, loss_tokens=n_loss,
                              max_len=max(len(f) for f, _ in ex)), indent=1))
        return
    if os.path.exists(a.out):
        sys.exit(f"refusing to write into existing {a.out}")
    import torch
    from transformers import AutoModelForCausalLM, get_linear_schedule_with_warmup
    from peft import LoraConfig, get_peft_model
    torch.manual_seed(a.seed)
    torch.cuda.manual_seed_all(a.seed)
    model = AutoModelForCausalLM.from_pretrained(cfg["model"]["base"], dtype=torch.bfloat16).cuda()
    model.gradient_checkpointing_enable()
    model.enable_input_require_grads()
    lc = tc["lora"]
    model = get_peft_model(model, LoraConfig(r=lc["r"], lora_alpha=lc["alpha"], lora_dropout=lc["dropout"],
                                             target_modules=lc["target_modules"], task_type="CAUSAL_LM"))
    opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=tc["lr"],
                            weight_decay=tc["weight_decay"])
    sch = get_linear_schedule_with_warmup(opt, tc["warmup_steps"], n_steps)
    os.makedirs(a.out)
    log = open(os.path.join(a.out, "train_log.jsonl"), "w")
    t0 = time.time()
    model.train()
    step = 0
    for ep in range(tc["epochs"]):
        for b in batches(ex, tc["batch_size"]):
            # Deviation 1 (memory only): the 8-prompt step is processed in micro-batches of MICRO prompts. Each micro-batch's
            # token-mean loss is weighted by its share of the step's loss tokens, so the gradient equals the 8-prompt token-mean.
            n_lab = sum(len(f) - p for f, p in b)
            step_loss = 0.0
            for mb in batches(b, MICRO):
                L = max(len(f) for f, _ in mb)
                inp = torch.full((len(mb), L), tok.pad_token_id, dtype=torch.long)
                lab = torch.full((len(mb), L), -100, dtype=torch.long)
                att = torch.zeros((len(mb), L), dtype=torch.long)
                for i, (f, p) in enumerate(mb):
                    inp[i, :len(f)] = torch.tensor(f); att[i, :len(f)] = 1
                    lab[i, p:len(f)] = torch.tensor(f[p:])          # loss on assistant tokens only
                out = model(input_ids=inp.cuda(), attention_mask=att.cuda(), labels=lab.cuda())
                w = sum(len(f) - p for f, p in mb) / n_lab
                (out.loss * w).backward()
                step_loss += out.loss.item() * w
            torch.nn.utils.clip_grad_norm_(model.parameters(), tc["max_grad_norm"])
            opt.step(); sch.step(); opt.zero_grad(set_to_none=True)
            step += 1
            log.write(json.dumps(dict(step=step, loss=step_loss, lr=sch.get_last_lr()[0])) + "\n")
    log.close()
    model.save_pretrained(a.out)
    secs = time.time() - t0
    n_params = sum(p.numel() for p in model.parameters())
    json.dump(dict(config=a.config, config_sha256=sha(a.config), data=a.data, data_sha256=sha(a.data), seed=a.seed,
                   items=len(ex), steps=step, tokens=n_tok, loss_tokens=n_loss, gpu_seconds=round(secs, 1),
                   flops_estimate=6 * n_params * n_tok, torch=torch.__version__),
              open(os.path.join(a.out, "run_meta.json"), "w"), indent=1)
    print(f"done {a.out}: {step} steps, {secs:.0f}s")


if __name__ == "__main__":
    main()
