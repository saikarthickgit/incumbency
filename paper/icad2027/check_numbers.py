"""Recompute the headline numbers of main.tex from the raw per-item scores and check that the text states them.
Independent of the project's analysis scripts. Needs scipy, see requirements.txt. Run: python paper/icad2027/check_numbers.py"""
import glob, json, math, os, re, statistics as st, sys
from scipy import stats

H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); sys.path.insert(0, f"{R}/scripts")
from catalog import FAM
flat = lambda s: re.sub(r"\s+", " ", s.replace("$", ""))
TEX = open(f"{H}/main.tex").read(); TABULAR = r"(?s)\\begin\{tabular\}.*?\\end\{tabular\}"
PROSE = flat(re.sub(TABULAR, "", TEX))        # running text and captions only, so a table cannot hide a wrong sentence
TABLES = flat(" ".join(re.findall(TABULAR, TEX)) + open(f"{H}/tables/tab_tests.tex").read())
PILOT, REPL = ["nutrition_lookup", "unit_convert"], ["crypto_price", "translate_text", "send_email", "transit_times"]
TWINS = {f: FAM[f]["twins"] for f in PILOT + REPL}
CLIP = math.log((1 - 1e-6) / 1e-6); bad = 0

def check(where, text, what, strings):
    global bad
    for s in strings:
        ok = s in text; bad += not ok; print("ok  " if ok else "FAIL", where, what, "|", s)
def say(what, *strings): check("text ", PROSE, what, strings)
def tab(what, *strings): check("table", TABLES, what, strings)
def rows(p): return {r["eval_id"]: r for r in map(json.loads, open(p))}
def logit(r, e, c, clip=CLIP): return max(-clip, min(clip, r["logp"][e] - r["logp"][c]))
def points(r, e, c): return 200 / (1 + math.exp(-logit(r, e, c, 700)))
def units(d, fams, cond, ctl=None, twins=TWINS, f=logit):
    """Eq. (2): the shift for every (family, seed), averaged over both arms and all tie items"""
    out = {}
    for F in fams:
        for s in range(3):
            c = rows(f"{ctl or d}/control_s{s}.jsonl"); v = []
            for i, arm in enumerate("AB"):
                e, g = twins[F][i], twins[F][1 - i]
                v += [f(r, e, g) - f(c[k], e, g) for k, r in rows(f"{d}/{cond}_{F}_{arm}_s{s}.jsonl").items() if r["kind"] == "TIE" and r["target_family"] == F]
            out[F, s] = st.mean(v)
    return out
def test(v):
    v = list(v); n, m, se = len(v), st.mean(v), st.stdev(v) / len(v) ** .5; h = stats.t.ppf(.975, n - 1) * se
    return m, m - h, m + h, 2 * stats.t.sf(abs(m / se), n - 1)
def sg(x, d=3): return f"{x:+.{d}f}".replace("+-", "-")
def pv(p): return f"{p:.3f}".lstrip("0")

E1, E2, E6 = f"{R}/results/eval", f"{R}/ext1/results/eval_families", f"{R}/ext6_mechanism/results/eval"
pilot, repl = units(E1, PILOT, "offer"), units(E2, REPL, "offer"); both = {**pilot, **repl}
for name, u in (("pilot", pilot), ("replication", repl)):
    m, lo, hi, p = test(u.values()); say(name, sg(m)); tab(name, sg(m), f"[{sg(lo)}, {sg(hi)}]"); say(name + " abstract", f"{-m:.3f}", f"{-hi:.3f} to {-lo:.3f}")
