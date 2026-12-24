"""EXT6 trainer: frozen scripts/train_sft.py with ONE change to the loss.
On slot items, the offered familiar twin's stem tokens are removed from the softmax denominator (logit = -inf unless the
token is itself the label), so slot items exert no direct downward gradient on them. --exclude none = the frozen loss.
Data, order, LoRA init, optimizer, schedule, micro-batching and weighting are the frozen script's."""
import argparse, json, math, os, sys, time
here = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import yaml
from train_sft import build_examples, batches, sha, MICRO


def stem_ids(tok, name, other):
    """ids of the brand stem as it is tokenised inside a call: the tokens before the '_<suffix>' part shared by both twins"""
    stem, suffix = name.split("_", 1)
    assert other.split("_", 1)[1] == suffix, (name, other)
    pre = '{"name": "'
    enc = tok(pre + name + '", "arguments"', return_offsets_mapping=True)
    a, b = len(pre), len(pre) + len(stem)
    ids = [i for i, (s, e) in zip(enc.input_ids, enc.offset_mapping) if s < b and e > a]
    return ids


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True); ap.add_argument("--data", required=True)
    ap.add_argument("--seed", type=int, required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--exclude", choices=["familiar", "none"], default="familiar")
    ap.add_argument("--max_steps", type=int, default=0, help="checks only"); ap.add_argument("--dry_run", action="store_true")
    a = ap.parse_args()
    cfg = yaml.safe_load(open(a.config)); tc = cfg["training"]
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(cfg["model"]["base"])
    recs = [json.loads(l) for l in open(a.data)]
    assert all(r["random_seed"] == a.seed for r in recs)
    fam, F = os.path.basename(a.data)[len("offer_"):-len(".jsonl")].rsplit("_", 1)[0], None
    from catalog import TWIN_OWNER
    twins = {n for n, f in TWIN_OWNER.items() if f == fam}
    off = [twins & set(r["available_tools"]) for r in recs]
    names = set().union(*off); assert len(names) == 1, names
    name = names.pop(); slot = [bool(o) for o in off]
    assert sum(slot) == 420 and not any(r["target_tool"] == name for r in recs)
    other = (twins - {name}).pop()
    ids, oid = sorted(set(stem_ids(tok, name, other))), sorted(set(stem_ids(tok, other, name)))
    ex = build_examples(tok, recs, tc["max_len"])
    hit = sum(any(t in ids for t in f[p:]) for (f, p), s in zip(ex, slot) if s)
    info = dict(data=a.data, familiar=name, excluded_ids=ids, excluded_tokens=tok.convert_ids_to_tokens(ids), shared_with_challenger=sorted(set(ids) & set(oid)), slot_items=sum(slot),
                slot_items_whose_label_contains_an_excluded_token=hit, exclude=a.exclude)
    if a.dry_run:
        print(json.dumps(info)); return
    if os.path.exists(a.out): sys.exit(f"refusing to write into existing {a.out}")
    n_steps = math.ceil(len(ex) / tc["batch_size"]) * tc["epochs"]
    import torch, torch.nn.functional as Fn
    from transformers import AutoModelForCausalLM, get_linear_schedule_with_warmup
    from peft import LoraConfig, get_peft_model
    torch.cuda.set_per_process_memory_fraction(0.45)   # shared GPU: never take more than ~11 GB
    torch.manual_seed(a.seed); torch.cuda.manual_seed_all(a.seed)
    model = AutoModelForCausalLM.from_pretrained(cfg["model"]["base"], dtype=torch.bfloat16).cuda()
    model.gradient_checkpointing_enable(); model.enable_input_require_grads()
    lc = tc["lora"]
    model = get_peft_model(model, LoraConfig(r=lc["r"], lora_alpha=lc["alpha"], lora_dropout=lc["dropout"],
                                             target_modules=lc["target_modules"], task_type="CAUSAL_LM"))
    opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=tc["lr"], weight_decay=tc["weight_decay"])
    sch = get_linear_schedule_with_warmup(opt, tc["warmup_steps"], n_steps)
    os.makedirs(a.out); log = open(os.path.join(a.out, "train_log.jsonl"), "w"); t0 = time.time(); model.train(); step = 0
    ex_t = torch.tensor(ids).cuda(); rows = [(f, p, s) for (f, p), s in zip(ex, slot)]
    for ep in range(tc["epochs"]):
        for b in batches(rows, tc["batch_size"]):
            n_lab = sum(len(f) - p for f, p, _ in b); step_loss = 0.0
            for mb in batches(b, MICRO):
                L = max(len(f) for f, _, _ in mb)
                inp = torch.full((len(mb), L), tok.pad_token_id, dtype=torch.long)
                lab = torch.full((len(mb), L), -100, dtype=torch.long); att = torch.zeros((len(mb), L), dtype=torch.long)
                for i, (f, p, _) in enumerate(mb):
                    inp[i, :len(f)] = torch.tensor(f); att[i, :len(f)] = 1; lab[i, p:len(f)] = torch.tensor(f[p:])
                logits = model(input_ids=inp.cuda(), attention_mask=att.cuda()).logits
                tgt = lab[:, 1:].cuda(); m = tgt != -100
                lg = logits[:, :-1][m].float(); y = tgt[m]
                if a.exclude == "familiar":
                    s = torch.tensor([x[2] for x in mb]).cuda()[:, None].expand_as(m)[m]          # slot-item positions
                    kill = s[:, None] & (y[:, None] != ex_t[None])                               # keep a token when it is the label
                    mask = torch.zeros_like(lg, dtype=torch.bool); mask[:, ex_t] = kill
                    lg = lg.masked_fill(mask, float("-inf"))
                loss = Fn.cross_entropy(lg, y)
                w = sum(len(f) - p for f, p, _ in mb) / n_lab
                (loss * w).backward(); step_loss += loss.item() * w
            torch.nn.utils.clip_grad_norm_(model.parameters(), tc["max_grad_norm"])
            opt.step(); sch.step(); opt.zero_grad(set_to_none=True); step += 1
            log.write(json.dumps(dict(step=step, loss=step_loss, lr=sch.get_last_lr()[0])) + "\n"); log.flush()
            if a.max_steps and step >= a.max_steps: print("stopped early (check)"); return
    log.close(); model.save_pretrained(a.out)
    info.update(config=a.config, config_sha256=sha(a.config), data_sha256=sha(a.data), seed=a.seed, steps=step,
                gpu_seconds=round(time.time() - t0, 1), torch=torch.__version__)
    json.dump(info, open(os.path.join(a.out, "run_meta.json"), "w"), indent=1); print(f"done {a.out} {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
