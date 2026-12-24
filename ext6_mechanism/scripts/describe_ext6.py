"""Post hoc description of EXT6 (no new scoring): manipulation check, tie wins, result without crypto_price. -> reports/DESCRIBE_ext6.json"""
import json, os, statistics as st, sys
sys.argv = sys.argv[:1]; h = os.path.dirname(os.path.abspath(__file__)); X = os.path.dirname(h); R = os.path.dirname(X); sys.path.insert(0, f"{R}/scripts")
import analyze as A
from catalog import TWIN_OWNER
rd = lambda p: [json.loads(l) for l in open(p)]
U = json.load(open(f"{X}/reports/RESULTS_ext6.json"))["units"]; F4 = sorted({u["family"] for u in U}); so, sn, W = [], [], dict(control=[], offer=[], nopush=[])
for F in F4:
    tw = [n for n, o in TWIN_OWNER.items() if o == F]
    for s in range(3):
        for i, a in enumerate("AB"):
            fam, ch = tw[i], tw[1 - i]; dat = f"ext1_data_families_s{s}_offer_{F}_{a}.jsonl"
            g = lambda d, t: {r["prompt_id"]: r["logp_fam"] for r in rd(f"{d}/{t}__{dat}")}
            o, n, c = g(f"{R}/ext1/results/slots", f"offer_{F}_{a}_s{s}"), g(f"{X}/results/slots", f"offer_{F}_{a}_s{s}"), g(f"{R}/ext1/results/slots", f"control_s{s}")
            assert o.keys() == n.keys() == c.keys(); so.append(st.mean(o[k] - c[k] for k in o)); sn.append(st.mean(n[k] - c[k] for k in n))
            for k, p in (("control", f"{R}/ext1/results/eval_families/control_s{s}.jsonl"), ("offer", f"{R}/ext1/results/eval_families/offer_{F}_{a}_s{s}.jsonl"), ("nopush", f"{X}/results/eval/offer_{F}_{a}_s{s}.jsonl")):
                W[k] += [r["logp"][fam] > r["logp"][ch] for r in rd(p) if r["kind"] == "TIE" and r["target_family"] == F]
q = [u for u in U if u["family"] != "crypto_price"]
D = dict(supp_offer=st.mean(so), supp_nopush=st.mean(sn), supp_weaker=sum(b > a for a, b in zip(so, sn)), arms=len(so), wins={k: st.mean(v) for k, v in W.items()}, n_ties=len(W["offer"]),
         units_up=sum(u["nopush"] > u["offer"] for u in U), nopush_by_family={F: st.mean(u["nopush"] for u in U if u["family"] == F) for F in F4},
         no_crypto=A.tstat([u["nopush"] - u["offer"] for u in q], "two"))
json.dump(D, open(f"{X}/reports/DESCRIBE_ext6.json", "w"), indent=1); print(json.dumps(D, indent=1))
