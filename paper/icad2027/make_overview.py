"""Overview diagram (Fig. 1). Writes figures/overview.svg (live, editable text) and figures/overview.pdf (vector, for LaTeX).
Headline numbers are read from the result JSON files. Run: python paper/icad2027/make_overview.py   (needs cairosvg)"""
import json, os
from html import escape
import cairosvg

H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H))
J = lambda p: json.load(open(os.path.join(R, p)))
P, F, S, N, M = (J(p) for p in ("reports/RESULTS.json", "ext1/reports/RESULTS_families.json", "ext5_stem/reports/RESULTS_ext5.json",
                                "ext6_mechanism/reports/RESULTS_ext6.json", "ext1/reports/RESULTS_mix.json"))
W, HT = 1432, 716            # 200 units = 1 inch in print (7.16 in wide)
RED, BLUE, GREEN, INK, MUTE, LINE = "#c0392b", "#1f5fa8", "#1e7d43", "#1d1d1f", "#55585c", "#b9bdc2"
o = []
def rect(x, y, w, h, fill="#fff", stroke=LINE, sw=1.5, r=8): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def text(x, y, s, size=20, fill=INK, w="normal", a="start", it=False):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{a}"{" font-style=%sitalic%s" % (chr(34), chr(34)) if it else ""}>{escape(s)}</text>')
def chip(x, y, label, kind, w=72, answer=False):
    fill, ink = {"A": (RED, "#fff"), "B": (BLUE, "#fff"), "o": ("#e9ebee", MUTE), "ok": ("#dcefe3", GREEN)}[kind]
    rect(x, y, w, 32, fill, GREEN if answer else "none", 4 if answer else 0, 6)
    text(x + w / 2, y + 22, label, 17, ink, "bold" if kind != "o" else "normal", "middle")
def panel(x, y, w, h, n, title):
    rect(x, y, w, h, "#fbfbfc")
    o.append(f'<circle cx="{x+26}" cy="{y+27}" r="15" fill="{INK}"/>'); text(x + 26, y + 34, str(n), 20, "#fff", "bold", "middle")
    text(x + 50, y + 34, title, 22, INK, "bold")
def arrow(x1, y1, x2, y2): o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="3" marker-end="url(#a)"/>')

# 1 exposure
panel(6, 6, 484, 474, 1, "Controlled exposure in training logs")
rows = [("Offer-only: brand A is shown, never the answer", [("answer", "ok", 1), ("brand A", "A", 0)]),
        ("Control: same item, brand A swapped out", [("answer", "ok", 1), ("tool", "o", 0)]),
        ("Selected: brand A is shown and is the answer", [("brand A", "A", 1), ("tool", "o", 0)])]
for i, (cap, first) in enumerate(rows):
    y = 62 + i * 100; text(22, y + 20, cap, 20)
    for k in range(6):
        l, kd, an = first[k] if k < 2 else ("tool", "o", 0); chip(22 + k * 77, y + 34, l, kd, answer=bool(an))
text(22, 384, "Mix: 210 selected + 210 shown and rejected", 20)
text(22, 410, "Sel210: 210 selected, no rejections", 20)
text(22, 442, "420 treated items per run; everything else is", 19, MUTE); text(22, 465, "identical. Brand B never appears in training.", 19, MUTE)
arrow(494, 243, 520, 243)

# 2 objective
panel(526, 6, 404, 474, 2, "Push on the rejected name")
text(542, 70, "Direct loss gradient on brand A's name", 19, MUTE); text(542, 93, "token u when it is shown but not the label", 19, MUTE)
ob = [("SFT", "π(u)", "always pushed down", RED), ("SFT, push removed", "0", "same prompts, same labels", MUTE),
      ("DPO", "βw", "only where A is the rejected call", RED), ("GRPO", "−A/N", "only if the model samples A", MUTE)]
for i, (n, g, d, c) in enumerate(ob):
    y = 112 + i * 90; rect(542, y, 372, 78, "#fff"); text(556, y + 32, n, 21, INK, "bold"); text(556, y + 60, d, 19, MUTE); text(900, y + 34, g, 25, c, "bold", "end")
arrow(934, 243, 960, 243)

# 3 evaluation
panel(966, 6, 460, 474, 3, "Held-out tests")
text(982, 74, "Tie: identical twins A and B, both orders", 20); chip(982, 86, "brand A", "A"); text(1066, 109, "vs", 19, MUTE); chip(1094, 86, "brand B", "B")
text(1182, 109, "λ = change in log-odds", 19, MUTE)
text(982, 162, "Brand transfer: unrelated tools, same names", 20); chip(982, 174, "A_nutrition", "A", 116); text(1108, 197, "vs", 19, MUTE); chip(1136, 174, "B_nutrition", "B", 116)
text(982, 250, "Alone: brand A is the only correct tool", 20); chip(982, 262, "brand A", "A", answer=True)
for k in range(3): chip(1062 + k * 77, 262, "tool", "o")
text(982, 338, "External: BiasBusters APIs, Glaive functions", 20)
text(982, 384, "Unit of analysis: seed × tool family", 19, MUTE); text(982, 410, "3 seeds, 6 families, both brand roles", 19, MUTE)
text(982, 436, "282 training runs; tests and decision rules", 19, MUTE); text(982, 462, "fixed before each set of runs", 19, MUTE)

# 4 findings
panel(6, 494, 1420, 216, 4, "What we found (λ below zero means the model avoids brand A)")
sg = lambda x, d: f"{x:+.{d}f}".replace("-", "−")
n_neg = sum(u["offer_logit"] < 0 for u in P["units"] + F["units"]); assert n_neg == 18
cards = [(f"{sg(P['H1']['mean'],2)} / {sg(F['H1']['mean'],2)}", ["Avoidance", "pilot / replication,", "all 18 units negative"], RED),
         (f"{S['ratio_offer']:.2f}×", ["Follows the brand", "same avoidance on", "unrelated tools"], RED),
         (f"−{100*N['restored']['mean']:.0f}%", ["Mostly the loss", "avoidance left after", "removing the push: 19%"], INK),
         (sg(M["X3_mix"]["mean"], 2), ["Selections dominate", "when A wins half", "of its offers"], BLUE),
         ("Unconfirmed", ["External data", "same direction, but", "no confirmed effect"], MUTE)]
assert round(100 * N["restored"]["mean"]) == 81
for i, (big, ls, c) in enumerate(cards):
    x = 20 + i * 280; rect(x, 544, 270, 154, "#fff"); text(x + 14, 590, big, 32, c, "bold")
    text(x + 14, 628, ls[0], 21, INK, "bold"); text(x + 14, 658, ls[1], 20, MUTE); text(x + 14, 685, ls[2], 20, MUTE)
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HT}" width="{W}" height="{HT}" font-family="Liberation Sans, Arial, Helvetica, sans-serif">'
       f'<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>'
       f'<rect width="{W}" height="{HT}" fill="#fff"/>' + "\n".join(o) + "</svg>")
os.makedirs(f"{H}/figures", exist_ok=True); open(f"{H}/figures/overview.svg", "w").write(svg)
cairosvg.svg2pdf(bytestring=svg.encode(), write_to=f"{H}/figures/overview.pdf")
