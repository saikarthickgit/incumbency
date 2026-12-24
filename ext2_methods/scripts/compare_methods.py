"""EXT2 cross-method comparison (EXT2_PROTOCOL.md §4, secondary). Reads the per-method RESULTS.json written by the FROZEN
scripts/analyze.py (SFT: reports/RESULTS.json; DPO/GRPO: ext2_methods/reports/RESULTS_{dpo,grpo}.json) and the GRPO rollout logs.
Per unit (seed x family), same data, same seed: paired two-sided t on lam_offer and lam_selected differences between methods
(SFT-DPO, SFT-GRPO, DPO-GRPO). Reported next to each method's mean KL to base and compute. No superiority claim is made.
GRPO rollouts: how often the policy CALLED the familiar twin (offer runs) or the substitute tool (control runs) on slot prompts
where it was offered, and the reward on those prompts."""
import json, os, sys, statistics as st, glob

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))
import analyze as A   # frozen

OUT = os.path.join(root, "ext2_methods/reports/COMPARE_methods")
SRC = {"sft": os.path.join(root, "reports/RESULTS.json"), "dpo": os.path.join(root, "ext2_methods/reports/RESULTS_dpo.json"),
       "grpo": os.path.join(root, "ext2_methods/reports/RESULTS_grpo.json")}
RUNS = {"sft": os.path.join(root, "runs"), "dpo": os.path.join(root, "ext2_methods/runs/dpo"), "grpo": os.path.join(root, "ext2_methods/runs/grpo")}


def supp(slots, prefix, s, F, a):
    """mean over shared items of log P_offer(fam) - log P_control(fam) on every-3rd slot items (definition of ext1 analyze_slots)."""
    import math
    fid = f"data_s{s}_offer_{F}_{a}"
    po, pc = os.path.join(slots, f"{prefix}offer_{F}_{a}_s{s}__{fid}.jsonl"), os.path.join(slots, f"{prefix}control_s{s}__{fid}.jsonl")
    if not (os.path.exists(po) and os.path.exists(pc)):
        return None
    O = {x["prompt_id"]: x for x in map(json.loads, open(po))}; C = {x["prompt_id"]: x for x in map(json.loads, open(pc))}
    lg = lambda x: math.log(max(x["P_fam"], 1e-30))
    return st.mean(lg(O[k]) - lg(C[k]) for k in O)


