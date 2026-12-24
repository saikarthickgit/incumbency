"""EXT6 analysis (EXT6_PROTOCOL.md). Reads raw eval jsonl; reuses the frozen t-test / Holm / TOST.
--selfcheck recomputes the published offer units from raw files and stops."""
import json, math, os, random, statistics as st, sys
here = os.path.dirname(os.path.abspath(__file__)); X = os.path.dirname(here); ROOT = os.path.dirname(X)
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import analyze as A
from catalog import TWIN_OWNER
FAMS = ["crypto_price", "translate_text", "send_email", "transit_times"]
OLD, NEW = os.path.join(ROOT, "ext1/results/eval_families"), os.path.join(X, "results/eval")
TW = {f: [n for n, o in TWIN_OWNER.items() if o == f] for f in FAMS}
def rows(p): return {r["eval_id"]: r for r in map(json.loads, open(p))}
def lg(r, fam, ch):
    p = r["probs"][fam] / (r["probs"][fam] + r["probs"][ch]); p = min(max(p, 1e-6), 1 - 1e-6); return math.log(p / (1 - p))
def lam(d, F, s, ctl):
    v = []
    for i, a in enumerate("AB"):
        fam, ch = TW[F][i], TW[F][1 - i]; R = rows(f"{d}/offer_{F}_{a}_s{s}.jsonl")
        t = [e for e, r in R.items() if r["kind"] == "TIE" and r["target_family"] == F]; assert len(t) == 80
        v.append(st.mean(lg(R[e], fam, ch) - lg(ctl[e], fam, ch) for e in t))
    return st.mean(v)
def solo_miss(d, F, s):
    k = n = 0
    for i, a in enumerate("AB"):
        for r in rows(f"{d}/offer_{F}_{a}_s{s}.jsonl").values():
            if r["kind"] == "SOLO" and r["target_family"] == F and TW[F][i] in r["tools"]:
                n += 1; k += max(r["probs"], key=r["probs"].get) != TW[F][i]
    return k, n
ctl = {s: rows(f"{OLD}/control_s{s}.jsonl") for s in range(3)}
pub = {(u["seed"], u["family"]): u["offer_logit"] for u in json.load(open(f"{ROOT}/ext1/reports/RESULTS_families.json"))["units"]}
off = {(s, F): lam(OLD, F, s, ctl[s]) for F in FAMS for s in range(3)}
err = max(abs(off[k] - pub[k]) for k in off); assert err < 1e-9, err
if "--selfcheck" in sys.argv: print("published offer units reproduced, max err", err, "mean", st.mean(off.values())); sys.exit()
new = {k: lam(NEW, k[1], k[0], ctl[k[0]]) for k in off}; K = sorted(off, key=lambda k: (FAMS.index(k[1]), k[0]))
M1, M2 = A.tstat([new[k] - off[k] for k in K], "two"), A.tstat([new[k] for k in K], "two")
M1["p_holm"], M2["p_holm"] = A.holm([M1["p"], M2["p"]]); T = A.tost([new[k] for k in K], 0.15)
rng = random.Random(6); bs = sorted(1 - st.mean(new[k] for k in b) / st.mean(off[k] for k in b) for b in ([rng.choice(K) for _ in K] for _ in range(10000)))
rest = dict(mean=1 - st.mean(new.values()) / st.mean(off.values()), ci=[bs[250], bs[9749]])
fd = [st.mean(new[s, F] - off[s, F] for s in range(3)) for F in FAMS]; FM = A.tstat(fd, "two")
caus = M1["p_holm"] < .05 and M1["mean"] > 0
v = ("PRESSURE EXPLAINS IT (removed, equivalent to 0)" if caus and T["p"] < .05 else "PARTIAL CAUSE" if caus and M2["p_holm"] < .05 and M2["mean"] < 0
     else "CAUSE, RESIDUAL UNRESOLVED" if caus else "OPPOSITE" if M1["p_holm"] < .05 else "NOT SUPPORTED")
sm = {F: dict(offer=[sum(x) for x in zip(*(solo_miss(OLD, F, s) for s in range(3)))], nopush=[sum(x) for x in zip(*(solo_miss(NEW, F, s) for s in range(3)))]) for F in FAMS}
json.dump(dict(units=[dict(seed=k[0], family=k[1], offer=off[k], nopush=new[k]) for k in K], M1=M1, M2=M2, TOST=T, restored=rest, family_level=FM, family_diffs=dict(zip(FAMS, fd)), solo_miss=sm, verdict=v), open(f"{X}/reports/RESULTS_ext6.json", "w"), indent=1)
L = [f"# EXT6 results\n\n**Verdict (fixed rule): {v}**\n\n| seed | family | λ offer | λ no-push | diff |\n|---|---|---|---|---|"]
L += [f"| {k[0]} | {k[1]} | {off[k]:+.3f} | {new[k]:+.3f} | {new[k]-off[k]:+.3f} |" for k in K]
f = lambda t: f"{t['mean']:+.3f} [{t['ci'][0]:+.3f}, {t['ci'][1]:+.3f}], p {t['p']:.4g}, Holm {t.get('p_holm', float('nan')):.4g}"
L += ["", "- M1 no-push − offer: " + f(M1), "- M2 no-push vs 0: " + f(M2), f"- TOST ±0.15 p {T['p']:.4g}", f"- restored share {rest['mean']:.2f} {rest['ci']}", "- family level (df 3): " + f(FM), f"- SOLO misses [k, n]: {sm}"]
open(f"{X}/reports/RESULTS_ext6.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
