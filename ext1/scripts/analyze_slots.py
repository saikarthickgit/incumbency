"""EXT1 mechanism analysis (EXT1_PROTOCOL.md §M; EXPLORATORY throughout). Reads ext1/results/slots/*.jsonl written by
score_slots.py and the per-arm offer shifts from reports/RESULTS.json (pilot) and ext1/reports/RESULTS_families.json.

Per arm-unit (study, seed, family F, arm):
  base_P      mean over the 420 slot items of the BASE model's P(familiar twin) (softmax over the 6 offered tools)
  base_logP   mean of log P(familiar); also median P and share of items with P > 0.01
  supp        on every 3rd slot item: mean [log P_offer-model(fam) - log P_control-model(fam)]  (in-training suppression)
  did_logit   the pilot-definition per-arm offer shift on held-out TIE items (outcome, from the RESULTS files)
Correlations (Pearson and Spearman) of base_logP and supp with did_logit, over arm-units: pilot 12 (post hoc),
EXT1 families 24 (preregistered), all 36.
"""
import json, math, os, sys, statistics as st
from scipy import stats

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
SL = os.path.join(root, "ext1/results/slots")
OUT = os.path.join(root, "ext1/reports/RESULTS_slots")
STUDIES = {"pilot": ("data", os.path.join(root, "reports/RESULTS.json")),
           "families": ("ext1_data_families", os.path.join(root, "ext1/reports/RESULTS_families.json"))}


def rd(p):
    return [json.loads(l) for l in open(p)]


def corr(xs, ys):
    if len(xs) < 4:
        return None
    pr, sp = stats.pearsonr(xs, ys), stats.spearmanr(xs, ys)
    return dict(n=len(xs), pearson=pr[0], pearson_p=pr[1], spearman=sp[0], spearman_p=sp[1])


def main():
    if os.path.exists(OUT + ".md"):
        sys.exit("refusing to overwrite " + OUT)
    rows = []
    for study, (prefix, rj) in STUDIES.items():
        if not os.path.exists(rj):
            continue
        per_arm = [x for x in json.load(open(rj))["per_arm"] if x["cond"] == "offer"]
        for x in per_arm:
            s, F, arm = x["seed"], x["family"], x["arm"]
            fid = f"{prefix}_s{s}_offer_{F}_{arm}"
            B = rd(os.path.join(SL, f"base__{fid}.jsonl"))
            row = dict(study=study, seed=s, family=F, arm=arm, did_logit=x["did_logit"], n_base=len(B),
                       base_P=st.mean(r["P_fam"] for r in B), base_medP=st.median(r["P_fam"] for r in B),
                       base_logP=st.mean(math.log(max(r["P_fam"], 1e-30)) for r in B),
                       base_share_gt_0p01=st.mean(r["P_fam"] > 0.01 for r in B),
                       base_P_label=st.mean(r["P_label"] for r in B))
            po = os.path.join(SL, f"offer_{F}_{arm}_s{s}__{fid}.jsonl")
            pc = os.path.join(SL, f"control_s{s}__{fid}.jsonl")
            if os.path.exists(po) and os.path.exists(pc):
                O = {r["prompt_id"]: r for r in rd(po)}; C = {r["prompt_id"]: r for r in rd(pc)}
                Bk = {r["prompt_id"]: r for r in B}
                ks = sorted(O)
                assert set(ks) == set(C)
                lg = lambda r: math.log(max(r["P_fam"], 1e-30))
                row.update(n_trained=len(ks), offer_P=st.mean(O[k]["P_fam"] for k in ks), control_P=st.mean(C[k]["P_fam"] for k in ks),
                           base_P_sub=st.mean(Bk[k]["P_fam"] for k in ks),
                           supp=st.mean(lg(O[k]) - lg(C[k]) for k in ks),
                           ctl_vs_base=st.mean(lg(C[k]) - lg(Bk[k]) for k in ks))
            rows.append(row)
    res = dict(rows=rows, corr={})
    for name, sel in (("pilot (post hoc)", lambda r: r["study"] == "pilot"),
                      ("families (preregistered)", lambda r: r["study"] == "families"), ("all", lambda r: True)):
        R = [r for r in rows if sel(r)]
        res["corr"][name] = dict(base_logP=corr([r["base_logP"] for r in R], [r["did_logit"] for r in R]),
                                 supp=corr([r["supp"] for r in R if "supp" in r], [r["did_logit"] for r in R if "supp" in r]))
    L = ["# EXT1 mechanism: the familiar twin's probability on background (slot) queries (EXPLORATORY)", "",
         "| study | seed | family | arm | base mean P(fam) | base median P(fam) | share P>0.01 | base mean log P | offer-model P | control-model P | suppression (log, offer - control) | held-out offer shift (logit) |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    f = lambda r, k, fmt: ("" if k not in r else format(r[k], fmt))
    L += [f"| {r['study']} | {r['seed']} | {r['family']} | {r['arm']} | {r['base_P']:.2e} | {r['base_medP']:.2e} | {r['base_share_gt_0p01']:.3f} | "
          f"{r['base_logP']:.2f} | {f(r,'offer_P','.2e')} | {f(r,'control_P','.2e')} | {f(r,'supp','+.2f')} | {r['did_logit']:+.3f} |" for r in rows]
    L += ["", "## Correlations with the held-out offer shift (arm-units)", ""]
    for name, c in res["corr"].items():
        for k, v in c.items():
            if v:
                L.append(f"- {name}, {k}: n {v['n']}, Pearson {v['pearson']:+.2f} (p {v['pearson_p']:.3f}), Spearman {v['spearman']:+.2f} (p {v['spearman_p']:.3f})")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT + ".md", "w").write("\n".join(L) + "\n")
    json.dump(res, open(OUT + ".json", "w"), indent=1)
    print("written", OUT + ".md")


if __name__ == "__main__":
    main()