def main():
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default=OUT); OUTp = ap.parse_args().out
    if os.path.exists(OUTp + ".md"):
        sys.exit("refusing to overwrite " + OUTp)
    R = {m: json.load(open(p)) for m, p in SRC.items() if os.path.exists(p)}
    U = {m: {(u["seed"], u["family"]): u for u in r["units"]} for m, r in R.items()}
    keys = sorted(U["sft"])
    L = ["# EXT2: SFT vs DPO vs GRPO on identical data (secondary; no superiority claim)", "",
         "| method | lam offer (mean, 95% t-CI) | lam selected | H1 p | H2 gate | KL to base (mean over trained models) | GPU-s / run (mean) |",
         "|---|---|---|---|---|---|---|"]
    out = dict(methods={}, pairs={})
    for m, r in R.items():
        kls = [x["KL_to_base_tie_solo"] for x in r["secondary"] if x["tag"] != "base" and x.get("KL_to_base_tie_solo") is not None]
        metas = [json.load(open(p)) for p in glob.glob(os.path.join(RUNS[m], "*", "run_meta.json"))]
        gs = st.mean(x["gpu_seconds"] for x in metas) if metas else None
        out["methods"][m] = dict(H1=r["H1"], H2=r["H2"], KL=st.mean(kls), gpu_s=gs)
        L.append(f"| {m} | {r['H1']['mean']:+.3f} [{r['H1']['ci'][0]:+.3f}, {r['H1']['ci'][1]:+.3f}] | {r['H2']['mean']:+.3f} | "
                 f"{r['H1']['p']:.4f} | {r['H2']['p']:.4f} | {st.mean(kls):.3f} | {gs if gs is None else round(gs)} |")
    L += ["", "## Paired method differences per unit (two-sided t, 6 units, df 5)", "", "| contrast | quantity | mean | 95% t-CI | p |", "|---|---|---|---|---|"]
    for a_, b_ in (("sft", "dpo"), ("sft", "grpo"), ("dpo", "grpo")):
        if a_ in U and b_ in U:
            for q in ("offer_logit", "selected_logit"):
                h = A.tstat([U[a_][k][q] - U[b_][k][q] for k in keys], "two")
                out["pairs"][f"{a_}-{b_}:{q}"] = h
                L.append(f"| {a_} − {b_} | {q} | {h['mean']:+.3f} | [{h['ci'][0]:+.3f}, {h['ci'][1]:+.3f}] | {h['p']:.4f} |")
    L += ["", "## Per unit lam_offer / lam_selected", "", "| seed | family | " + " | ".join(f"{m} offer | {m} selected" for m in R) + " |",
          "|---|---|" + "---|---|" * len(R)]
    for k in keys:
        L.append(f"| {k[0]} | {k[1]} | " + " | ".join(f"{U[m][k]['offer_logit']:+.3f} | {U[m][k]['selected_logit']:+.3f}" for m in R) + " |")
    # GRPO rollouts
    rows = []
    for d in sorted(glob.glob(os.path.join(RUNS["grpo"], "*", "rollouts.jsonl"))):
        tag = os.path.basename(os.path.dirname(d))
        X = [json.loads(l) for l in open(d)]
        slot = [x for x in X if x["part"] == "slot"]
        sel = [x for x in slot if x["familiar_offered"]]
        rows.append(dict(tag=tag, rollouts=len(X), mean_reward=st.mean(x["reward"] for x in X),
                         slot_rollouts=len(slot), slot_reward=st.mean(x["reward"] for x in slot) if slot else None,
                         familiar_offered_rollouts=len(sel), familiar_called=sum(x["familiar_called"] for x in sel)))
    out["grpo_rollouts"] = rows
    if rows:
        L += ["", "## GRPO rollouts: offered vs policy-selected vs rewarded (familiar twin)", "",
              "| run | rollouts | mean reward | slot rollouts | slot reward | rollouts with familiar offered | of which the policy called the familiar twin |",
              "|---|---|---|---|---|---|---|"]
        L += [f"| {x['tag']} | {x['rollouts']} | {x['mean_reward']:.3f} | {x['slot_rollouts']} | "
              f"{'' if x['slot_reward'] is None else format(x['slot_reward'], '.3f')} | {x['familiar_offered_rollouts']} | {x['familiar_called']} |" for x in rows]
    SL = {"sft": (os.path.join(root, "ext1/results/slots"), ""), "dpo": (os.path.join(root, "ext2_methods/results/slots"), "dpo_"),
          "grpo": (os.path.join(root, "ext2_methods/results/slots"), "grpo_")}
    L += ["", "## In-training suppression of the familiar twin on its slot items (every 3rd item; offer vs same-seed control model, mean log ratio)", "",
          "| method | mean over 12 arm-units | min | max | arm-units found |", "|---|---|---|---|---|"]
    out["suppression"] = {}
    for m, (d, pre) in SL.items():
        v = [x for x in (supp(d, pre, k[0], k[1], a) for k in keys for a in ("A", "B")) if x is not None]
        out["suppression"][m] = v
        if v:
            L.append(f"| {m} | {st.mean(v):+.3f} | {min(v):+.3f} | {max(v):+.3f} | {len(v)} |")
    open(OUTp + ".md", "w").write("\n".join(L) + "\n")
    json.dump(out, open(OUTp + ".json", "w"), indent=1, default=str)
    print("written", OUTp + ".md")


if __name__ == "__main__":
    main()
