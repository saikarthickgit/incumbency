"""Mechanism logging (EXT1 protocol §M): the familiar twin's probability on the background (slot) queries where it is
OFFERED AS A DISTRACTOR in offer-only training files. Uses the FROZEN exact-choice scorer (scripts/evaluate.py score_item):
softmax over the 6 offered tools of log P(' "NAME", "arguments"' | prompt + '<tool_call>\\n{"name":').

For each training file given, items with familiar_offered and not familiar_selected are scored (every --every-th such item in
file order, starting with the first). One output per (tag, file): <out>/<tag>__<file_id>.jsonl. Refuses to overwrite.
Usage: python score_slots.py --tag base --out ../results/slots --every 1 --files f1.jsonl f2.jsonl ...
       python score_slots.py --tag offer_x_s0 --adapter ../../runs/offer_x_s0 --every 3 --files ...
"""
import argparse, json, math, os, sys, time
import torch, yaml
from transformers import AutoTokenizer, AutoModelForCausalLM

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))
from evaluate import score_item   # frozen


def file_id(path):
    rel = os.path.relpath(os.path.abspath(path), root)
    return rel.replace("/", "_").replace(".jsonl", "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(root, "configs/sft_pilot.yaml"))
    ap.add_argument("--files", nargs="+", required=True)
    ap.add_argument("--adapter", default=None)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--every", type=int, default=1)
    ap.add_argument("--limit", type=int, default=0, help="smoke tests only")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    a = ap.parse_args()
    cfg = yaml.safe_load(open(a.config))
    os.makedirs(a.out, exist_ok=True)
    outs = {f: os.path.join(a.out, f"{a.tag}__{file_id(f)}.jsonl") for f in a.files}
    todo = [f for f in a.files if not os.path.exists(outs[f])]
    if not todo:
        print("nothing to do"); return
    dtype = torch.bfloat16 if a.device.startswith("cuda") else torch.float32
    tok = AutoTokenizer.from_pretrained(cfg["model"]["base"])
    model = AutoModelForCausalLM.from_pretrained(cfg["model"]["base"], torch_dtype=dtype).to(a.device)
    if a.adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, a.adapter).to(a.device)
    model.eval()
    for f in todo:
        t0 = time.time()
        recs = [json.loads(l) for l in open(f)]
        sl = [r for r in recs if r["familiar_offered"] and not r["familiar_selected"]][::a.every]
        if a.limit:
            sl = sl[:a.limit]
        with open(outs[f] + ".part", "w") as fo:
            for r in sl:
                item = dict(eval_id=r["prompt_id"], query=r["query"], tools=r["available_tools"])
                probs, lps = score_item(model, tok, item, a.device)
                fam, lab = r["familiar_tool"], r["target_tool"]
                rank = 1 + sum(p > probs[fam] for n, p in probs.items() if n != fam)
                fo.write(json.dumps(dict(prompt_id=r["prompt_id"], position=r["position"], query_family=r["query_family"],
                                         familiar=fam, label=lab, P_fam=probs[fam], P_label=probs[lab],
                                         logp_fam=lps[fam], logp_label=lps[lab], rank_fam=rank, probs=probs)) + "\n")
        os.replace(outs[f] + ".part", outs[f])
        print(f"{a.tag} {file_id(f)}: {len(sl)} items {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
