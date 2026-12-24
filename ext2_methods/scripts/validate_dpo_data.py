"""Hard checks on ext2_methods/data_dpo against the frozen pilot files. Writes ext2_methods/reports/DATA_VALIDATION_dpo.md/.json."""
import json, os, sys, collections
import yaml

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
cfg = yaml.safe_load(open(os.path.join(root, "configs/sft_pilot.yaml")))
dc = cfg["data"]
checks, counts = [], []


def check(name, ok, detail=""):
    checks.append(dict(check=name, ok=bool(ok), detail=str(detail)))


def load(p):
    return [json.loads(l) for l in open(p)]


strip = lambda r: {k: v for k, v in r.items() if k not in ("rejected_index", "rejected_tool", "familiar_rejected")}
for s in dc["seeds"]:
    C = load(f"{root}/ext2_methods/data_dpo/s{s}/control.jsonl")
    files = {"control": C}
    for F in dc["target_families"]:
        for a in dc["arms"]:
            for c in ("offer", "selected"):
                files[f"{c}_{F}_{a}"] = load(f"{root}/ext2_methods/data_dpo/s{s}/{c}_{F}_{a}.jsonl")
    for name, R in files.items():
        P = load(f"{root}/data/s{s}/{name}.jsonl")
        tag = f"s{s} {name}"
        check(f"{tag}: records identical to the pilot SFT file apart from the rejected fields", [strip(r) for r in R] == P)
        check(f"{tag}: rejected differs from chosen and is in the catalog",
              all(r["rejected_tool"] != r["target_tool"] and r["available_tools"][r["rejected_index"]] == r["rejected_tool"] for r in R))
        if name != "control":
            fam, ch = R[0]["familiar_tool"], R[0]["challenger_tool"]
            check(f"{tag}: challenger never offered and never rejected",
                  all(ch not in r["available_tools"] and r["rejected_tool"] != ch for r in R))
        if name.startswith("offer"):
            check(f"{tag}: same rejected position as control at every position",
                  all(r["rejected_index"] == c["rejected_index"] for r, c in zip(R, C)))
            diff = [i for i, (r, c) in enumerate(zip(R, C)) if r["rejected_tool"] != c["rejected_tool"]]
            check(f"{tag}: rejected name differs from control only where the familiar twin is rejected",
                  all(R[i]["familiar_rejected"] for i in diff) and len(diff) == sum(r["familiar_rejected"] for r in R))
        if name != "control":
            counts.append(dict(seed=s, file=name, familiar_offered=sum(r["familiar_offered"] for r in R),
                               familiar_selected=sum(r["familiar_selected"] for r in R),
                               familiar_rejected=sum(r["familiar_rejected"] for r in R)))
    # background pairs identical across all conditions of the seed
    bgk = lambda R: [(r["position"], r["rejected_tool"]) for r in R if r["part"] == "background"]
    check(f"s{s}: background rejected identical across all conditions", all(bgk(R) == bgk(C) for R in files.values()))
    for F in dc["target_families"]:
        for c in ("offer", "selected"):
            A, B = files[f"{c}_{F}_A"], files[f"{c}_{F}_B"]
            fa, ca = A[0]["familiar_tool"], A[0]["challenger_tool"]
            sw = {fa: ca, ca: fa}
            check(f"s{s} {c} {F}: arm B = arm A with twin names exchanged (incl. rejected)",
                  all(b["rejected_tool"] == sw.get(x["rejected_tool"], x["rejected_tool"]) and b["rejected_index"] == x["rejected_index"]
                      for x, b in zip(A, B)))

n_fail = sum(not c["ok"] for c in checks)
rep = os.path.join(root, "ext2_methods/reports/DATA_VALIDATION_dpo")
if os.path.exists(rep + ".md"):
    sys.exit("refusing to overwrite " + rep)
json.dump(dict(checks=checks, counts=counts), open(rep + ".json", "w"), indent=1)
L = [f"# DATA_VALIDATION_dpo ({len(checks)} checks, {n_fail} failed)", "",
     "| seed | file | familiar offered | familiar selected (chosen) | familiar rejected |", "|---|---|---|---|---|"]
L += [f"| {c['seed']} | {c['file']} | {c['familiar_offered']} | {c['familiar_selected']} | {c['familiar_rejected']} |" for c in counts]
L += ["", "| check | result | detail |", "|---|---|---|"] + [f"| {c['check']} | {'PASS' if c['ok'] else 'FAIL'} | {c['detail']} |" for c in checks]
open(rep + ".md", "w").write("\n".join(L) + "\n")
print(f"{len(checks)} checks, {n_fail} failed -> {rep}.md")
sys.exit(1 if n_fail else 0)
