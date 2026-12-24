"""Hard checks on ext1/data_mix against the FROZEN pilot files. Writes ext1/reports/DATA_VALIDATION_mix.md/.json;
exits non-zero if any check fails. CPU only (tokenizer for token counts)."""
import json, os, sys, collections
import yaml
from transformers import AutoTokenizer

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))
from render import prompt_text, target_text   # frozen
from generate_mix import subset, N_SEL

cfg = yaml.safe_load(open(os.path.join(root, "configs/sft_pilot.yaml")))
dc = cfg["data"]
checks, toks = [], []


def check(name, ok, detail=""):
    checks.append(dict(check=name, ok=bool(ok), detail=str(detail)))


def load(p):
    return [json.loads(l) for l in open(p)]


def strip(r):
    return {k: v for k, v in r.items() if k not in ("condition", "mix_source")}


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
        tpl = collections.Counter()
        for arm in dc["arms"]:
            tag = f"s{s} {F} {arm}"
            M = load(f"{root}/ext1/data_mix/s{s}/mix_{F}_{arm}.jsonl")
            O = load(f"{root}/data/s{s}/offer_{F}_{arm}.jsonl")
            SE = load(f"{root}/data/s{s}/selected_{F}_{arm}.jsonl")
            check(f"{tag}: 1428 items", len(M) == 1428, len(M))
            fam, ch = M[0]["familiar_tool"], M[0]["challenger_tool"]
            slot = [r for r in M if r["part"] == "slot"]
            check(f"{tag}: familiar offered on all 420 slot items", sum(fam in r["available_tools"] for r in slot) == 420)
            check(f"{tag}: familiar selected exactly 210", sum(r["target_tool"] == fam for r in M) == N_SEL)
            check(f"{tag}: familiar never offered outside slot", all(fam not in r["available_tools"] for r in M if r["part"] != "slot"))
            check(f"{tag}: challenger never offered", all(ch not in r["available_tools"] for r in M))
            K = ("prompt_id", "position", "part", "query_family", "template", "query", "available_tools", "target_tool", "arguments")
            check(f"{tag}: background identical to pilot control (same positions)",
                  all({k: m[k] for k in K} == {k: c[k] for k in K} for m, c in zip(M, ctl) if m["part"] == "background")
                  and sum(m["part"] == "background" for m in M) == 1008)
            same = all(strip(m) == strip(o) if m["mix_source"] == "offer" else strip(m) == strip(e)
                       for m, o, e in zip(M, O, SE) if m["part"] == "slot")
            check(f"{tag}: every slot item equals the pilot offer or selected item at the same position", same)
            check(f"{tag}: positions identical to pilot", [m["prompt_id"] for m in M] == [o["prompt_id"] for o in O])
            src = {int(r["prompt_id"].rsplit('-', 1)[1]) - 1008 for r in slot if r["mix_source"] == "selected"}
            check(f"{tag}: selected subset = Random(1000+seed) sample", src == S)
            if arm == "A":
                MA = M
                for r in slot:
                    if r["mix_source"] == "selected":
                        tpl[r["template"]] += 1
            else:
                sw = {fam: ch, ch: fam}
                okB = all(b["available_tools"] == [sw.get(n, n) for n in a["available_tools"]] and
                          b["target_tool"] == sw.get(a["target_tool"], a["target_tool"]) and b["query"] == a["query"]
                          for a, b in zip(MA, M))
                check(f"{tag}: arm B = arm A with the twin names exchanged", okB)
            mt = ntok(M)
            toks.append(dict(seed=s, family=F, arm=arm, total=mt[0], loss=mt[1], ctl_total=ct[0], ctl_loss=ct[1],
                             total_rel=(mt[0] - ct[0]) / ct[0], loss_rel=(mt[1] - ct[1]) / ct[1]))
            check(f"{tag}: total tokens within 3% of control", abs(mt[0] - ct[0]) / ct[0] <= 0.03, f"{(mt[0]-ct[0])/ct[0]:+.4f}")
        check(f"s{s} {F}: selected-subset templates span all 6 train templates", len(tpl) == 6, dict(tpl))

n_fail = sum(not c["ok"] for c in checks)
rep = os.path.join(root, "ext1/reports/DATA_VALIDATION_mix")
if os.path.exists(rep + ".md"):
    sys.exit("refusing to overwrite " + rep)
json.dump(dict(checks=checks, tokens=toks), open(rep + ".json", "w"), indent=1)
L = [f"# DATA_VALIDATION_mix ({len(checks)} checks, {n_fail} failed)", "",
     "| seed | family | arm | total tokens | vs control | loss tokens | vs control |", "|---|---|---|---|---|---|---|"]
L += [f"| {t['seed']} | {t['family']} | {t['arm']} | {t['total']} | {t['total_rel']:+.2%} | {t['loss']} | {t['loss_rel']:+.2%} |" for t in toks]
L += ["", "| check | result | detail |", "|---|---|---|"] + [f"| {c['check']} | {'PASS' if c['ok'] else 'FAIL'} | {c['detail']} |" for c in checks]
open(rep + ".md", "w").write("\n".join(L) + "\n")
print(f"{len(checks)} checks, {n_fail} failed -> {rep}.md")
sys.exit(1 if n_fail else 0)
