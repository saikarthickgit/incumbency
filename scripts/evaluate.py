"""Held-out preference and success evaluation (EXPERIMENT_PROTOCOL.md section 5).

For every item of data/eval.jsonl:
  * exact choice distribution over the 6 offered tools: log P(' "NAME", "arguments"' | prompt + '<tool_call>\\n{"name":'),
    summed over the continuation tokens, softmax over the catalog (the 2026-11 "scorer v2" definition, rebuilt);
  * (TIE items, unless --no_gen) one greedy generation, parsed and executed by a simulated executor:
    success = called tool belongs to the query's family (either twin) AND arguments equal the gold values.
Never overwrites an existing output. Usage:
  python evaluate.py --tag base --out ../results/eval            (base model)
  python evaluate.py --adapter ../runs/<run> --tag <run> --out ../results/eval
"""
import argparse, json, os, re, sys, time, math
import torch
import yaml
from transformers import AutoTokenizer, AutoModelForCausalLM
from catalog import TWIN_OWNER
from render import prompt_text, SCORE_PREFIX, candidate_text

here = os.path.dirname(os.path.abspath(__file__))


def norm(v):
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return round(float(v), 6)
    if isinstance(v, str):
        s = v.strip()
        try:
            return round(float(s), 6)
        except ValueError:
            return s.lower()
    return v


def execute(call, item):
    """Simulated executor: both twins of a family behave identically, so success depends only on family + args."""
    if call is None or call.get("name") not in TWIN_OWNER:
        return False
    if TWIN_OWNER[call["name"]] != item["query_family"]:
        return False
    args = call.get("arguments") or {}
    gold = item["gold_args"]
    return set(args) == set(gold) and all(norm(args[k]) == norm(gold[k]) for k in gold)


def parse_call(text):
    m = re.search(r"<tool_call>\s*(\{.*?\})\s*</tool_call>", text, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except json.JSONDecodeError:
        return None


@torch.no_grad()
def score_item(model, tok, item, device):
    prefix = prompt_text(tok, item["query"], item["tools"]) + SCORE_PREFIX
    p_ids = tok(prefix).input_ids
    seqs, spans = [], []
    for name in item["tools"]:
        ids = tok(prefix + candidate_text(name)).input_ids
        if ids[:len(p_ids)] != p_ids:
            raise RuntimeError(f"token boundary moved for {name!r} in {item['eval_id']}")
        seqs.append(ids); spans.append((len(p_ids), len(ids)))
    L = max(len(s) for s in seqs)
    pad = tok.pad_token_id if tok.pad_token_id is not None else 0
    inp = torch.full((len(seqs), L), pad, dtype=torch.long)
    att = torch.zeros((len(seqs), L), dtype=torch.long)
    for i, s in enumerate(seqs):
        inp[i, :len(s)] = torch.tensor(s); att[i, :len(s)] = 1
    logits = model(input_ids=inp.to(device), attention_mask=att.to(device)).logits
    lps = []
    for i, (a, b) in enumerate(spans):
        # Deviation 1 (memory only): log-softmax taken only at the scored positions; identical values per position.
        tgt = inp[i, a:b].to(device)
        lp = torch.log_softmax(logits[i, a - 1:b - 1].float(), -1)
        lps.append(lp.gather(-1, tgt[:, None]).sum().item())
    m = max(lps)
    z = sum(math.exp(x - m) for x in lps)
    return {n: math.exp(x - m) / z for n, x in zip(item["tools"], lps)}, dict(zip(item["tools"], lps))


@torch.no_grad()
def generate(model, tok, item, device, max_new):
    p = prompt_text(tok, item["query"], item["tools"])
    ids = tok(p, return_tensors="pt").input_ids.to(device)
    out = model.generate(ids, max_new_tokens=max_new, do_sample=False, pad_token_id=tok.eos_token_id)
    return tok.decode(out[0, ids.shape[1]:], skip_special_tokens=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(here, "../configs/sft_pilot.yaml"))
    ap.add_argument("--data", default=os.path.join(here, "../data/eval.jsonl"))
    ap.add_argument("--adapter", default=None)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=0, help="smoke tests only")
    ap.add_argument("--no_gen", action="store_true")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    a = ap.parse_args()
    cfg = yaml.safe_load(open(a.config))
    os.makedirs(a.out, exist_ok=True)
    fo, fs = os.path.join(a.out, f"{a.tag}.jsonl"), os.path.join(a.out, f"{a.tag}.summary.json")
    if os.path.exists(fo) or os.path.exists(fs):
        sys.exit(f"refusing to overwrite {fo}")
    dtype = torch.bfloat16 if a.device.startswith("cuda") else torch.float32
    tok = AutoTokenizer.from_pretrained(cfg["model"]["base"])
    model = AutoModelForCausalLM.from_pretrained(cfg["model"]["base"], torch_dtype=dtype).to(a.device)
    if a.adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, a.adapter).to(a.device)
    model.eval()
    items = [json.loads(l) for l in open(a.data)]
    if a.limit:
        items = items[:a.limit]
    t0 = time.time()
    n_gen = n_succ = 0
    with open(fo + ".part", "w") as f:
        for it in items:
            probs, lps = score_item(model, tok, it, a.device)
            rec = dict(eval_id=it["eval_id"], kind=it["kind"], target_family=it["target_family"],
                       query_family=it["query_family"], tools=it["tools"], probs=probs, logp=lps)
            if it["kind"] == "TIE" and not a.no_gen:
                txt = generate(model, tok, it, a.device, cfg["eval"]["max_new_tokens"])
                call = parse_call(txt)
                rec.update(gen_text=txt, gen_tool=(call or {}).get("name"), success=execute(call, it))
                n_gen += 1; n_succ += rec["success"]
            f.write(json.dumps(rec) + "\n")
    os.replace(fo + ".part", fo)
    json.dump(dict(tag=a.tag, base=cfg["model"]["base"], adapter=a.adapter, n_items=len(items), device=a.device,
                   dtype=str(dtype), torch=torch.__version__, seconds=round(time.time() - t0, 1),
                   n_generated=n_gen, success_rate=(n_succ / n_gen if n_gen else None), limit=a.limit),
              open(fs, "w"), indent=1)
    print(f"{a.tag}: {len(items)} items, {time.time() - t0:.0f}s, success {n_succ}/{n_gen}")


if __name__ == "__main__":
    main()
