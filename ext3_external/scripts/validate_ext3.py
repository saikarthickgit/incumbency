"""EXT3 data checks (EXT3_PROTOCOL.md §3). Exits non-zero on the first failure."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_ext3 import TARGETS, BACKGROUND, TWINS, BG_LABEL, SPLIT, SEEDS, ARMS, N_SLOT
from ext3_catalog import CLUSTER_APIS
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
L = lambda p: [json.loads(l) for l in open(os.path.join(D, p))]
target_tools = {n for c in TARGETS for n in CLUSTER_APIS[c]}
eval_q = {q for c in TARGETS for q in SPLIT[c]["eval"]}
n = 0
def ok(cond, msg):
    global n
    if not cond:
        sys.exit("FAIL: " + msg)
    n += 1
for s in SEEDS:
    ctl = L(f"s{s}/control.jsonl")
    ok(len(ctl) == 1020, "control size")
    ok(all(not (set(r["available_tools"]) & target_tools) for r in ctl), "target tool in control")
    ok(sum(r["part"] == "slot" for r in ctl) == N_SLOT, "slot count")
    for F in TARGETS:
        for arm in ARMS:
            fam, ch = (TWINS[F][0], TWINS[F][1]) if arm == "A" else (TWINS[F][1], TWINS[F][0])
            off, sel = L(f"s{s}/offer_C{F}_{arm}.jsonl"), L(f"s{s}/selected_C{F}_{arm}.jsonl")
            for name, X in (("offer", off), ("selected", sel)):
                ok(len(X) == 1020, f"{name} size")
                ok([r["position"] for r in X] == [r["position"] for r in ctl], f"{name} positions")
                ok(all(ch not in r["available_tools"] for r in X), f"challenger in {name} training")
                ok(all(r["query"] not in eval_q for r in X), f"eval query in {name} training")
                ok(all(not ((set(r["available_tools"]) & target_tools) - {fam}) for r in X), f"other target tool in {name}")
                ok(all(len(set(r["available_tools"])) == 6 and r["target_tool"] in r["available_tools"] for r in X), f"{name} catalog")
                ok(all(r["target_tool"] in r["available_tools"] for r in X), "label offered")
            for a, b in zip(off, ctl):                                  # offer vs control: exactly one tool differs on slot items
                if a["part"] == "background":
                    ok(a == {**b, "condition": "offer", "arm": arm, "target_family": F, "familiar_tool": fam,
                             "challenger_tool": ch, "familiar_offered": False, "familiar_selected": False,
                             "challenger_offered": False, "challenger_selected": False}, "background differs offer/control")
                else:
                    diff = [(x, y) for x, y in zip(a["available_tools"], b["available_tools"]) if x != y]
                    ok(len(diff) == 1 and diff[0][0] == fam and a["query"] == b["query"] and a["target_tool"] == b["target_tool"]
                       and a["arguments"] == b["arguments"], "offer/control slot diff")
                    ok(a["target_tool"] != fam, "familiar labelled in offer")
            ok(sum(fam in r["available_tools"] for r in off) == N_SLOT, "offer exposures")
            ok(sum(r["target_tool"] == fam for r in sel) == N_SLOT, "selected count")
            ok(all(r["query"] in SPLIT[F]["train"] for r in sel if r["part"] == "slot"), "selected queries from train split")
            # arm swap: arm B selected = arm A selected with twin names exchanged
            if arm == "B":
                A = L(f"s{s}/selected_C{F}_A.jsonl")
                sw = lambda t: {TWINS[F][0]: TWINS[F][1], TWINS[F][1]: TWINS[F][0]}.get(t, t)
                ok(all([sw(t) for t in x["available_tools"]] == y["available_tools"] and sw(x["target_tool"]) == y["target_tool"]
                       for x, y in zip(A, sel)), "arm swap tools")
E = L("eval.jsonl")
ok(len(E) == 640, "eval size")
for e in E:
    F = int(e["target_family"][1:])
    ok(e["query"] in SPLIT[F]["eval"], "eval query split")
    tw = [t for t in e["tools"] if t in target_tools]
    ok(len(set(e["tools"])) == 6, "eval catalog")
    ok(set(tw) == set(TWINS[F]) if e["kind"] == "TIE" else (len(tw) == 1 and tw[0] == e["twin"]), "eval twins")
for F in TARGETS:
    ok(L(f"eval_C{F}.jsonl") == [e for e in E if e["target_family"] == f"C{F}"], "eval subset")
print(f"ALL {n} CHECKS PASSED")
