"""EXT1 50%-correct arm analysis (EXT1_PROTOCOL.md §X). Uses the FROZEN pilot helpers (load, ptw, logit, tstat).

Per unit (seed s, family F), all vs the pilot's SAME-SEED control, exactly the pilot's lam definition:
  lam_c(s,F) = mean over F's TIE items and both arms of [logit p_c(i,a) - logit p_control,s(i, same twin)], c in {offer, selected, mix}
  kappa(s,F) = lam_mix - (lam_offer + lam_selected) / 2          curvature vs linear mixing of the pilot's 0% and 100% arms
  r(s,F)     = (lam_mix - lam_offer) / (lam_selected - lam_offer)  0 = like offer-only, 0.5 = linear, 1 = like selected
Preregistered tests (6 units, df 5): X1 kappa != 0 (two-sided t, primary of this arm); X2 lam_mix - lam_selected != 0
(two-sided paired t); X3 lam_mix != 0 (two-sided t). Holm over {X1, X2}. IPG-scale versions are secondary.
Usage: python analyze_mix.py [--selfcheck]   (selfcheck: recompute pilot lam_offer / lam_selected and compare with RESULTS.json)
"""
import argparse, json, os, sys, statistics as st
import yaml

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))
import analyze as A   # frozen
from catalog import FAM

PILOT = os.path.join(root, "results/eval")
MIX = os.path.join(root, "ext1/results/eval_mix")


