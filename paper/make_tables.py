"""LaTeX tables for the paper, generated from the frozen result JSON files (no hand-typed numbers).
Run from incumbency_offer/: ~/miniconda3/envs/postllm/bin/python paper/make_tables.py -> paper/tables/*.tex"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "paper", "tables")
os.makedirs(OUT, exist_ok=True)


def load(p):
    with open(os.path.join(ROOT, p)) as f:
        return json.load(f)


PILOT = load("reports/RESULTS.json")
FAM = load("ext1/reports/RESULTS_families.json")
MIX = load("ext1/reports/RESULTS_mix.json")
SEL = load("ext1/reports/RESULTS_sel210.json")
NICE = {"nutrition_lookup": "nutrition\\_lookup", "unit_convert": "unit\\_convert", "crypto_price": "crypto\\_price",
        "translate_text": "translate\\_text", "send_email": "send\\_email", "transit_times": "transit\\_times"}


def sg(x, d=3):
    return f"{x:+.{d}f}".replace("-", "$-$")


def pv(p):
    return "$<$.0001" if p < 1e-4 else f"{p:.4f}".lstrip("0")


def write(name, s):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(s)


# ---- Table: per-unit values
rows = []
for study, R in [("pilot", PILOT), ("replication", FAM)]:
    for u in sorted(R["units"], key=lambda u: (list(NICE).index(u["family"]), u["seed"])):
        rows.append(f"{study} & {NICE[u['family']]} & {u['seed']} & {sg(u['offer_logit'])} & "
                    f"[{sg(u['offer_logit_boot_ci'][0], 2)}, {sg(u['offer_logit_boot_ci'][1], 2)}] & "
                    f"{sg(u['selected_logit'])} & {100 * u['offer_P_familiar']:.1f} & {100 * u['selected_P_familiar']:.1f} & "
                    f"{u['offer_twin_mass']:.3f} \\\\")
    rows.append("\\midrule")
rows = rows[:-1]
write("tab_units.tex", "\n".join(rows) + "\n")


# ---- Table: preregistered tests
def trow(label, T, df, holm=True, onesided=False, scale=1.0, d=3):
    ph = pv(T["p_holm"]) if holm and "p_holm" in T else "--"
    dag = "$^{\\dagger}$" if onesided else ""
    return (f"{label} & {sg(T['mean'] * scale, d)} & [{sg(T['ci'][0] * scale, d)}, {sg(T['ci'][1] * scale, d)}] & {sg(T['t'], 2)} & {df} & "
            f"{pv(T['p'])}{dag} & {ph} \\\\")


lines = []
for name, R, df in [("Pilot (2 families, 6 units)", PILOT, 5), ("Replication (4 new families, 12 units)", FAM, 11)]:
    lines.append(f"\\multicolumn{{7}}{{l}}{{\\emph{{{name}}}}} \\\\")
    lines.append(trow("H1: $\\lambda_{\\text{offer}}\\neq 0$ (primary)", R["H1"], df))
    lines.append(trow("H2: $\\lambda_{\\text{sel}}>0$ (gate)", R["H2"], df, holm=False, onesided=True))
    lines.append(trow("H3: $\\lambda_{\\text{sel}}-\\lambda_{\\text{offer}}>0$", R["H3"], df, onesided=True))
    lines.append(trow("H1 on IPG points (secondary)", R["IPG_H1"], df, scale=100, d=2))
    lines.append(f"\\multicolumn{{7}}{{l}}{{\\quad mean IPG$_{{\\text{{sel}}}}$ = {R['H2']['mean_ipg'] * 100:+.2f} pts (gate floor +20) $\\Rightarrow$ "
                 f"{'PASS' if R['H2']['pass'] else 'FAIL'}; TOST $|\\lambda_{{\\text{{offer}}}}|<0.15$: p = {R['TOST']['p']:.4f} "
                 f"}} \\\\")
    lines.append("\\midrule")
lines = lines[:-1]
write("tab_tests.tex", "\n".join(lines) + "\n")

# ---- Table: dose / mixture
lines = []
for f in ["nutrition_lookup", "unit_convert"]:
    m = SEL["family_means"][f]
    lines.append(f"{NICE[f]} & {sg(m['offer'])} & {sg(m['mix'])} & {sg(m['sel210'])} & {sg(m['sel420'])} & "
                 f"{sg((m['offer'] + m['sel420']) / 2)} \\\\")
write("tab_dose_means.tex", "\n".join(lines) + "\n")


def drow(label, T, holm=True):
    ph = pv(T["p_holm"]) if holm and "p_holm" in T else "--"
    return f"{label} & {sg(T['mean'])} & [{sg(T['ci'][0])}, {sg(T['ci'][1])}] & {sg(T['t'], 2)} & {pv(T['p'])} & {ph} \\\\"


lines = [
    "\\multicolumn{6}{l}{\\emph{50\\% arm (preregistered; X1 primary)}} \\\\",
    drow("X1: $\\kappa\\neq 0$", MIX["X1_kappa"]),
    drow("X2: $\\lambda_{\\text{mix}}-\\lambda_{\\text{sel420}}\\neq 0$", MIX["X2_mix_minus_selected"]),
    drow("X3: $\\lambda_{\\text{mix}}\\neq 0$", MIX["X3_mix"], holm=False),
    drow("$r$ (descriptive; 0.5 = linear)", MIX["r"], holm=False),
    "\\midrule",
    "\\multicolumn{6}{l}{\\emph{210-selected-only arm (preregistered; Z1 primary)}} \\\\",
    drow("Z1: $\\lambda_{\\text{mix}}-\\lambda_{\\text{sel210}}\\neq 0$", SEL["Z1_mix_minus_sel210"]),
    drow("Z2: $\\lambda_{\\text{sel210}}-\\lambda_{\\text{sel420}}\\neq 0$", SEL["Z2_sel210_minus_sel420"]),
    drow("Z3: $Z_1-\\lambda_{\\text{offer}}/2\\neq 0$ (secondary)", SEL["Z3_offer_cost_vs_half_offer"], holm=False),
    drow("$\\lambda_{\\text{sel210}}$ (descriptive)", SEL["sel210"], holm=False),
]
write("tab_dose_tests.tex", "\n".join(lines) + "\n")
print("written to", OUT)
for k in ["pooled_gap", "pooled_dose_part", "pooled_offer_part"]:
    print(k, SEL[k])
print("lam_mix_mean", MIX["lam_mix_mean"], "linear", MIX["linear_prediction_mean"])
print("family extra", json.dumps(FAM.get("extra", {}))[:1500])

# ---- Table: external datasets (EXT3 BiasBusters, EXT4 Glaive), target-level means and preregistered tests (added 2026-12-23)
import statistics as _st
lines = []
for title, R, names in [("BiasBusters APIs (real, non-identical)", load("ext3_external/reports/EXT3_RESULTS.json"),
                         {"C2": "reverse geocoding", "C3": "news headlines", "C6": "email validation", "C8": "language detection"}),
                        ("Glaive v2 functions (identical twins)", load("ext4_glaive/reports/EXT4_RESULTS.json"),
                         {k: k.replace("_", "\\_") for k in ["calculate_discount", "generate_invoice", "search_books", "search_movies"]})]:
    lines.append(f"\\multicolumn{{4}}{{l}}{{\\emph{{{title}}}}} \\\\")
    for k, nm in names.items():
        u = [x for x in R["units"] if x["family"] == k]
        lines.append(f"{nm} & {sg(_st.mean(x['offer_logit'] for x in u))} & {sum(x['offer_logit'] < 0 for x in u)}/3 & {sg(_st.mean(x['selected_logit'] for x in u))} \\\\")
    h = R["H1"]
    gate = "pass" if R["H2"]["pass"] else "\\textbf{fail}"
    lines.append(f"\\textbf{{All 12 units}} & {sg(h['mean'])} & {R['n_units_offer_negative']}/12 & {sg(R['H2']['mean'])} \\\\")
    lines.append(f"\\multicolumn{{4}}{{l}}{{\\quad H1 [{sg(h['ci'][0])}, {sg(h['ci'][1])}], Holm $p={pv(h['p_holm'])}$; gate IPG {R['H2']['mean_ipg'] * 100:+.1f}: {gate}}} \\\\")
    lines.append("\\midrule")
write("tab_external.tex", "\n".join(lines[:-1]) + "\n")
