"""Result figures and tables for the ICAD manuscript. Every number is read from the frozen result JSON files; the only new
computations are the post hoc family-level robustness checks in tab_robust.tex. Run: python paper/icad2027/make_results.py"""
import itertools, json, os, statistics as st
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H))
J = lambda p: json.load(open(os.path.join(R, p)))
P, F, S, N = J("reports/RESULTS.json"), J("ext1/reports/RESULTS_families.json"), J("ext5_stem/reports/RESULTS_ext5.json"), J("ext6_mechanism/reports/RESULTS_ext6.json")
MIX, SEL, ERR = J("ext1/reports/RESULTS_mix.json"), J("ext1/reports/RESULTS_sel210.json"), J("ext1/reports/ERRORS_offer_control.json")
FAMS = ["nutrition_lookup", "unit_convert", "crypto_price", "translate_text", "send_email", "transit_times"]
SHORT = dict(zip(FAMS, ["nutrition", "units", "crypto", "translate", "email", "transit"]))
RED, BLUE, GREY, INK = "#c0392b", "#1f5fa8", "#8a8f94", "#1d1d1f"
plt.rcParams.update({"font.size": 7.5, "font.family": "Liberation Sans", "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42,
                     "axes.edgecolor": "#8a8f94", "axes.linewidth": .6, "xtick.color": INK, "ytick.color": INK, "mathtext.fontset": "dejavusans"})
os.makedirs(f"{H}/figures", exist_ok=True); os.makedirs(f"{H}/tables", exist_ok=True)
def save(f, n): f.savefig(f"{H}/figures/{n}.pdf", bbox_inches="tight", pad_inches=.02); plt.close(f)

# ---- Fig. 2: direct + transfer | loss change | single-tool misses
fig, ax = plt.subplots(1, 3, figsize=(7.16, 2.35), gridspec_kw=dict(width_ratios=[1.35, 1, 1], wspace=.42))
a = ax[0]
for i, f in enumerate(FAMS):
    for k, c, m, dy, lab in (("direct_offer", RED, "o", -.17, "rejected tool itself"), ("tr_offer", BLUE, "^", .17, "unrelated tools, same brand")):
        v = [u[k] for u in S["units"] if u["family"] == f]
        a.scatter(v, [i + dy] * 3, s=17, color=c, marker=m, edgecolor="white", linewidth=.5, zorder=3, label=lab if i == 0 else None)
        a.plot([st.mean(v)] * 2, [i + dy - .15, i + dy + .15], color=c, lw=1.8, zorder=2)
a.axvline(0, color=INK, lw=.8, ls="--"); a.axhline(1.5, color="#c9ccd0", lw=.7)
for y, s in ((.5, "pilot"), (3.5, "replication")): a.text(.38, y, s, fontsize=6.5, color="#55585c", rotation=270, va="center", ha="left")
a.set_yticks(range(6)); a.set_yticklabels([SHORT[f] for f in FAMS]); a.invert_yaxis(); a.set_xlim(-5, .3); a.set_xlabel("preference shift λ (logit)")
a.legend(fontsize=6.5, frameon=False, loc="upper left", handletextpad=.2, borderpad=0); a.set_title("(a) Avoidance follows the brand", fontsize=8, loc="left")
a = ax[1]
for i, f in enumerate(FAMS[2:]):
    for j, u in enumerate([u for u in N["units"] if u["family"] == f]):
        y = i + (j - 1) * .2
        a.plot([u["offer"], u["nopush"]], [y, y], color="#c9ccd0", lw=1.1, zorder=1)
        a.scatter(u["offer"], y, s=17, color=RED, edgecolor="white", linewidth=.5, zorder=3, label="standard loss" if i == j == 0 else None)
        a.scatter(u["nopush"], y, s=17, color="white", edgecolor=RED, linewidth=1, zorder=3, label="push removed" if i == j == 0 else None)
