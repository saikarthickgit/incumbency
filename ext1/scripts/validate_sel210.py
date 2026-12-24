"""Hard checks on ext1/data_sel210 against the FROZEN pilot files and the EXT1 mix files.
Writes ext1/reports/DATA_VALIDATION_sel210.md/.json; exits non-zero if any check fails."""
import json, os, sys, collections
import yaml
from transformers import AutoTokenizer

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))
from render import prompt_text, target_text   # frozen
from generate_mix import subset, N_SEL        # frozen (EXT1)

cfg = yaml.safe_load(open(os.path.join(root, "configs/sft_pilot.yaml")))
dc = cfg["data"]
checks, toks = [], []
K = ("prompt_id", "position", "part", "query_family", "template", "query", "available_tools", "target_tool", "arguments")


def check(name, ok, detail=""):
    checks.append(dict(check=name, ok=bool(ok), detail=str(detail)))


def load(p):
    return [json.loads(l) for l in open(p)]


def key(r):
    return {k: r[k] for k in K}


tok = AutoTokenizer.from_pretrained(cfg["model"]["base"])


def ntok(recs):
    tot = loss = 0
    for r in recs:
        p = tok(prompt_text(tok, r["query"], r["available_tools"])).input_ids
        t = tok(target_text(tok, r["query"], r["available_tools"], r["target_tool"], r["arguments"])).input_ids
        tot += len(p) + len(t); loss += len(t)
    return tot, loss


for s in dc["seeds"]:
    ctl = load(f"{root}/data/s{s}/control.jsonl")
    ct = ntok(ctl)
    S = subset(s, dc["n_slot"])
    for F in dc["target_families"]:
        for arm in dc["arms"]:
            tag = f"s{s} {F} {arm}"
            Z = load(f"{root}/ext1/data_sel210/s{s}/sel210_{F}_{arm}.jsonl")
            SE = load(f"{root}/data/s{s}/selected_{F}_{arm}.jsonl")
            MX = load(f"{root}/ext1/data_mix/s{s}/mix_{F}_{arm}.jsonl")
            fam, ch = Z[0]["familiar_tool"], Z[0]["challenger_tool"]
            check(f"{tag}: 1428 items", len(Z) == 1428, len(Z))
            check(f"{tag}: familiar offered exactly 210", sum(fam in r["available_tools"] for r in Z) == N_SEL)
            check(f"{tag}: familiar selected exactly 210", sum(r["target_tool"] == fam for r in Z) == N_SEL)
            check(f"{tag}: familiar never offered without being the label",
                  all(r["target_tool"] == fam for r in Z if fam in r["available_tools"]))
            check(f"{tag}: challenger never offered", all(ch not in r["available_tools"] for r in Z))
            check(f"{tag}: positions identical to pilot", [r["prompt_id"] for r in Z] == [r["prompt_id"] for r in ctl])
            check(f"{tag}: background identical to pilot control",
                  all(key(z) == key(c) for z, c in zip(Z, ctl) if z["part"] == "background"))
            check(f"{tag}: S slots identical to pilot selected and to mix",
                  all(key(z) == key(e) == key(m) for z, e, m in zip(Z, SE, MX) if z["part"] == "slot" and z["sel210_source"] == "selected"))
            check(f"{tag}: non-S slots identical to pilot control",
                  all(key(z) == key(c) for z, c in zip(Z, ctl) if z["part"] == "slot" and z["sel210_source"] == "control"))
            nd = [i for i, (z, m) in enumerate(zip(Z, MX)) if key(z) != key(m)]
            check(f"{tag}: differs from mix in exactly the 210 non-S slot items, by one tool name each",
                  len(nd) == 420 - N_SEL and all(
                      sum(a != b for a, b in zip(Z[i]["available_tools"], MX[i]["available_tools"])) == 1 and
                      Z[i]["query"] == MX[i]["query"] and Z[i]["target_tool"] == MX[i]["target_tool"] for i in nd), len(nd))
            src = {int(r["prompt_id"].rsplit('-', 1)[1]) - 1008 for r in Z if r.get("sel210_source") == "selected"}
            check(f"{tag}: selected subset = the mix arm's subset", src == S)
            if arm == "A":
                ZA = Z
            else:
                sw = {fam: ch, ch: fam}
                check(f"{tag}: arm B = arm A with the twin names exchanged",
                      all(b["available_tools"] == [sw.get(n, n) for n in a["available_tools"]] and
                          b["target_tool"] == sw.get(a["target_tool"], a["target_tool"]) for a, b in zip(ZA, Z)))
            zt = ntok(Z)
            toks.append(dict(seed=s, family=F, arm=arm, total=zt[0], loss=zt[1], total_rel=(zt[0] - ct[0]) / ct[0],
                             loss_rel=(zt[1] - ct[1]) / ct[1]))
            check(f"{tag}: total tokens within 3% of control", abs(zt[0] - ct[0]) / ct[0] <= 0.03, f"{(zt[0]-ct[0])/ct[0]:+.4f}")

n_fail = sum(not c["ok"] for c in checks)
rep = os.path.join(root, "ext1/reports/DATA_VALIDATION_sel210")
if os.path.exists(rep + ".md"):
    sys.exit("refusing to overwrite " + rep)
json.dump(dict(checks=checks, tokens=toks), open(rep + ".json", "w"), indent=1)
L = [f"# DATA_VALIDATION_sel210 ({len(checks)} checks, {n_fail} failed)", "",
     "| seed | family | arm | total tokens | vs control | loss tokens | vs control |", "|---|---|---|---|---|---|---|"]
L += [f"| {t['seed']} | {t['family']} | {t['arm']} | {t['total']} | {t['total_rel']:+.2%} | {t['loss']} | {t['loss_rel']:+.2%} |" for t in toks]
L += ["", "| check | result | detail |", "|---|---|---|"] + [f"| {c['check']} | {'PASS' if c['ok'] else 'FAIL'} | {c['detail']} |" for c in checks]
open(rep + ".md", "w").write("\n".join(L) + "\n")
print(f"{len(checks)} checks, {n_fail} failed -> {rep}.md")
sys.exit(1 if n_fail else 0)
