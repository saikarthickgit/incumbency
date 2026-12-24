"""EXT3: fill training-target arguments once with the BASE model (the benchmark has no gold arguments).
For each (tool, query) in data/args_needed.jsonl: prompt = the query with that tool alone in the catalog; the assistant turn is forced to
'<tool_call>\\n{"name": "<tool>", "arguments": ' and continued greedily. The JSON object is parsed and filtered to the tool's
declared parameters; on failure the arguments are {} (counted). Output data/args_cache.jsonl is written once and then frozen;
every condition uses the same cached arguments, so arguments cannot differ between offer and control.
"""
import json, os, sys
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from ext3_catalog import tool_schema
from render import prompt_text

here = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(here, "..", "data")
BASE = "Qwen/Qwen2.5-1.5B-Instruct"


def first_object(s):
    depth, start = 0, None
    for i, ch in enumerate(s):
        if ch == "{":
            if depth == 0:
                start = i
            depth += 1
        elif ch == "}" and depth:
            depth -= 1
            if depth == 0:
                return s[start:i + 1]
    return None


@torch.no_grad()
def main():
    out = os.path.join(D, "args_cache.jsonl")
    if os.path.exists(out):
        sys.exit(f"refusing to overwrite {out}")
    need = [json.loads(l) for l in open(os.path.join(D, "args_needed.jsonl"))]
    tok = AutoTokenizer.from_pretrained(BASE)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(BASE, dtype=torch.bfloat16).cuda().eval()
    n_fail = 0
    rows = []
    B = 16
    for i in range(0, len(need), B):
        chunk = need[i:i + B]
        texts = [prompt_text(tok, r["query"], [r["tool"]]) + f'<tool_call>\n{{"name": "{r["tool"]}", "arguments": ' for r in chunk]
        enc = tok(texts, return_tensors="pt", padding=True).to("cuda")
        gen = model.generate(**enc, max_new_tokens=96, do_sample=False, pad_token_id=tok.eos_token_id)
        for r, g in zip(chunk, gen[:, enc.input_ids.shape[1]:]):
            txt = tok.decode(g, skip_special_tokens=True)
            props = tool_schema(r["tool"])["function"]["parameters"]["properties"]
            args, ok = {}, False
            obj = first_object(txt)
            if obj:
                try:
                    v = json.loads(obj)
                    if isinstance(v, dict):
                        args = {k: x for k, x in v.items() if k in props and isinstance(x, (str, int, float, bool))}
                        ok = True
                except json.JSONDecodeError:
                    pass
            n_fail += not ok
            rows.append(dict(tool=r["tool"], query=r["query"], arguments=args, parsed=ok, raw=txt[:300]))
    with open(out, "x") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    print(f"{len(rows)} fills, {n_fail} unparsed (-> {{}}), "
          f"{sum(1 for r in rows if not r['arguments'])} empty argument dicts")


if __name__ == "__main__":
    main()
