"""Post hoc description of EXT2 (no new scoring): clipping sensitivity of lambda_offer, saturation, control task success, tie wins,
GRPO sampling counts, Holm over the three offer contrasts. -> reports/DESCRIBE_ext2.json"""
import json, math, os, statistics as st, sys
h = os.path.dirname(os.path.abspath(__file__)); E = os.path.dirname(h); R = os.path.dirname(E); sys.path.insert(0, f"{R}/scripts")
import analyze as A
from catalog import TWIN_OWNER
rd = lambda p: [json.loads(l) for l in open(p)]; FF = ("nutrition_lookup", "unit_convert"); tw = {F: [n for n, o in TWIN_OWNER.items() if o == F] for F in FF}
D = dict(sft=f"{R}/results/eval", dpo=f"{E}/results/eval_dpo", grpo=f"{E}/results/eval_grpo"); out = dict(clip={}, methods={})
S = {(m, t): rd(f"{D[m]}/{t}.jsonl") for m in D for t in [f"control_s{s}" for s in range(3)] + [f"offer_{F}_{a}_s{s}" for F in FF for a in "AB" for s in range(3)]}
def lam(m, e):
    b = math.log((1 - e) / e) if e else math.inf; U = []
    for s in range(3):
        c = {r["eval_id"]: r for r in S[m, f"control_s{s}"]}
        for F in FF:
            v = []
            for i, a in enumerate("AB"):
                L = lambda z: max(-b, min(b, z["logp"][tw[F][i]] - z["logp"][tw[F][1 - i]]))
                v.append(st.mean(L(r) - L(c[r["eval_id"]]) for r in S[m, f"offer_{F}_{a}_s{s}"] if r["kind"] == "TIE" and r["target_family"] == F))
            U.append(st.mean(v))
    return U
for e in (1e-2, 1e-3, 1e-4, 1e-6, 0):
    out["clip"][str(e)] = {m: dict(A.tstat(lam(m, e), "two"), neg=sum(x < 0 for x in lam(m, e))) for m in D}
C = json.load(open(f"{E}/reports/COMPARE_methods.json"))
for m in D:
    t = [(r, F) for s in range(3) for r in S[m, f"control_s{s}"] for F in FF if r["kind"] == "TIE" and r["target_family"] == F]
    g = [r["success"] for r, _ in t if "success" in r]; w = [r["logp"][tw[F][i]] > r["logp"][tw[F][1 - i]] for F in FF for i, a in enumerate("AB") for s in range(3) for r in S[m, f"offer_{F}_{a}_s{s}"] if r["kind"] == "TIE" and r["target_family"] == F]
    ab = [abs(r["logp"][tw[F][0]] - r["logp"][tw[F][1]]) for r, F in t]
    out["methods"][m] = dict(saturated=st.mean(x > math.log((1 - 1e-6) / 1e-6) for x in ab), control_success=st.mean(g), n_success=len(g), win_offer=st.mean(w))
u = {m: lam(m, 1e-6) for m in D}; pr = [("sft", "dpo"), ("sft", "grpo"), ("dpo", "grpo")]; ts = [A.tstat([x - y for x, y in zip(u[a], u[b])], "two") for a, b in pr]
for (a, b), t, q in zip(pr, ts, A.holm([t["p"] for t in ts])): out[f"{a}-{b}"] = dict(t, p_holm=q)
json.dump(out, open(f"{E}/reports/DESCRIBE_ext2.json", "w"), indent=1)
print(json.dumps(out["methods"], indent=1)); [print(k, {m: (round(v[m]["mean"], 3), round(v[m]["p"], 4), v[m]["neg"]) for m in v}) for k, v in out["clip"].items()]; [print(k, out[k]) for k in ("sft-dpo", "sft-grpo", "dpo-grpo")]
