"""Figures for the paper. Every plotted number is read from the frozen result JSON files; nothing is typed in by hand.
Run: ~/miniconda3/envs/postllm/bin/python paper/make_figures.py  (from incumbency_offer/)
Writes paper/figures/*.pdf (for LaTeX) and *.png (previews)."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "paper", "figures")
os.makedirs(OUT, exist_ok=True)


def load(p):
    with open(os.path.join(ROOT, p)) as f:
        return json.load(f)


PILOT = load("reports/RESULTS.json")
FAM = load("ext1/reports/RESULTS_families.json")
SEL210 = load("ext1/reports/RESULTS_sel210.json")
MIX = load("ext1/reports/RESULTS_mix.json")
SLOTS = load("ext1/reports/RESULTS_slots.json")
ERR = load("ext1/reports/ERRORS_offer_control.json")

plt.rcParams.update({"font.size": 8, "font.family": "serif", "axes.spines.top": False, "axes.spines.right": False,
                     "pdf.fonttype": 42})
C_OFF, C_SEL, C_MIX, C_S210, C_CTL = "#c0392b", "#1f5fa8", "#7d3c98", "#16a085", "#7f8c8d"
NICE = {"nutrition_lookup": "nutrition", "unit_convert": "unit_convert", "crypto_price": "crypto_price",
        "translate_text": "translate", "send_email": "send_email", "transit_times": "transit"}


def keybox(ax, text, loc=(0.01, 0.99), va="top", ha="left"):
    ax.text(*loc, text, transform=ax.transAxes, va=va, ha=ha, fontsize=6.3,
            bbox=dict(boxstyle="round,pad=0.35", fc="#fbfbf4", ec="#999999", lw=0.6))


def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".pdf"), bbox_inches="tight")
    fig.savefig(os.path.join(OUT, name + ".png"), dpi=170, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 1: design
def fig_design():
    fig, ax = plt.subplots(figsize=(7.0, 3.55))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 52)
    ax.axis("off")
    cols = {"F": "#f5b7b1", "C": "#aed6f1", "B": "#e5e7e9", "S": "#f9e79f", "L": "#abebc6"}

    def tool(x, y, kind, label, w=11.2, label_ok=False):
        ax.add_patch(FancyBboxPatch((x, y), w, 3.0, boxstyle="round,pad=0.25", fc=cols[kind],
                                    ec="#1e8449" if label_ok else "#555555", lw=1.8 if label_ok else 0.5))
        ax.text(x + w / 2, y + 1.5, label, ha="center", va="center", fontsize=6.0)

    def panel(x0, title, query, tools, note):
        ax.add_patch(FancyBboxPatch((x0, 13.2), 30, 34.5, boxstyle="round,pad=0.4", fc="white", ec="#333333", lw=0.8))
        ax.text(x0 + 15, 49.3, title, ha="center", va="center", fontsize=8, weight="bold")
        ax.text(x0 + 1, 45.3, "query: " + query, fontsize=6.3, va="center", style="italic")
        ax.text(x0 + 1, 42.2, "6 offered tools (catalog):", fontsize=6.3, va="center")
        for i, (k, lab, ok) in enumerate(tools):
            tool(x0 + 1.5 + (i % 2) * 14.2, 37.0 - (i // 2) * 4.3, k, lab, label_ok=ok)
        ax.text(x0 + 15, 20.0, note, ha="center", va="center", fontsize=6.2, linespacing=1.25)

    panel(1, "offer-only (treatment)", "\"weather in Oslo tomorrow?\"",
          [("L", "label tool", True), ("F", "FAMILIAR twin", False), ("B", "background", False),
           ("B", "background", False), ("B", "background", False), ("B", "background", False)],
          "familiar twin is OFFERED\nbut never the answer\n(420 training items)")
    panel(35, "control", "\"weather in Oslo tomorrow?\"",
          [("L", "label tool", True), ("B", "substitute bkg", False), ("B", "background", False),
           ("B", "background", False), ("B", "background", False), ("B", "background", False)],
          "identical item, familiar twin\nreplaced by another tool\n(differs by ONE tool name)")
    panel(69, "selected (positive control)", "\"calories in 1 cup oats\"",
          [("F", "FAMILIAR twin", True), ("S", "sibling family", False), ("B", "background", False),
           ("B", "background", False), ("B", "background", False), ("B", "background", False)],
          "familiar twin is OFFERED\nand IS the answer\n(420 training items)")
    # evaluation strip
    ax.add_patch(FancyBboxPatch((1, 0.3), 98, 11.2, boxstyle="round,pad=0.4", fc="#fdfefe", ec="#333333", lw=0.8))
    ax.text(2, 9.9, "Evaluation (held-out TIE item, target family, both twin orders):", fontsize=6.5, weight="bold", va="center")
    tool(2, 3.4, "F", "familiar twin", w=10.5)
    tool(14, 3.4, "C", "challenger twin", w=10.5)
    tool(26, 3.4, "S", "sibling", w=8)
    tool(35.5, 3.4, "B", "background", w=9)
    ax.text(47.5, 4.9, r"$p=P(\mathrm{familiar})\,/\,[P(\mathrm{familiar})+P(\mathrm{challenger})]$" "\n"
            r"$\lambda$ = mean of [logit $p$(trained) $-$ logit $p$(same-seed control)]" "\n"
            "twins: identical tools; names differ only in a brand stem\n"
            "green border = training label", fontsize=5.9, va="center", linespacing=1.25)
    save(fig, "fig1_design")


# ---------------------------------------------------------------- Figure 2: lambda per unit
def fig_units():
    units = [(u["family"], u["seed"], u["offer_logit"], u["selected_logit"], "pilot") for u in PILOT["units"]]
    units += [(u["family"], u["seed"], u["offer_logit"], u["selected_logit"], "families") for u in FAM["units"]]
    fams = ["nutrition_lookup", "unit_convert", "crypto_price", "translate_text", "send_email", "transit_times"]
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.9), sharey=True, gridspec_kw={"width_ratios": [1, 1.25]})
    for ax, idx, col, title in [(axes[0], 2, C_OFF, r"offer-only: $\lambda_{\mathrm{offer}}$"),
                                (axes[1], 3, C_SEL, r"selected: $\lambda_{\mathrm{sel}}$")]:
        for yi, f in enumerate(fams):
            vals = [u[idx] for u in units if u[0] == f]
            ax.scatter(vals, [yi + (s - 1) * 0.12 for s in range(len(vals))], s=14, color=col, alpha=0.75, zorder=3,
                       edgecolor="none")
            m = sum(vals) / len(vals)
            ax.plot([m, m], [yi - 0.3, yi + 0.3], color="black", lw=1.6, zorder=4)
        ax.axvline(0, color="#555555", lw=0.8, ls="--")
        ax.axhline(1.5, color="#bbbbbb", lw=0.6)
        ax.set_title(title, fontsize=8.5)
        ax.set_xlabel(r"logit shift vs same-seed control ($\lambda$)")
    axes[0].set_yticks(range(len(fams)))
    axes[0].set_yticklabels([NICE[f] + (" (pilot)" if i < 2 else "") for i, f in enumerate(fams)])
    axes[0].invert_yaxis()
    keybox(axes[0], "dot = one seed (unit = seed x family)\nbar = family mean of 3 seeds\n"
                    r"$\lambda<0$: familiar twin LESS preferred" "\n" r"$\lambda>0$: familiar twin MORE preferred",
           loc=(0.02, 0.98), va="top")
    h1p, h1f = PILOT["H1"], FAM["H1"]
    axes[1].text(0.98, 0.02, f"pilot H1: {h1p['mean']:+.3f} [{h1p['ci'][0]:+.3f}, {h1p['ci'][1]:+.3f}]\n"
                             f"4-family H1: {h1f['mean']:+.3f} [{h1f['ci'][0]:+.3f}, {h1f['ci'][1]:+.3f}]\n"
                             f"(offer means; 95% t-CI)", transform=axes[1].transAxes, ha="right", va="bottom",
                 fontsize=6.3, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#999999", lw=0.6))
    save(fig, "fig2_units")


# ---------------------------------------------------------------- Figure 3: dose / mixture
def fig_dose(layout=(1, 2), figsize=(7.0, 2.7), name="fig3_dose"):
    conds = [("offer", "0 sel.\n420 rej."), ("mix", "210 sel.\n210 rej."), ("sel210", "210 sel.\n0 rej."),
             ("sel420", "420 sel.\n0 rej.")]
    fig, axes = plt.subplots(*layout, figsize=figsize)
    for ax, f in zip(axes, ["nutrition_lookup", "unit_convert"]):
        us = [u for u in SEL210["units"] if u["family"] == f]
        for u in us:
            ax.plot(range(4), [u[c] for c, _ in conds], color="#999999", lw=0.8, marker="o", ms=3, zorder=2)
        fm = SEL210["family_means"][f]
        ax.plot(range(4), [fm[c] for c, _ in conds], color="black", lw=1.8, marker="o", ms=5, zorder=3,
                label="family mean")
        mid = (fm["offer"] + fm["sel420"]) / 2
        ax.scatter([1], [mid], marker="x", s=40, color=C_MIX, zorder=4, label="linear midpoint of offer & sel420")
        ax.axhline(0, color="#555555", lw=0.8, ls="--")
        ax.set_xticks(range(4))
        ax.set_xticklabels([f"{c}\n({lab})" for c, lab in conds], fontsize=6.5)
        ax.set_title(NICE[f], fontsize=8.5)
        ax.set_ylabel(r"$\lambda$ (logit shift vs control)")
    axes[0].legend(fontsize=6.2, loc="upper left", frameon=False)
    key = ("sel. = items where the familiar twin is offered AND is the label\n"
           "rej. = items where it is offered as a distractor and NOT the label\ngrey line = one seed")
    if layout[0] == 1:
        keybox(axes[1], key.replace(" is offered AND", "\nis offered AND").replace(" as a distractor", "\nas a distractor"),
               loc=(0.98, 0.03), va="bottom", ha="right")
    fig.tight_layout()
    if layout[0] == 2:
        fig.text(0.5, -0.005, key, ha="center", va="top", fontsize=6.3,
                 bbox=dict(boxstyle="round,pad=0.35", fc="#fbfbf4", ec="#999999", lw=0.6))
    save(fig, name)


# ---------------------------------------------------------------- Figure 4: mechanism
def fig_mech(layout=(1, 2), figsize=(7.0, 2.7), name="fig4_mechanism"):
    rows = SLOTS["rows"]
    fig, axes = plt.subplots(*layout, figsize=figsize, sharey=True)
    for ax, key, xl, ck in [(axes[0], "base_logP", r"base model mean $\log P$(familiar) on its training slot items", "base_logP"),
                            (axes[1], "supp", r"suppression $s$ = mean $[\log P_{\mathrm{offer}}-\log P_{\mathrm{control}}]$", "supp")]:
        for study, col, mk in [("pilot", "#e67e22", "o"), ("families", "#2c3e50", "s")]:
            R = [r for r in rows if r["study"] == study and r.get(key) is not None]
            ax.scatter([r[key] for r in R], [r["did_logit"] for r in R], s=14, color=col, marker=mk, alpha=0.8,
                       label=f"{study} ({len(R)} arm-units)", edgecolor="none")
        c = SLOTS["corr"]["all"][ck]
        ax.set_title(f"all 36: Pearson r = {c['pearson']:+.2f} (p = {c['pearson_p']:.3f})", fontsize=7.5)
        ax.set_xlabel(xl, fontsize=7)
        ax.axhline(0, color="#555555", lw=0.6, ls="--")
    for a in axes:
        a.set_ylabel("held-out offer shift (logit)")
    axes[0].legend(fontsize=6.2, frameon=False, loc="lower left")
    keybox(axes[1], "arm-unit = seed x family x arm\nslot item = training query on which\nthe familiar twin is a distractor\n"
                    r"$s<0$: offer model pushed the twin down" "\non its own training items", loc=(0.98, 0.03), va="bottom", ha="right")
    fig.tight_layout()
    save(fig, name)


# ---------------------------------------------------------------- Figure 5: routing harm
def fig_harm():
    fams = ["unit_convert", "crypto_price", "translate_text", "transit_times"]
    get = {(r["family"], r["arm"], r["cond"]): r for r in ERR["rows"]}
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8), gridspec_kw={"width_ratios": [1.3, 1], "wspace": 0.5})
    labels, off, ctl = [], [], []
    for f in fams:
        for a in "AB":
            labels.append({"unit_convert": "unit", "crypto_price": "crypto", "translate_text": "transl.", "transit_times": "transit"}[f] + f" {a}")
            off.append(get[(f, a, "offer")].get("solo_fail_familiar", 0))
            ctl.append(get[(f, a, "control")].get("solo_fail_familiar", 0))
    x = range(len(labels))
    axes[0].bar([i - 0.2 for i in x], off, 0.4, color=C_OFF, label="offer-only model")
    axes[0].bar([i + 0.2 for i in x], ctl, 0.4, color=C_CTL, label="matched control")
    axes[0].set_xticks(list(x))
    axes[0].set_xticklabels(labels, fontsize=6.5, rotation=35, ha="right")
    axes[0].set_ylabel("SOLO failures (of 120)")
    axes[0].set_title("SOLO: only the familiar twin offered", fontsize=8)
    axes[0].legend(fontsize=6.2, frameon=False, loc="upper right")
    keybox(axes[0], "failure = scorer's top choice is not the\noffered twin (the only correct tool)\nA/B = arm (which twin is familiar)",
           loc=(0.99, 0.66), ha="right")
    fams2 = ["nutrition_lookup", "unit_convert", "crypto_price", "translate_text", "send_email", "transit_times"]
    labels, off, ctl = [], [], []
    for f in fams2:
        for a in "AB":
            labels.append(f"{NICE[f]} {a}")
            off.append(get[(f, a, "offer")]["tie_success"] / get[(f, a, "offer")]["tie_n"])
            ctl.append(get[(f, a, "control")]["tie_success"] / get[(f, a, "control")]["tie_n"])
    y = range(len(labels))
    axes[1].barh([i - 0.2 for i in y], off, 0.4, color=C_OFF)
    axes[1].barh([i + 0.2 for i in y], ctl, 0.4, color=C_CTL)
    axes[1].set_yticks(list(y))
    axes[1].set_yticklabels(labels, fontsize=5.8)
    axes[1].invert_yaxis()
    axes[1].set_xlim(0.5, 1.0)
    axes[1].set_xlabel("TIE greedy task success (240 generations)")
    axes[1].set_title("TIE: both twins offered", fontsize=8)
    keybox(axes[1], "success = executor accepts the call: correct family\n(either twin) and exact gold arguments; red = offer-only, grey = control",
           loc=(0.0, -0.22), va="top")
    save(fig, "fig5_harm")


# ---------------------------------------------------------------- Figure 6: brand-stem transfer (EXT5)
def fig_stem():
    U = load("ext5_stem/reports/RESULTS_ext5.json")["units"]
    fig, ax = plt.subplots(figsize=(3.5, 2.6))
    st = {"nutrition_lookup": ("#e69f00", "o"), "unit_convert": ("#8c564b", "s"), "crypto_price": ("#c0392b", "^"),
          "translate_text": ("#1f5fa8", "D"), "send_email": ("#16a085", "v"), "transit_times": ("#7d3c98", "P")}
    lo = min(min(u["direct_offer"], u["tr_offer"]) for u in U) * 1.08
    ax.plot([lo, 0], [lo, 0], color="#777777", lw=0.8, ls="--", zorder=1)
    ax.axhline(0, color="#bbbbbb", lw=0.6); ax.axvline(0, color="#bbbbbb", lw=0.6)
    for f, (c, m) in st.items():
        ax.scatter([u["direct_offer"] for u in U if u["family"] == f], [u["tr_offer"] for u in U if u["family"] == f],
                   s=22, color=c, marker=m, edgecolor="white", linewidth=0.4, zorder=3, label=NICE[f])
    ax.set_xlabel("shift for the offered tool (logit)"); ax.set_ylabel("shift for unrelated tools\nwith the same brand (logit)")
    ax.legend(fontsize=6.3, frameon=False, loc="lower right", title="trained family", title_fontsize=6.3)
    save(fig, "fig6_stem")


if __name__ == "__main__":
    fig_design()
    fig_units()
    fig_dose()
    fig_mech()
    fig_harm()
    fig_dose((2, 1), (3.5, 4.6), "fig3_dose_col")
    fig_mech((2, 1), (3.5, 5.0), "fig4_mechanism_col")
    fig_stem()
    print("written to", OUT)
