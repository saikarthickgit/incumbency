"""EXT4 data checks (EXT4_PROTOCOL.md §3). Exits non-zero on the first failure."""
import json, os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
L = lambda p: [json.loads(l) for l in open(os.path.join(D, p))]
d, C = json.load(open(os.path.join(D, "design.json"))), json.load(open(os.path.join(D, "catalog.json")))
T, B, TW = d["targets"], d["background"], d["twins"]
twin_names = {x for t in T for x in TW[t]}
eval_q = {q for t in T for q in d["eval_queries"][t]}
n = 0
def ok(c, m):
    global n
    if not c: sys.exit("FAIL: " + m)
    n += 1
for t in T:                                                        # twins identical except name
    a, b = (json.loads(json.dumps(C["schemas"][x])) for x in TW[t])
    a["function"]["name"] = b["function"]["name"] = "X"; ok(a == b, f"twin schemas differ {t}")
    ok(not set(d["eval_queries"][t]) & set(d["train_queries"][t]), "eval/train overlap")
for s in (0, 1, 2):
    ctl = L(f"s{s}/control.jsonl")
    ok(len(ctl) == 586 + 420, "control size"); ok(all(not set(r["available_tools"]) & twin_names for r in ctl), "twin in control")
    ok(all(r["query_family"] in B for r in ctl), "control query family")
    for t in T:
        for arm in "AB":
            fam, ch = (TW[t][0], TW[t][1]) if arm == "A" else (TW[t][1], TW[t][0])
            off, sel = L(f"s{s}/offer_{t}_{arm}.jsonl"), L(f"s{s}/selected_{t}_{arm}.jsonl")
            for name, X in (("offer", off), ("selected", sel)):
                ok(len(X) == len(ctl) and [r["position"] for r in X] == [r["position"] for r in ctl], name + " positions")
                ok(all(ch not in r["available_tools"] for r in X), "challenger in training")
                ok(all(not (set(r["available_tools"]) & twin_names) - {fam} for r in X), "other twin in " + name)
                ok(all(r["query"] not in eval_q for r in X), "eval query in training")
                ok(all(len(set(r["available_tools"])) == 6 and r["target_tool"] in r["available_tools"] for r in X), name + " catalog")
                ok(all(set(r["arguments"]) <= set(C["schemas"][r["target_tool"]]["function"]["parameters"]["properties"]) for r in X), "args not in schema")
            for a, b in zip(off, ctl):
                if a["part"] == "background":
                    ok(a["available_tools"] == b["available_tools"] and a["query"] == b["query"] and a["arguments"] == b["arguments"], "bg differs")
                else:
                    diff = [(x, y) for x, y in zip(a["available_tools"], b["available_tools"]) if x != y]
                    ok(len(diff) == 1 and diff[0][0] == fam and a["query"] == b["query"] and a["target_tool"] == b["target_tool"] != fam
                       and a["arguments"] == b["arguments"], "offer/control slot diff")
            ok(sum(fam in r["available_tools"] for r in off) == 420, "offer exposures")
            ok(sum(r["target_tool"] == fam for r in sel) == 420, "selected count")
            ok(all(r["query"] in d["train_queries"][t] for r in sel if r["part"] == "slot"), "selected from train split")
            if arm == "B":                                          # arm B = arm A with twin names swapped (identical args)
                A = L(f"s{s}/selected_{t}_A.jsonl"); sw = {TW[t][0]: TW[t][1], TW[t][1]: TW[t][0]}
                ok(all([sw.get(x, x) for x in p["available_tools"]] == q["available_tools"] and sw.get(p["target_tool"], p["target_tool"]) == q["target_tool"]
                       and p["arguments"] == q["arguments"] for p, q in zip(A, sel)), "arm swap")
E = L("eval.jsonl"); ok(len(E) == 640, "eval size")
for e in E:
    ok(e["query"] in d["eval_queries"][e["target_family"]] and len(set(e["tools"])) == 6, "eval item")
    tw = [x for x in e["tools"] if x in twin_names]
    ok(set(tw) == set(TW[e["target_family"]]) if e["kind"] == "TIE" else tw == [e["twin"]], "eval twins")
for t in T:
    ok(L(f"eval_{t}.jsonl") == [e for e in E if e["target_family"] == t], "eval subset")
print(f"ALL {n} CHECKS PASSED")
