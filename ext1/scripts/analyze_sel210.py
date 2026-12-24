"""sel210 analysis (ext1/SEL210_PROTOCOL.md). lam per unit exactly as the pilot / mix (frozen analyze_mix.unit), all vs the
pilot's same-seed control. 6 units (seed x family), df 5.
  Z1 (primary): lam_mix - lam_sel210 != 0      two-sided paired t   effect of 210 extra rejected-distractor offers, given 210 selections
  Z2:           lam_sel210 - lam_sel420 != 0   two-sided paired t   effect of halving selections (no rejected offers in either)
  Holm over {Z1, Z2}.
  Z3 (secondary): (lam_mix - lam_sel210) - lam_offer420 / 2 != 0  two-sided   are the 210 offers as costly as half the offer-only arm?
  Decomposition of the 50%-arm shortfall: lam_sel420 - lam_mix = [lam_sel420 - lam_sel210] (dose) + [lam_sel210 - lam_mix] (offers).
Usage: python analyze_sel210.py [--selfcheck]
"""
import argparse, json, os, sys, statistics as st
import yaml

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))
sys.path.insert(0, here)
import analyze as A                    # frozen
from analyze_mix import unit, PILOT, MIX   # frozen (EXT1)

SEL = os.path.join(root, "ext1/results/eval_sel210")
OUT = os.path.join(root, "ext1/reports/RESULTS_sel210")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selfcheck", action="store_true")
    a = ap.parse_args()
    cfg = yaml.safe_load(open(os.path.join(root, "configs/sft_pilot.yaml")))
    mixj = {(u["seed"], u["family"]): u for u in json.load(open(os.path.join(root, "ext1/reports/RESULTS_mix.json")))["units"]}
    units = []
    for s in cfg["data"]["seeds"]:
        ctl = A.load(PILOT, f"control_s{s}")
        for F in cfg["data"]["target_families"]:
            u = dict(seed=s, family=F)
            for c, res, fmt in (("offer", PILOT, "offer_{F}_{arm}_s{s}"), ("sel420", PILOT, "selected_{F}_{arm}_s{s}"),
                                ("mix", MIX, "mix_{F}_{arm}_s{s}"), ("sel210", SEL, "sel210_{F}_{arm}_s{s}")):
                if c == "sel210" and a.selfcheck:
                    continue
                u[c], u[c + "_ipg"], u[c + "_P"] = unit(res, fmt, ctl, s, F)
            m = mixj[(s, F)]
            assert abs(u["mix"] - m["mix_logit"]) < 1e-12 and abs(u["offer"] - m["offer_logit"]) < 1e-12 \
                and abs(u["sel420"] - m["selected_logit"]) < 1e-12
            units.append(u)
    if a.selfcheck:
        print(f"selfcheck OK: {len(units)} units reproduce RESULTS_mix.json lam_offer / lam_selected / lam_mix exactly"); return
    if os.path.exists(OUT + ".md"):
        sys.exit("refusing to overwrite " + OUT)
    for u in units:
        u["z1"] = u["mix"] - u["sel210"]
        u["z2"] = u["sel210"] - u["sel420"]
        u["z3"] = u["z1"] - u["offer"] / 2
        gap = u["sel420"] - u["mix"]
        u["gap"] = gap
        u["dose_share"] = (u["sel420"] - u["sel210"]) / gap if gap else None
    Z1 = A.tstat([u["z1"] for u in units], "two")
    Z2 = A.tstat([u["z2"] for u in units], "two")
    Z1["p_holm"], Z2["p_holm"] = A.holm([Z1["p"], Z2["p"]])
    Z3 = A.tstat([u["z3"] for u in units], "two")
    Z0 = A.tstat([u["sel210"] for u in units], "two")
    fams = cfg["data"]["target_families"]
    fm = {F: {k: st.mean(u[k] for u in units if u["family"] == F) for k in ("offer", "mix", "sel210", "sel420", "z1", "z2")} for F in fams}
    gap = st.mean(u["gap"] for u in units)
    dose = st.mean(u["sel420"] - u["sel210"] for u in units)
    out = dict(units=units, Z1_mix_minus_sel210=Z1, Z2_sel210_minus_sel420=Z2, Z3_offer_cost_vs_half_offer=Z3, sel210=Z0,
               family_means=fm, pooled_gap=gap, pooled_dose_part=dose, pooled_offer_part=gap - dose)
    g = lambda h: f"mean {h['mean']:+.3f}, 95% t-CI [{h['ci'][0]:+.3f}, {h['ci'][1]:+.3f}], sd {h['sd']:.3f}, t({h['n']-1}) = {h['t']:.2f}, p = {h['p']:.4f}"
    L = ["# sel210 (210 selected, 0 rejected offers): results (ext1/scripts/analyze_sel210.py)", "",
         "lam vs the pilot's same-seed control (logit). offer = 420 rejected offers; mix = 210 selected + 210 rejected;",
         "sel210 = 210 selected + 0 rejected; sel420 = the pilot's selected arm (420 selected).", "",
         "| seed | family | lam offer | lam mix | lam sel210 | lam sel420 | Z1 mix - sel210 | Z2 sel210 - sel420 | P(fam) mix / sel210 / sel420 |",
         "|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {u['seed']} | {u['family']} | {u['offer']:+.3f} | {u['mix']:+.3f} | {u['sel210']:+.3f} | {u['sel420']:+.3f} | {u['z1']:+.3f} | {u['z2']:+.3f} | "
          f"{100*u['mix_P']:.1f} / {100*u['sel210_P']:.1f} / {100*u['sel420_P']:.1f} |" for u in units]
    L += ["", "| family | lam offer | lam mix | lam sel210 | lam sel420 | Z1 | Z2 |", "|---|---|---|---|---|---|---|"]
    L += [f"| {F} | {v['offer']:+.3f} | {v['mix']:+.3f} | {v['sel210']:+.3f} | {v['sel420']:+.3f} | {v['z1']:+.3f} | {v['z2']:+.3f} |" for F, v in fm.items()]
    L += ["", "## Preregistered tests (6 units, df 5)", "",
          f"- **Z1 lam_mix - lam_sel210 != 0** (primary; cost of 210 rejected offers given 210 selections): {g(Z1)}, Holm p = {Z1['p_holm']:.4f}",
          f"- **Z2 lam_sel210 - lam_sel420 != 0** (halving selections): {g(Z2)}, Holm p = {Z2['p_holm']:.4f}",
          f"- Z3 (Z1 - lam_offer/2) != 0 (secondary): {g(Z3)}",
          f"- lam_sel210 (descriptive): {g(Z0)}",
          f"- Decomposition of the 50%-arm shortfall (lam_sel420 - lam_mix = {gap:+.3f}): dose part {dose:+.3f}, offer part {gap - dose:+.3f}"]
    open(OUT + ".md", "w").write("\n".join(L) + "\n")
    json.dump(out, open(OUT + ".json", "w"), indent=1)
    print("written", OUT + ".md")


if __name__ == "__main__":
    main()