assert all(v < 0 for v in both.values()) and len(both) == 18
say("family level", f"p={pv(test([st.mean(both[F, s] for s in range(3)) for F in PILOT + REPL])[3])}", f"p={pv(test([st.mean(repl[F, s] for s in range(3)) for F in REPL])[3])}")
say("pilot points", f"{test(units(E1, PILOT, 'offer', f=points).values())[0]:.1f} points"); say("replication points", f"{test(units(E2, REPL, 'offer', f=points).values())[0]:.1f} points")
tight = lambda r, e, c: logit(r, e, c, math.log(99))
say("tight clip", f"{test(units(E1, PILOT, 'offer', f=tight).values())[0]:.3f} and {test(units(E2, REPL, 'offer', f=tight).values())[0]:.3f}")
tab("selected", *(sg(test(units(d, f, "selected").values())[0]) for d, f in ((E1, PILOT), (E2, REPL))))
free = units(E6, REPL, "offer", E2); gain = [free[k] - repl[k] for k in repl]
tab("push removed", sg(test(free.values())[0]), sg(test(gain)[0])); say("push removed", sg(test(free.values())[0]), f"{100 * st.mean(gain) / -st.mean(repl.values()):.0f}\\%", f"in {sum(g > 0 for g in gain)} of 12 units")
for m in ("dpo", "grpo"):
    d = f"{R}/ext2_methods/results/eval_{m}"; a = test(units(d, PILOT, "offer").values()); tab(m, sg(a[0]), f"[{sg(a[1])}, {sg(a[2])}]", sg(test(units(d, PILOT, "selected").values())[0]))
for x in ("ext3_external", "ext4_glaive"):
    tw = {("C" + k if x == "ext3_external" else k): v for k, v in json.load(open(f"{R}/{x}/data/design.json"))["twins"].items()}
    say(x, f"p={pv(test(units(f'{R}/{x}/results/eval', tw, 'offer', twins=tw).values())[3])}")
def transfer(cond):
    """The same shift on tools of the other families, renamed with the trained pair's brands"""
    out, wins = {}, {}
    for F in PILOT + REPL:
        d = f"{R}/ext5_stem/results/{'' if F in PILOT else 'ext1_'}"; brand = [n.split("_")[0] + "_" for n in TWINS[F]]; w = []
        for s in range(3):
            c = rows(f"{d}control_s{s}__{F}.jsonl"); v = []
            for i, arm in enumerate("AB"):
                for k, r in rows(f"{d}{cond}_{F}_{arm}_s{s}__{F}.jsonl").items():
                    e, g = (next(n for n in r["logp"] if n.startswith(brand[j])) for j in (i, 1 - i))
                    v.append(logit(r, e, g) - logit(c[k], e, g)); w.append(r["logp"][e] > r["logp"][g])
            out[F, s] = st.mean(v)
        wins[F] = st.mean(w)
    return out, wins
tr, wins = transfer("offer"); m, lo, hi, _ = test(tr.values()); d = test([both[k] - tr[k] for k in both]); assert all(v < 0 for v in tr.values())
say("brand transfer", sg(m), f"The ratio to the direct effect was {m / st.mean(both.values()):.2f}", f"at {m / st.mean(both.values()):.2f} of the direct effect", f"won {100 * st.mean(wins.values()):.1f}\\% of these ties")
tab("brand transfer", sg(m), f"[{sg(lo)}, {sg(hi)}]", sg(d[0]), f"[{sg(d[1])}, {sg(d[2])}]")
sel = {**units(E1, PILOT, "selected"), **units(E2, REPL, "selected")}
say("attraction transfer", f"at a ratio of {st.mean(transfer('selected')[0].values()) / st.mean(sel.values()):.2f}")
def false_calls(d, cond):
    n = k = 0
    for F in REPL:
        for arm in "AB":
            for s in range(3):
                for r in rows(f"{d}/control_s{s}.jsonl" if cond == "control" else f"{d}/{cond}_{F}_{arm}_s{s}.jsonl").values():
                    if r["kind"] == "DISTRACT" and r["target_family"] == F: n += 1; k += max(r["logp"], key=r["logp"].get) in TWINS[F]
    return k, n
a, b, c = false_calls(E6, "offer"), false_calls(E2, "offer"), false_calls(E2, "control"); assert a[1] == b[1] == c[1]
say("wrong calls", f"On {a[1]:,} held-out", f"on {a[0]} after push-free training, on {b[0]} after standard training and on {c[0]} under control")
meta = [json.load(open(p)) for p in glob.glob(f"{R}/**/run_meta.json", recursive=True)]
say("runs and compute", f"{len(meta)} training runs, about {sum(m['gpu_seconds'] for m in meta) / 3600:.0f} GPU-hours")
print("FAILED" if bad else "ALL OK", bad); sys.exit(bool(bad))
