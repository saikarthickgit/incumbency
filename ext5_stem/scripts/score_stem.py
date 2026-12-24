"""EXT5: score stem-transfer items with the FROZEN exact-choice scorer (scripts/evaluate.py score_item). New tool names are not in
the catalog, so render.tool_schema is wrapped (not edited): a new name gets its HOST family's schema (description, parameters),
i.e. exactly the schema its original twin had. Output: <out>/<tag>__<F>.jsonl (probs, logp per tool). Refuses to overwrite."""
import argparse, json, os, sys, time
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))
import torch, yaml
import render, catalog
from evaluate import score_item   # frozen
from transformers import AutoTokenizer, AutoModelForCausalLM

_orig = catalog.tool_schema
NEW = {}   # new name -> original twin whose schema it takes


def schema(name):
    s = _orig(NEW.get(name, name))
    s = json.loads(json.dumps(s)); s["function"]["name"] = name
    return s


render.tool_schema = schema


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(root, "configs/sft_pilot.yaml"))
    ap.add_argument("--adapter", default=None); ap.add_argument("--tag", required=True)
    ap.add_argument("--families", nargs="+", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=0, help="smoke tests only")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    todo = [F for F in a.families if not os.path.exists(os.path.join(a.out, f"{a.tag}__{F}.jsonl"))]
    if not todo:
        print("nothing to do"); return
    cfg = yaml.safe_load(open(a.config))
    tok = AutoTokenizer.from_pretrained(cfg["model"]["base"])
    model = AutoModelForCausalLM.from_pretrained(cfg["model"]["base"], torch_dtype=torch.bfloat16).cuda()
    if a.adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, a.adapter).cuda()
    model.eval()
    for F in todo:
        t0 = time.time(); fo = os.path.join(a.out, f"{a.tag}__{F}.jsonl")
        items = [json.loads(l) for l in open(os.path.join(root, f"ext5_stem/data/items_{F}.jsonl"))]
        if a.limit:
            items = items[:a.limit]
        with open(fo + ".part", "w") as f:
            for it in items:
                NEW.clear(); NEW.update({it["new_twin0"]: it["orig_twin0"], it["new_twin1"]: it["orig_twin1"]})
                probs, lps = score_item(model, tok, it, "cuda")
                f.write(json.dumps(dict(eval_id=it["eval_id"], host_family=it["host_family"], tools=it["tools"],
                                        new_twin0=it["new_twin0"], new_twin1=it["new_twin1"], probs=probs, logp=lps)) + "\n")
        os.replace(fo + ".part", fo)
        print(f"{a.tag} {F}: {len(items)} items {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
