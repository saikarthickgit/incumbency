"""Recomputes the numbers added to main_ieee.tex on 2026-12-23 from result files and checks that the text states them."""
import json, os, re, statistics as st, sys
from collections import defaultdict
from scipy import stats
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, f"{R}/scripts"); import analyze as A
L = lambda p: json.load(open(f"{R}/{p}")); T = re.sub(r"\s+", " ", open(f"{R}/paper/main_ieee.tex").read()); bad = 0
def ck(what, txt):
    global bad; ok = txt in T; bad += not ok; print("ok  " if ok else "FAIL", what, "|", txt)
sg = lambda x, d=3: f"{x:+.{d}f}"; p3 = lambda p, d=3: f"{p:.{d}f}".lstrip("0"); ci = lambda t, d=3: f"[${sg(t['ci'][0], d)}$, ${sg(t['ci'][1], d)}$]"
P, F, E3, E4, E5 = [L(x) for x in ("reports/RESULTS.json", "ext1/reports/RESULTS_families.json", "ext3_external/reports/EXT3_RESULTS.json", "ext4_glaive/reports/EXT4_RESULTS.json", "ext5_stem/reports/RESULTS_ext5.json")]
U = P["units"] + F["units"]; arms = [x for x in P["per_arm"] + F["per_arm"] if x["cond"] == "offer"]
ck("units negative", f"all {sum(u['offer_logit'] < 0 for u in U)} "); ck("arms", f"of the {len(arms)} single-arm shifts, {sum(x['did_logit'] < 0 for x in arms)} were negative")
t = A.tstat([u["offer_logit"] for u in U if u["family"] != "crypto_price"], "two"); ck("no crypto", f"average ${t['mean']:.3f}$ {ci(t)}")
r = L("ext1/reports/RESULTS_slots.json")["rows"]
def cor(X, Y, df): c = st.correlation(X, Y); return c, 2 * stats.t.sf(abs(c * (df / (1 - c * c)) ** .5), df)
g = defaultdict(list); [g[x["family"]].append(x) for x in r]; m = lambda x, c: x[c] - st.mean(y[c] for y in g[x["family"]])
c, p = cor([m(x, "supp") for x in r], [m(x, "did_logit") for x in r], 36 - 7); ck("within-family r", f"$r={sg(c, 2)}$ ($p={p3(p, 2)}$)")
q = sorted(r, key=lambda x: x["did_logit"])[1:]; c, p = cor([x["supp"] for x in q], [x["did_logit"] for x in q], 33); ck("minus extreme", f"$r={sg(c, 2)}$ ($p={p3(p, 2)}$)")
q = [x for x in r if x["study"] == "pilot"]; c, p = cor([x["supp"] for x in q], [x["did_logit"] for x in q], 10); ck("pilot r", f"($r={sg(c, 2)}$, $p={p3(p, 2)}$)")
t, d = E5["T_offer"], E5["diff_offer"]; ck("stem", f"${t['mean']:.3f}$ {ci(t)}"); ck("stem diff", f"difference ${d['mean']:.3f}$ {ci(d)}")
for k, n in (("ratio_offer", "offer"), ("ratio_selected", "sel")): ck("ratio " + n, f"{E5[k]:.2f} [{E5[k + '_ci'][0]:.2f}, {E5[k + '_ci'][1]:.2f}]")
ck("items", f"{min(u['n_offer'] for u in E5['units']) // 2}--{max(u['n_offer'] for u in E5['units']) // 2} items")
ck("EXT3 H1", f"($p={p3(E3['H1']['p'])}$)"); ck("EXT3 neg", f"{E3['n_units_offer_negative']} of 12 units"); assert E3["H2"]["pass"] and not E4["H2"]["pass"]
ck("EXT4 H1", f"(${E4['H1']['mean']:.3f}$)"); ck("EXT4 gate", f"$+{100 * E4['H2']['mean_ipg']:.1f}$"); s = E4["success_offer"]; ck("EXT4 success", f"(${100 * s['mean']:.1f}$ points, $p={p3(s['p'], 2)}$)")
fp = [A.tstat([st.mean(u["offer_logit"] for u in E["units"] if u["family"] == f) for f in sorted({u["family"] for u in E["units"]})], "two")["p"] for E in (E3, E4)]
ck("target level", f"($p={p3(fp[0], 2)}$ and $p={p3(fp[1], 2)}$, 4 targets each)"); ck("dose", f"{420 / 1428:.0%}".replace("%", r"\%") + " of pilot and " + f"{420 / 1344:.0%}".replace("%", r"\%"))
n = sum(os.path.exists(f"{R}/{b}/{x}/run_meta.json") for b in ("runs", "ext1/runs", "ext1/runs/families", "ext3_external/runs", "ext4_glaive/runs") for x in os.listdir(f"{R}/{b}")) + sum(os.path.exists(f"{R}/ext6_mechanism/results/meta/{x}/run_meta.json") for x in os.listdir(f"{R}/ext6_mechanism/results/meta")) + sum(os.path.exists(f"{R}/ext2_methods/results/meta/{x}/run_meta.json") for x in os.listdir(f"{R}/ext2_methods/results/meta")); ck("run count", f"All {n} training runs")
D = L("ext5_stem/reports/DESCRIBE_ext5.json"); w = D["win_by_family"]; fl = D["family_level"]
assert D["max_abs_err_vs_report"] < 1e-9 and D["units_negative"] == D["units"] == 18 and D["cells_negative"] == D["cells"]
ck("stem arms/cells", f"{D['arms_negative']} of {D['arms']} single-arm shifts and all {D['cells']} pairs"); ck("stem family level", f"${fl['mean']:.3f}$ {ci(fl)}, $p={p3(fl['p'])}$ (6 families")
ck("stem choices", f"{100 * D['win_offer']:.1f}\\% of these ties, against {100 * D['win_control']:.1f}\\%"); ck("stem abstract", f"won {100 * D['win_offer']:.0f}\\% of these ties instead of {100 * D['win_control']:.0f}\\%")
ck("stem range", f"from {100 * w['crypto_price'][0]:.1f}\\% after crypto\\_price to {100 * w['nutrition_lookup'][0]:.1f}\\% after nutrition")
assert min(w, key=lambda k: w[k][0]) == "crypto_price" and max(w, key=lambda k: w[k][0]) == "nutrition_lookup"
ck("Holm stem", f"Holm $p={p3(E5['holm_offer'][0], 4)}$"); ck("Holm diff", f"Holm $p={p3(E5['holm_offer'][1])}$")
E6, X6 = L("ext6_mechanism/reports/RESULTS_ext6.json"), L("ext6_mechanism/reports/DESCRIBE_ext6.json"); m1, m2, rs, w6, nf = E6["M1"], E6["M2"], E6["restored"], X6["wins"], X6["nopush_by_family"]
off6 = st.mean(u["offer"] for u in E6["units"]); assert E6["verdict"] == "CAUSE, RESIDUAL UNRESOLVED" and X6["units_up"] == 11 and len(E6["units"]) == 12
ck("EXT6 suppression", f"from ${X6['supp_offer']:.2f}$ to ${X6['supp_nopush']:.2f}$, in {X6['supp_weaker']} of {X6['arms']} arm-units"); ck("EXT6 means", f"from ${off6:.3f}$ to ${m2['mean']:.3f}$ logit")
ck("EXT6 M1", f"${sg(m1['mean'])}$ {ci(m1)} (Holm $p={p3(m1['p_holm'])}$; 11 of 12 units)"); ck("EXT6 restored", f"{100*rs['mean']:.0f}\\% [{100*rs['ci'][0]:.0f}\\%, {100*rs['ci'][1]:.0f}\\%]"); ck("EXT6 abstract", f"direct effect by {100*rs['mean']:.0f}\\%")
ck("EXT6 wins", f"won {100*w6['nopush']:.1f}\\% of ties, against {100*w6['offer']:.1f}\\% with the standard loss and {100*w6['control']:.1f}\\% for control")
ck("EXT6 no crypto", f"${sg(X6['no_crypto']['mean'])}$ {ci(X6['no_crypto'])} (post hoc)"); ck("EXT6 family", f"($p={p3(E6['family_level']['p'])}$, 4 families)")
ck("EXT6 M2", f"(${m2['mean']:.3f}$ {ci(m2)}, $p={p3(m2['p'])}$)"); ck("EXT6 TOST", f"(TOST $p={p3(E6['TOST']['p'], 2)}$)"); ck("EXT6 residual", f"(${nf['translate_text']:.3f}$), while two families are close to zero (${sg(nf['send_email'])}$ and ${sg(nf['transit_times'])}$)")
CM, X2 = L("ext2_methods/reports/COMPARE_methods.json"), L("ext2_methods/reports/DESCRIBE_ext2.json"); RD, RG = L("ext2_methods/reports/RESULTS_dpo.json"), L("ext2_methods/reports/RESULTS_grpo.json")
for k, n in (("sft", "SFT"), ("dpo", "DPO"), ("grpo", "GRPO")):
    h1, h2, x = CM["methods"][k]["H1"], CM["methods"][k]["H2"], X2["methods"][k]
    ck("EXT2 " + n, f"{n} & ${h1['mean']:.3f}$ & {ci(h1)} & {p3(h1['p'])} & ${sg(h2['mean'])}$ & {100*x['win_offer']:.1f}\\% & {100*x['control_success']:.1f}\\%"); assert h2["p"] < .05