a.axvline(0, color=INK, lw=.8, ls="--"); a.set_yticks(range(4)); a.set_yticklabels([SHORT[f] for f in FAMS[2:]]); a.set_ylim(3.45, -.75); a.set_xlim(-5, .5)
a.set_xlabel("preference shift λ (logit)"); a.legend(fontsize=6.5, frameon=False, loc="lower left", handletextpad=.2, borderpad=0)
a.set_title("(b) Removing the push", fontsize=8, loc="left")
a = ax[2]; fs = ["crypto_price", "translate_text", "transit_times", "send_email"]
ctl = {f: sum(r.get("solo_fail_familiar", 0) for r in ERR["rows"] if r["family"] == f and r["cond"] == "control") for f in fs}
for i, f in enumerate(fs):
    for dy, v, kw in ((-.27, N["solo_miss"][f]["offer"][0], dict(color=RED)), (0, N["solo_miss"][f]["nopush"][0], dict(color="white", edgecolor=RED, linewidth=1)), (.27, ctl[f], dict(color=GREY))):
        a.barh(i + dy, 100 * v / 240, .23, label=(["standard loss", "push removed", "control"][round((dy + .27) / .27)]) if i == 0 else None, **kw)
        a.text(100 * v / 240 + .7, i + dy, str(v), va="center", fontsize=6.3, color=INK)
a.set_yticks(range(4)); a.set_yticklabels([SHORT[f] for f in fs]); a.invert_yaxis(); a.set_xlabel("% of 240 items missed"); a.set_xlim(0, 40)
a.legend(fontsize=6.5, frameon=False, loc="lower right", handlelength=1, borderpad=0); a.set_title("(c) Missed when it is the only fit", fontsize=8, loc="left")
save(fig, "results")

# ---- Fig. 3: selections vs rejections
fig, ax = plt.subplots(figsize=(3.45, 1.75)); K = ["offer", "mix", "sel210", "sel420"]
for f, c, m in (("unit_convert", BLUE, "o"), ("nutrition_lookup", RED, "s")):
    for u in (u for u in SEL["units"] if u["family"] == f): ax.scatter(range(4), [u[k] for k in K], s=9, color=c, marker=m, alpha=.35, linewidth=0)
    v = [SEL["family_means"][f][k] for k in K]; ax.plot(range(4), v, color=c, marker=m, ms=4.5, lw=1.6)
    ax.scatter([1], [(v[0] + v[3]) / 2], marker="x", s=26, color=c, linewidth=1.3, zorder=4)
    ax.text(3.08, v[3], SHORT[f], color=INK, va="center")
ax.scatter([], [], marker="x", s=26, color=INK, linewidth=1.3, label="midpoint of first and last"); ax.legend(fontsize=6.5, frameon=False, loc="upper left", borderpad=0)
ax.axhline(0, color=INK, lw=.8, ls="--"); ax.set_xticks(range(4)); ax.set_xticklabels(["0 sel.\n420 rej.", "210 sel.\n210 rej.", "210 sel.\n0 rej.", "420 sel.\n0 rej."]); ax.set_xlim(-.2, 3.7); ax.set_ylabel("shift λ (logit)")
save(fig, "dose")

# ---- tables
sg = lambda x, d=3: f"${x:+.{d}f}$"
def pv(p): return "$<$.0001" if p < 1e-4 else (f"{p:.4f}" if p < .001 else f"{p:.3f}").lstrip("0")
def row(l, T, holm=None, dag=False, s=1):
    h = T.get("p_holm") if holm is None else holm
    return f"{l} & {sg(T['mean']*s)} & [{sg(T['ci'][0]*s)}, {sg(T['ci'][1]*s)}] & ${T['t']:.2f}$ ({T['n']-1}) & {pv(T['p'])}{'$^{*}$' if dag else ''} & {'--' if h in (None, False) else pv(h)} \\\\"
w = lambda n, L: open(f"{H}/tables/{n}.tex", "w").write("\n".join(L) + "\n")
hd = lambda s: f"\\multicolumn{{6}}{{@{{}}l}}{{\\emph{{{s}}}}} \\\\"
L = []
for nm, X in (("Pilot: 2 families, 6 units", P), ("Replication: 4 new families, 12 units", F)):
    L += [hd(nm), row(r"H1\ \ rejected tool, $\lambda_{\mathrm{off}}\neq0$ (primary)", X["H1"]), row(r"H2\ \ selected tool, $\lambda_{\mathrm{sel}}>0$ (gate)", X["H2"], False, True),
          row(r"H3\ \ $\lambda_{\mathrm{sel}}-\lambda_{\mathrm{off}}>0$", X["H3"], None, True), r"\addlinespace[2pt]"]
