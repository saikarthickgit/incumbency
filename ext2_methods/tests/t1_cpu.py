"""T1 (CPU, full data): independent re-derivation of DPO pairs, tokenisation additivity for every pair,
executor/reward sanity for every record, same-family rejections, GRPO prompt-length budget."""
import json, glob, os, random, sys, collections
ROOT = "/home/ubmdfl/sai_project/incumbency_offer"
sys.path.insert(0, ROOT + "/scripts")
from transformers import AutoTokenizer
from render import prompt_text, target_text
from evaluate import execute, parse_call
from catalog import TWIN_OWNER
tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
fails = collections.Counter(); stats = collections.defaultdict(dict)
maxP = maxFull = 0
for f in sorted(glob.glob(ROOT + "/ext2_methods/data_dpo/s*/*.jsonl")):
    rel = os.path.relpath(f, ROOT + "/ext2_methods/data_dpo")
    D = [json.loads(l) for l in open(f)]
    P = [json.loads(l) for l in open(ROOT + "/data/" + rel)]
    assert len(D) == len(P) == 1428, (rel, len(D))
    same_fam = fam_rej = 0
    for i, (r, p) in enumerate(zip(D, P)):
        # 1. independent recompute of the rejected index
        cand = [k for k, n in enumerate(r["available_tools"]) if n != r["target_tool"]]
        if random.Random(f"dpo-{r['random_seed']}-{r['position']}").choice(cand) != r["rejected_index"]: fails["rejected_index"] += 1
        if r["position"] != i: fails["position!=index"] += 1
        if len(set(r["available_tools"])) != 6: fails["dup_tools"] += 1
        if r["target_tool"] not in r["available_tools"]: fails["gold_not_offered"] += 1
        # 2. same-family rejection (would make DPO contrast twins directly)
        if TWIN_OWNER.get(r["rejected_tool"]) == r["query_family"]: same_fam += 1
        fam_rej += r["familiar_rejected"]
        # 3. tokenisation additivity + reward for chosen/rejected
        pt = prompt_text(tok, r["query"], r["available_tools"]); pi = tok(pt).input_ids
        maxP = max(maxP, len(pi))
        for name, want in ((r["target_tool"], True), (r["rejected_tool"], False)):
            t = target_text(tok, r["query"], r["available_tools"], name, r["arguments"])
            full = tok(pt + t).input_ids
            if full != pi + tok(t).input_ids: fails["non_additive"] += 1
            maxFull = max(maxFull, len(full))
            if execute(parse_call(t), dict(query_family=r["query_family"], gold_args=r["arguments"])) != want:
                fails[f"reward_{'chosen' if want else 'rejected'}_wrong"] += 1
    stats[rel] = dict(n=len(D), familiar_rejected=fam_rej, same_family_rejected=same_fam,
                      familiar_offered=sum(r["familiar_offered"] for r in D))
    print(rel, stats[rel], flush=True)
print("max prompt tokens", maxP, "max full tokens", maxFull)
print("FAILS", dict(fails) or "none")
