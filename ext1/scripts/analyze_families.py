"""EXT1 family-extension analysis (EXT1_PROTOCOL.md §F). Thin wrapper over the FROZEN scripts/analyze.py:

Treated runs are evaluated only on their own family's items (ext1/data_families/eval_<F>.jsonl), so the frozen analyze()
is called once per target family with target_families = [F] (identical per-unit computation), and the units are pooled.
The preregistered tests (H1 two-sided, H2 gate, H3, Holm over {H1, H3}, logit TOST ±0.15, IPG versions) are then computed
with the frozen tstat / holm / tost on the 12 pooled units. Item-bootstrap CIs use the frozen code but restart its rng
per family, so they are not bit-identical to a single pooled call (t-tests are).
Secondary (preregistered): family-level t on family means (df = n_families - 1), for the 4 new families and for all 6
families together with the pilot (pilot units from reports/RESULTS.json); pooled 18-unit t (pilot + EXT1).
Usage: python analyze_families.py [--config ../configs/sft_ext_families.yaml] [--res ../results/eval_families] [--out ../reports/RESULTS_families]
"""
import argparse, copy, json, os, sys, statistics as st
import yaml

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))
import analyze as A   # frozen
from catalog import FAM


def pooled(cfg, res, keep=None):
    an = cfg["analysis"]
    units, per_arm, sec, extra = [], [], {}, []
    for F in cfg["data"]["target_families"]:
        c = copy.deepcopy(cfg); c["data"]["target_families"] = [F]
        r = A.analyze(res, c, keep)
        units += r["units"]; per_arm += r["per_arm"]; extra = r["extra"]
        for row in (r["secondary"] or []):
            sec.setdefault(row["tag"], {}).update(row)
    H1 = A.tstat([u["offer_logit"] for u in units], "two")
    H2 = A.tstat([u["selected_logit"] for u in units], "greater")
    H3 = A.tstat([u["D_logit"] for u in units], "greater")
    H1["p_holm"], H3["p_holm"] = A.holm([H1["p"], H3["p"]])
    ipg_sel = st.mean(u["selected"] for u in units)
    H2["gate_min_ipg"] = 2 * an["h2_min_pp"] / 100
    H2["mean_ipg"] = ipg_sel
    H2["pass"] = H2["p"] < an["alpha"] and ipg_sel >= H2["gate_min_ipg"]
    T = A.tost([u["offer_logit"] for u in units], an["tost_margin_logit"])
    S1 = A.tstat([u["offer"] for u in units], "two")
    S2 = A.tstat([u["selected"] for u in units], "greater")
    S3 = A.tstat([u["D"] for u in units], "greater")
    S1["p_holm"], S3["p_holm"] = A.holm([S1["p"], S3["p"]])
    TI = A.tost([u["offer"] for u in units], 2 * an["tost_margin_pp"] / 100)
    return dict(units=units, per_arm=per_arm, H1=H1, H2=H2, H3=H3, TOST=T, IPG_H1=S1, IPG_H2=S2, IPG_H3=S3,
                IPG_TOST=TI, secondary=(list(sec.values()) if keep is None else None), extra=extra)


def fam_means(units, key):
    fams = sorted({u["family"] for u in units})
    return {F: st.mean(u[key] for u in units if u["family"] == F) for F in fams}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(root, "ext1/configs/sft_ext_families.yaml"))
    ap.add_argument("--res", default=os.path.join(root, "ext1/results/eval_families"))
    ap.add_argument("--out", default=os.path.join(root, "ext1/reports/RESULTS_families"))
    ap.add_argument("--pilot_json", default=os.path.join(root, "reports/RESULTS.json"))
    ap.add_argument("--no_pilot_pool", action="store_true", help="self-check on the pilot itself")
    a = ap.parse_args()
    if os.path.exists(a.out + ".md"):
        sys.exit(f"refusing to overwrite {a.out}.md")
    cfg = yaml.safe_load(open(a.config))
    r = pooled(cfg, a.res)
    base = A.load(a.res, "base")
    keep = {e for e, x in base.items() if x["kind"] == "TIE" and
            sum(p for n, p in x["probs"].items() if n in FAM[x["target_family"]]["twins"]) >= 0.5}
    r["restricted_base_mass_ge_0.5"] = pooled(cfg, a.res, keep)
    r["restricted_base_mass_ge_0.5"]["n_items_kept"] = len(keep)
    # preregistered secondary: family-level and pooled-with-pilot tests
    fo, fs = fam_means(r["units"], "offer_logit"), fam_means(r["units"], "selected_logit")
    fam = dict(new_family_means_offer=fo, new_family_means_selected=fs,
               new_family_level_H1=A.tstat(list(fo.values()), "two"))
    if not a.no_pilot_pool:
        pu = json.load(open(a.pilot_json))["units"]
        po = fam_means(pu, "offer_logit")
        fam["pilot_family_means_offer"] = po
        fam["all6_family_level_H1"] = A.tstat(list(po.values()) + list(fo.values()), "two")
        fam["pooled18_unit_H1"] = A.tstat([u["offer_logit"] for u in pu] + [u["offer_logit"] for u in r["units"]], "two")
        fam["n_families_negative_offer"] = sum(v < 0 for v in list(po.values()) + list(fo.values()))
    r["family_level"] = fam
    A.write_report(r, a.out, cfg)
    g = lambda h: f"mean {h['mean']:+.3f}, 95% t-CI [{h['ci'][0]:+.3f}, {h['ci'][1]:+.3f}], t({h['n']-1}) = {h['t']:.2f}, p = {h['p']:.4f}"
    L = ["", "## Family-level and pooled tests (preregistered secondary, EXT1_PROTOCOL.md §F)", "",
         "| family | lam offer (mean of 3 seeds) | lam selected |", "|---|---|---|"]
    L += [f"| {F} | {fo[F]:+.3f} | {fs[F]:+.3f} |" for F in fo]
    L += ["", f"- New families, family-level H1 (df {len(fo)-1}): {g(fam['new_family_level_H1'])}"]
    if "all6_family_level_H1" in fam:
        L += [f"- All 6 families (pilot 2 + new 4), family-level H1 (df 5): {g(fam['all6_family_level_H1'])}",
              f"- Pooled 18 units (pilot 6 + EXT1 12; backgrounds differ, see protocol): {g(fam['pooled18_unit_H1'])}",
              f"- Families with negative mean lam_offer: {fam['n_families_negative_offer']} of 6"]
    open(a.out + ".md", "a").write("\n".join(L) + "\n")
    json.dump(r, open(a.out + ".json", "w"), indent=1, default=str)
    print("written", a.out + ".md")


if __name__ == "__main__":
    main()