def unit(res, tag_fmt, ctl, s, F):
    t0, t1 = FAM[F]["twins"]
    ls, ds, ps = [], [], []
    for arm in ("A", "B"):
        fam, ch = (t0, t1) if arm == "A" else (t1, t0)
        R = A.load(res, tag_fmt.format(F=F, arm=arm, s=s))
        for eid, r in R.items():
            if r["kind"] != "TIE" or r["target_family"] != F:
                continue
            pc, pk = A.ptw(r, fam, ch), A.ptw(ctl[eid], fam, ch)
            ls.append(A.logit(pc) - A.logit(pk)); ds.append(pc - pk); ps.append(pc)
    return st.mean(ls), 2 * st.mean(ds), st.mean(ps)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(root, "ext1/reports/RESULTS_mix"))
    ap.add_argument("--selfcheck", action="store_true")
    a = ap.parse_args()
    cfg = yaml.safe_load(open(os.path.join(root, "configs/sft_pilot.yaml")))
    seeds, fams = cfg["data"]["seeds"], cfg["data"]["target_families"]
    pilot = {(u["seed"], u["family"]): u for u in json.load(open(os.path.join(root, "reports/RESULTS.json")))["units"]}
    units = []
    for s in seeds:
        ctl = A.load(PILOT, f"control_s{s}")
        for F in fams:
            u = dict(seed=s, family=F)
            for c, res, fmt in (("offer", PILOT, "offer_{F}_{arm}_s{s}"), ("selected", PILOT, "selected_{F}_{arm}_s{s}"),
                                ("mix", MIX, "mix_{F}_{arm}_s{s}")):
                if c == "mix" and a.selfcheck:
                    continue
                u[c + "_logit"], u[c + "_ipg"], u[c + "_P"] = unit(res, fmt, ctl, s, F)
            p = pilot[(s, F)]
            assert abs(u["offer_logit"] - p["offer_logit"]) < 1e-12 and abs(u["selected_logit"] - p["selected_logit"]) < 1e-12
            assert abs(u["offer_ipg"] - p["offer"]) < 1e-12 and abs(u["selected_ipg"] - p["selected"]) < 1e-12
            units.append(u)
    if a.selfcheck:
        print(f"selfcheck OK: {len(units)} units reproduce the pilot lam_offer / lam_selected / IPG exactly"); return
    if os.path.exists(a.out + ".md"):
        sys.exit(f"refusing to overwrite {a.out}.md")
    for u in units:
        u["kappa"] = u["mix_logit"] - (u["offer_logit"] + u["selected_logit"]) / 2
        u["r"] = (u["mix_logit"] - u["offer_logit"]) / (u["selected_logit"] - u["offer_logit"])
        u["mix_minus_sel"] = u["mix_logit"] - u["selected_logit"]
        u["kappa_ipg"] = u["mix_ipg"] - (u["offer_ipg"] + u["selected_ipg"]) / 2
        u["linear_pred"] = (u["offer_logit"] + u["selected_logit"]) / 2
    X1 = A.tstat([u["kappa"] for u in units], "two")
    X2 = A.tstat([u["mix_minus_sel"] for u in units], "two")
    X3 = A.tstat([u["mix_logit"] for u in units], "two")
    X1["p_holm"], X2["p_holm"] = A.holm([X1["p"], X2["p"]])
    R = A.tstat([u["r"] for u in units], "two")
    XI = A.tstat([u["kappa_ipg"] for u in units], "two")
    fam = {F: {k: st.mean(u[k] for u in units if u["family"] == F) for k in
               ("offer_logit", "selected_logit", "mix_logit", "linear_pred", "kappa", "r", "mix_P", "offer_P", "selected_P")}
           for F in fams}
    out = dict(units=units, X1_kappa=X1, X2_mix_minus_selected=X2, X3_mix=X3, r=R, IPG_kappa=XI, family_means=fam,
               lam_mix_mean=st.mean(u["mix_logit"] for u in units),
               linear_prediction_mean=st.mean(u["linear_pred"] for u in units))
    g = lambda h: f"mean {h['mean']:+.3f}, 95% t-CI [{h['ci'][0]:+.3f}, {h['ci'][1]:+.3f}], sd {h['sd']:.3f}, t({h['n']-1}) = {h['t']:.2f}, p = {h['p']:.4f}"
    L = ["# EXT1 50%-correct arm (mix): results (ext1/scripts/analyze_mix.py)", "",
         "lam vs the pilot's same-seed control (logit, primary scale). mix = 420 offers, 210 of them selected.", "",
         "| seed | family | lam offer (0%) | lam mix (50%) | lam selected (100%) | linear midpoint | kappa | r | P(fam) offer / mix / selected |",
         "|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {u['seed']} | {u['family']} | {u['offer_logit']:+.3f} | {u['mix_logit']:+.3f} | {u['selected_logit']:+.3f} | "
          f"{u['linear_pred']:+.3f} | {u['kappa']:+.3f} | {u['r']:.2f} | {100*u['offer_P']:.1f} / {100*u['mix_P']:.1f} / {100*u['selected_P']:.1f} |"
          for u in units]
    L += ["", "| family | lam offer | lam mix | lam selected | linear midpoint | kappa | r |", "|---|---|---|---|---|---|---|"]
    L += [f"| {F} | {v['offer_logit']:+.3f} | {v['mix_logit']:+.3f} | {v['selected_logit']:+.3f} | {v['linear_pred']:+.3f} | {v['kappa']:+.3f} | {v['r']:.2f} |"
          for F, v in fam.items()]
    L += ["", "## Preregistered tests (6 units, df 5)", "",
          f"- **X1 kappa != 0** (primary of this arm): {g(X1)}, Holm p = {X1['p_holm']:.4f}",
          f"- **X2 lam_mix - lam_selected != 0**: {g(X2)}, Holm p = {X2['p_holm']:.4f}",
          f"- **X3 lam_mix != 0**: {g(X3)}",
          f"- r (0 = offer-like, 0.5 = linear, 1 = selected-like): {g(R)}",
          f"- IPG-scale kappa (secondary): {g(XI)}",
          f"- Pooled lam_mix {out['lam_mix_mean']:+.3f} vs linear prediction {out['linear_prediction_mean']:+.3f}"]
    open(a.out + ".md", "w").write("\n".join(L) + "\n")
    json.dump(out, open(a.out + ".json", "w"), indent=1)
    print("written", a.out + ".md")


if __name__ == "__main__":
    main()