L += [hd("Brand transfer: 6 trained families, 18 units, no further training"), row(r"T1\ \ same brand on unrelated tools, $\lambda_{\mathrm{tr}}\neq0$", S["T_offer"], S["holm_offer"][0]),
      row(r"T2\ \ $\lambda_{\mathrm{off}}-\lambda_{\mathrm{tr}}\neq0$", S["diff_offer"], S["holm_offer"][1]), r"\addlinespace[2pt]",
      hd("Loss change: 4 replication families, 12 units"), row(r"M1\ \ push removed $-$ standard loss $\neq0$", N["M1"]), row(r"M2\ \ remaining shift with push removed $\neq0$", N["M2"]), r"\addlinespace[2pt]",
      hd("Mixtures: pilot families, 6 units"), row(r"X1\ \ departure from linear mixing, $\kappa\neq0$", MIX["X1_kappa"]), row(r"X2\ \ $\lambda_{\mathrm{mix}}-\lambda_{\mathrm{sel}}\neq0$", MIX["X2_mix_minus_selected"]),
      row(r"Z1\ \ adding 210 rejections, $\lambda_{\mathrm{mix}}-\lambda_{210}\neq0$", SEL["Z1_mix_minus_sel210"]), row(r"Z2\ \ halving selections, $\lambda_{210}-\lambda_{\mathrm{sel}}\neq0$", SEL["Z2_sel210_minus_sel420"])]
w("tab_tests", L)
def tt(x):
    n = len(x); m = st.mean(x); se = st.stdev(x) / n ** .5; h = stats.t.ppf(.975, n - 1) * se
    return m, m - h, m + h, 2 * stats.t.sf(abs(m / se), n - 1)
def robust(l, U):
    fs = list(dict.fromkeys(f for f, _ in U)); fm = [st.mean(v for f, v in U if f == g) for g in fs]; m, a, b, p = tt(fm)
    obs = abs(sum(fm)); al = list(itertools.product((1, -1), repeat=len(fm))); q = sum(abs(sum(s * x for s, x in zip(z, fm))) >= obs - 1e-12 for z in al) / len(al)
    lo = [st.mean(v for f, v in U if f != g) for g in fs]
    return f"{l} & {len(fs)} & [{sg(a,2)}, {sg(b,2)}] & {pv(p)} & {pv(q)} & {sg(min(lo),2)} to {sg(max(lo),2)} \\\\"
w("tab_robust", [robust(r"$\lambda_{\mathrm{off}}$", [(u["family"], u["direct_offer"]) for u in S["units"]]), robust(r"$\lambda_{\mathrm{tr}}$", [(u["family"], u["tr_offer"]) for u in S["units"]]),
                 robust("M1", [(u["family"], u["nopush"] - u["offer"]) for u in N["units"]])])
L = []
for t, X, nm in (("BiasBusters: real, non-identical APIs", J("ext3_external/reports/EXT3_RESULTS.json"), dict(C2="reverse geocoding", C3="news headlines", C6="email validation", C8="language detection")),
                 ("Glaive v2: real queries, identical twins", J("ext4_glaive/reports/EXT4_RESULTS.json"), {k: k.replace("_", " ") for k in ("calculate_discount", "generate_invoice", "search_books", "search_movies")})):
    L.append(f"\\multicolumn{{4}}{{@{{}}l}}{{\\emph{{{t}}}}} \\\\")
    for k, n in nm.items():
        u = [x for x in X["units"] if x["family"] == k]; L.append(f"{n} & {sg(st.mean(x['offer_logit'] for x in u))} & {sum(x['offer_logit'] < 0 for x in u)}/3 & {sg(st.mean(x['selected_logit'] for x in u))} \\\\")
    h = X["H1"]; L += [f"All 12 units & {sg(h['mean'])} & {X['n_units_offer_negative']}/12 & {sg(X['H2']['mean'])} \\\\",
        f"\\multicolumn{{4}}{{@{{}}l}}{{\\ \\ 95\\% CI [{sg(h['ci'][0])}, {sg(h['ci'][1])}], $p={pv(h['p'])}$; gate {'passed' if X['H2']['pass'] else 'failed'} ({100*X['H2']['mean_ipg']:+.1f} points)}} \\\\", r"\addlinespace[2pt]"]
w("tab_external", L[:-1])
