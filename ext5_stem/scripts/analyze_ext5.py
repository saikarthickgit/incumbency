"""EXT5 analysis (EXT5_PROTOCOL.md). Unit = seed x trained family (18 units: pilot 2 + EXT1 4 families x 3 seeds).
lam_tr(c) = mean over stem-transfer items and both arms of logit P_c(fam'|twins') - logit P_ctrl(fam'|twins'), where fam' is the
host-family tool carrying the FAMILIAR twin's stem (arm A: stem of twin0, arm B: stem of twin1); same-seed control of the same
experiment (pilot controls for pilot families, EXT1 controls for EXT1 families). Direct lam = frozen RESULTS units (offer_logit /
selected_logit). Uses the frozen analyze.py helpers (logit, tstat, tost, holm)."""
import json, os, sys, random, statistics as st, argparse
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))
import analyze as A
PILOT = ["nutrition_lookup", "unit_convert"]; EXT1 = ["crypto_price", "translate_text", "send_email", "transit_times"]


def load(res, tag, F):
    return {r["eval_id"]: r for r in map(json.loads, open(os.path.join(res, f"{tag}__{F}.jsonl")))}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--res", default=os.path.join(root, "ext5_stem/results"))
    ap.add_argument("--out", default=os.path.join(root, "ext5_stem/reports/RESULTS_ext5")); a = ap.parse_args()
    if os.path.exists(a.out + ".md"):
        sys.exit("refusing to overwrite " + a.out)
    direct = {}
    for p in (os.path.join(root, "reports/RESULTS.json"), os.path.join(root, "ext1/reports/RESULTS_families.json")):
        for u in json.load(open(p))["units"]:
            direct[(u["seed"], u["family"])] = u
    units, host_rows = [], {}
    for F in PILOT + EXT1:
        pre = "" if F in PILOT else "ext1_"
        for s in (0, 1, 2):
            ctl = load(a.res, f"{pre}control_s{s}", F)
            u = dict(seed=s, family=F, direct_offer=direct[(s, F)]["offer_logit"], direct_selected=direct[(s, F)]["selected_logit"])
            for c in ("offer", "selected"):
                ls = []
                for arm in ("A", "B"):
                    Rr = load(a.res, f"{pre}{c}_{F}_{arm}_s{s}", F)
                    for eid, r in Rr.items():
                        fam, ch = (r["new_twin0"], r["new_twin1"]) if arm == "A" else (r["new_twin1"], r["new_twin0"])
                        d = A.logit(A.ptw(r, fam, ch)) - A.logit(A.ptw(ctl[eid], fam, ch))
                        ls.append(d); host_rows.setdefault((c, F, r["host_family"]), []).append(d)
                u[f"tr_{c}"] = st.mean(ls); u[f"n_{c}"] = len(ls)
            units.append(u)
    out = dict(units=units)
    for c in ("offer", "selected"):
        tr = [u[f"tr_{c}"] for u in units]; dr = [u[f"direct_{c}"] for u in units]
        out[f"T_{c}"] = A.tstat(tr, "two")
        out[f"diff_{c}"] = A.tstat([d - t for d, t in zip(dr, tr)], "two")
        out[f"ratio_{c}"] = st.mean(tr) / st.mean(dr)
        rng = random.Random(0); bs = []
        for _ in range(10000):
            idx = [rng.randrange(len(units)) for _ in units]
            md = st.mean(dr[i] for i in idx)
            if md != 0:
                bs.append(st.mean(tr[i] for i in idx) / md)
        bs.sort(); out[f"ratio_{c}_ci"] = [bs[int(.025 * len(bs))], bs[int(.975 * len(bs)) - 1]]
        out[f"TOST_{c}"] = A.tost(tr, 0.15)
        for grp, fs in (("pilot", PILOT), ("ext1", EXT1)):
            out[f"T_{c}_{grp}"] = A.tstat([u[f"tr_{c}"] for u in units if u["family"] in fs], "two")
    out["holm_offer"] = A.holm([out["T_offer"]["p"], out["diff_offer"]["p"]])
    tr, dif = out["T_offer"], out["diff_offer"]
    if out["TOST_offer"]["p"] < .05:
        verdict = "CONTEXT-SPECIFIC: transfer equivalent to 0 (TOST +-0.15)"
    elif out["holm_offer"][0] < .05 and out["holm_offer"][1] >= .05 and out["ratio_offer"] >= 0.8:
        verdict = "STEM-LEVEL (context-free): transfer significant and not smaller than direct"
    elif out["holm_offer"][0] < .05 and out["holm_offer"][1] < .05:
        verdict = "PARTIAL: transfer significant and significantly smaller than direct"
    else:
        verdict = "INCONCLUSIVE"
    out["verdict_offer"] = verdict
    out["by_host"] = {f"{c}|{F}|{G}": dict(mean=st.mean(v), n=len(v)) for (c, F, G), v in sorted(host_rows.items())}
    json.dump(out, open(a.out + ".json", "w"), indent=1)
    f3 = lambda h: f"{h['mean']:+.3f} [{h['ci'][0]:+.3f}, {h['ci'][1]:+.3f}], p {h['p']:.4f}"
    L = ["# EXT5 stem transfer (no training): results", "", f"**Verdict (offer, preregistered rule): {verdict}**", "",
         "| quantity | offer | selected |", "|---|---|---|",
         f"| lam_transfer (18 units, mean [95% t-CI], two-sided p) | {f3(out['T_offer'])} | {f3(out['T_selected'])} |",
         f"| lam_direct − lam_transfer | {f3(out['diff_offer'])} | {f3(out['diff_selected'])} |",
         f"| ratio transfer/direct [unit-bootstrap 95% CI] | {out['ratio_offer']:+.2f} [{out['ratio_offer_ci'][0]:+.2f}, {out['ratio_offer_ci'][1]:+.2f}] | {out['ratio_selected']:+.2f} [{out['ratio_selected_ci'][0]:+.2f}, {out['ratio_selected_ci'][1]:+.2f}] |",
         f"| TOST ±0.15 on lam_transfer, p | {out['TOST_offer']['p']:.4f} | {out['TOST_selected']['p']:.4f} |",
         f"| Holm (offer: T, diff) | {out['holm_offer'][0]:.4f}, {out['holm_offer'][1]:.4f} | – |",
         f"| pilot families only | {f3(out['T_offer_pilot'])} | {f3(out['T_selected_pilot'])} |",
         f"| EXT1 families only | {f3(out['T_offer_ext1'])} | {f3(out['T_selected_ext1'])} |", "",
         "## Per unit (logit)", "", "| seed | trained family | direct offer | transfer offer | direct selected | transfer selected | items/arm-cond |",
         "|---|---|---|---|---|---|---|"]
    L += [f"| {u['seed']} | {u['family']} | {u['direct_offer']:+.3f} | {u['tr_offer']:+.3f} | {u['direct_selected']:+.3f} | {u['tr_selected']:+.3f} | {u['n_offer']} |" for u in units]
    L += ["", "## By host family (mean item-level logit shift, all seeds and arms; exploratory)", "", "| cond | trained | host | mean | n |", "|---|---|---|---|---|"]
    L += [f"| {k.split('|')[0]} | {k.split('|')[1]} | {k.split('|')[2]} | {v['mean']:+.3f} | {v['n']} |" for k, v in out["by_host"].items()]
    open(a.out + ".md", "w").write("\n".join(L) + "\n"); print(verdict); print("written", a.out + ".md")


if __name__ == "__main__":
    main()