ck("DPO Holm", f"Holm $p={p3(RD['H1']['p_holm'])}$, {sum(u['offer_logit'] < 0 for u in RD['units'])}/6 units negative"); ck("DPO gate", f"$+{100*RD['H2']['mean_ipg']:.1f}$ points would miss"); ck("DPO clip share", f"{100*X2['methods']['dpo']['saturated']:.0f}\\% of control ties")
q = [v["dpo"] for v in X2["clip"].values()]; assert all(x["neg"] == 6 and x["p"] < .02 for x in q); ck("DPO clip range", f"${max(x['mean'] for x in q):.3f}$ and ${min(x['mean'] for x in q):.3f}$")
assert sum(u["offer_logit"] < 0 for u in RG["units"]) == 3; ck("GRPO TOST", f"(TOST $p={p3(RG['TOST']['p'], 2)}$)"); ck("EXT2 contrasts", f"smallest Holm $p={p3(min(X2[k]['p_holm'] for k in ('sft-dpo', 'sft-grpo', 'dpo-grpo')), 2)}$")
rl = [l.split("|") for l in open(f"{R}/ext2_methods/reports/COMPARE_methods.md") if l.startswith("| offer_") and l.count("|") == 8]; assert len(rl) == 12; ck("GRPO sampled", f"{sum(int(x[7]) for x in rl)} of {sum(int(x[6]) for x in rl):,} rollouts")
q = [l.split("|") for l in open(f"{R}/ext2_methods/reports/COMPARE_methods.md") if l.startswith("| dpo |") and l.count("|") == 6][-1]
ck("DPO suppression", f"(mean $s={float(q[2]):+.2f}$, from ${float(q[3]):.2f}$ to ${float(q[4]):+.2f}$ across {int(q[5])} arm-units)")
print("FAILED" if bad else "ALL OK", bad); sys.exit(bool(bad))
