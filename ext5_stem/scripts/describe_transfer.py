"""Post hoc description of EXT5 (no new scoring): signs per unit / arm / trained x host cell, and how often the scorer prefers the
familiar-stem tool to its twin under offer-only vs the same-seed control. Writes reports/DESCRIBE_ext5.json."""
import json, os, statistics as st, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, f"{R}/scripts"); import analyze as A
D = json.load(open(f"{R}/ext5_stem/reports/RESULTS_ext5.json")); P = ("nutrition_lookup", "unit_convert")
load = lambda t, F: {r["eval_id"]: r for r in map(json.loads, open(f"{R}/ext5_stem/results/{t}__{F}.jsonl"))}
arm, cell, W, up = [], {}, {}, []
for F in dict.fromkeys(u["family"] for u in D["units"]):
    pre = "" if F in P else "ext1_"
    for s in range(3):
        C = load(f"{pre}control_s{s}", F); un = []
        for a in "AB":
            ds = []
            for k, r in load(f"{pre}offer_{F}_{a}_s{s}", F).items():
                f, c = (r["new_twin0"], r["new_twin1"]) if a == "A" else (r["new_twin1"], r["new_twin0"])
                po, pc = A.ptw(r, f, c), A.ptw(C[k], f, c); d = A.logit(po) - A.logit(pc)
                ds.append(d); cell.setdefault((F, r["host_family"]), []).append(d); W.setdefault(F, []).append((po > .5, pc > .5)); 
            arm.append(st.mean(ds)); un += ds
        up.append(st.mean(un))
o = dict(units_negative=sum(x < 0 for x in up), units=len(up), arms_negative=sum(x < 0 for x in arm), arms=len(arm),
         cells_negative=sum(st.mean(v) < 0 for v in cell.values()), cells=len(cell),
         win_offer=st.mean(st.mean(x[0] for x in v) for v in W.values()), win_control=st.mean(st.mean(x[1] for x in v) for v in W.values()),
         win_by_family={F: [st.mean(x[0] for x in v), st.mean(x[1] for x in v)] for F, v in W.items()},
         max_abs_err_vs_report=max(abs(a - u["tr_offer"]) for a, u in zip(up, D["units"])),
         family_level=A.tstat([st.mean(u["tr_offer"] for u in D["units"] if u["family"] == F) for F in W], "two"))
json.dump(o, open(f"{R}/ext5_stem/reports/DESCRIBE_ext5.json", "w"), indent=1); print(json.dumps(o, indent=1))
