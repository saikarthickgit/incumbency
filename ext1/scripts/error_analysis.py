"""POST HOC, EXPLORATORY (requested 2026-12-13 after EXT1 results). Reads existing eval files only; no model is run.

For every offer-only and control model of the pilot (results/eval) and of EXT1 families (ext1/results/eval_families):
  TIE items (both twins offered; one greedy generation each, frozen evaluate.py): failures classified as
    no_call          no parsable <tool_call>
    wrong_tool       a real tool name of another family
    misspelled       a name that is not a real tool; attributed to the twin it is closest to (difflib ratio >= 0.6),
                     else 'nonexistent'
    arg_schema       correct family, argument keys differ from the gold keys
    arg_value        correct family and keys, some value differs (frozen executor normalisation)
  and every generation is labelled by which twin it called: familiar / challenger / neither.
  SOLO items (only ONE twin offered; NO generation exists, only choice probabilities): failure = the scorer's top choice
    is not the offered twin ('wrong_tool (scorer)'); split by which twin is offered (familiar / challenger).
Roles: in an arm-A run the familiar twin is twin 0. Control models have no familiar tool; they are reported twice, with
arm-A and with arm-B roles, so each offer arm has an exactly matched reference.
Writes ext1/reports/ERRORS_offer_control.md/.json (refuses to overwrite).
"""
import collections, difflib, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))
from catalog import FAM, TWIN_OWNER, sibling   # frozen
from evaluate import parse_call, norm          # frozen (imports torch; no model loaded)

OUT = os.path.join(root, "ext1/reports/ERRORS_offer_control")
STUDIES = [("pilot", os.path.join(root, "results/eval"), os.path.join(root, "data/eval.jsonl"),
            ["nutrition_lookup", "unit_convert"]),
           ("families", os.path.join(root, "ext1/results/eval_families"), os.path.join(root, "ext1/data_families/eval.jsonl"),
            ["crypto_price", "translate_text", "send_email", "transit_times"])]
TIE_CLASSES = ["no_call", "wrong_tool", "misspelled_fam", "misspelled_ch", "nonexistent", "arg_schema", "arg_value"]


def ld(p):
    return [json.loads(l) for l in open(p)]


def classify(r, gold, F, fam, ch):
    call = None
    m = re.search(r"<tool_call>\s*(\{.*?\})\s*</tool_call>", r["gen_text"], re.S)
    if m:
        try:
            call = json.loads(m.group(1))
        except json.JSONDecodeError:
            call = None
    if call is None or not isinstance(call, dict) or "name" not in call:
        return "neither", "no_call", None
    n = call["name"]
    who = "familiar" if n == fam else "challenger" if n == ch else "neither"
    if n not in TWIN_OWNER:
        rf, rc = difflib.SequenceMatcher(None, n, fam).ratio(), difflib.SequenceMatcher(None, n, ch).ratio()
        if max(rf, rc) >= 0.6:
            return who, ("misspelled_fam" if rf >= rc else "misspelled_ch"), n
        return who, "nonexistent", n
    if TWIN_OWNER[n] != F:
        return who, "wrong_tool", n
    args = call.get("arguments") or {}
    if not isinstance(args, dict) or set(args) != set(gold):
        return who, "arg_schema", json.dumps(sorted(args) if isinstance(args, dict) else str(args))
    if not all(norm(args[k]) == norm(gold[k]) for k in gold):
        return who, "arg_value", None
    return who, "success", None


def main():
    if os.path.exists(OUT + ".md"):
        sys.exit("refusing to overwrite " + OUT)
    rows, examples = [], collections.defaultdict(collections.Counter)
    for study, res, evp, fams in STUDIES:
        E = {e["eval_id"]: e for e in ld(evp)}
        for F in fams:
            t0, t1 = FAM[F]["twins"]
            for arm in ("A", "B"):
                fam, ch = (t0, t1) if arm == "A" else (t1, t0)
                for cond in ("control", "offer"):
                    agg = collections.Counter()
                    for s in (0, 1, 2):
                        tag = f"control_s{s}" if cond == "control" else f"offer_{F}_{arm}_s{s}"
                        for r in ld(os.path.join(res, tag + ".jsonl")):
                            if r["target_family"] != F or r["query_family"] != F:
                                continue
                            if r["kind"] == "TIE":
                                who, cls, ex = classify(r, E[r["eval_id"]]["gold_args"], F, fam, ch)
                                assert (cls == "success") == bool(r["success"]), (tag, r["eval_id"], cls)
                                agg["tie_n"] += 1; agg[f"tie_called_{who}"] += 1; agg[f"tie_{cls}"] += 1
                                if cls != "success":
                                    agg[f"tie_fail_called_{who}"] += 1
                                if ex and cls in ("misspelled_fam", "misspelled_ch", "nonexistent", "arg_schema", "wrong_tool"):
                                    examples[(study, F, cond, cls)][ex] += 1
                            elif r["kind"] == "SOLO":
                                offered = t0 if r["eval_id"].endswith("-t0") else t1
                                role = "familiar" if offered == fam else "challenger"
                                top = max(r["probs"], key=r["probs"].get)
                                agg[f"solo_n_{role}"] += 1
                                agg[f"solo_P_{role}"] += r["probs"][offered]
                                if top != offered:
                                    agg[f"solo_fail_{role}"] += 1
                                    agg[f"solo_fail_{role}_to_{'sibling' if TWIN_OWNER.get(top) == sibling(F) else 'other'}"] += 1
                    rows.append(dict(study=study, family=F, arm=arm, cond=cond, **agg))
    L = ["# Offer-only and control models: failure breakdown (POST HOC, EXPLORATORY; existing eval files only)", "",
         "Each row pools seeds 0–2 (TIE: 80 generations per model → 240 per row; SOLO: 40 items per twin per model → 120 per twin per row).",
         "Control rows use the roles of the same arm (arm A: familiar = twin 0), so each offer row has a matched control row.",
         "SOLO items have NO generation in the frozen evaluation; their only observable failure is the scorer's top choice not being",
         "the offered twin. Misspelled names and argument errors can only be counted on TIE items.", "",
         "## TIE (both twins offered): success, which twin was called, and failure classes (counts of 240)", "",
         "| study | family | arm | model | success | called fam / chal / neither | no call | wrong tool | misspelled (→fam / →chal) | nonexistent | arg schema | arg value | failures calling fam / chal / neither |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        g = lambda k: r.get(k, 0)
        L.append(f"| {r['study']} | {r['family']} | {r['arm']} | {r['cond']} | {g('tie_success')}/{g('tie_n')} ({g('tie_success')/g('tie_n'):.2f}) | "
                 f"{g('tie_called_familiar')} / {g('tie_called_challenger')} / {g('tie_called_neither')} | {g('tie_no_call')} | {g('tie_wrong_tool')} | "
                 f"{g('tie_misspelled_fam')} / {g('tie_misspelled_ch')} | {g('tie_nonexistent')} | {g('tie_arg_schema')} | {g('tie_arg_value')} | "
                 f"{g('tie_fail_called_familiar')} / {g('tie_fail_called_challenger')} / {g('tie_fail_called_neither')} |")
    L += ["", "## SOLO (only one twin offered): scorer top-choice failures, split by which twin was offered", "",
          "| study | family | arm | model | familiar offered: fail / n (mean P twin) | → sibling / other | challenger offered: fail / n (mean P twin) | → sibling / other |",
          "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        g = lambda k: r.get(k, 0)
        cells = []
        for role in ("familiar", "challenger"):
            n = g(f"solo_n_{role}")
            cells.append(f"{g(f'solo_fail_{role}')} / {n} ({g(f'solo_P_{role}')/n:.3f})")
            cells.append(f"{g(f'solo_fail_{role}_to_sibling')} / {g(f'solo_fail_{role}_to_other')}")
        L.append(f"| {r['study']} | {r['family']} | {r['arm']} | {r['cond']} | " + " | ".join(cells) + " |")
    L += ["", "## Most frequent offending strings (TIE)", ""]
    for (study, F, cond, cls), c in sorted(examples.items()):
        L.append(f"- {study} {F} {cond} {cls}: " + "; ".join(f"`{k}` ×{v}" for k, v in c.most_common(5)))
    open(OUT + ".md", "w").write("\n".join(L) + "\n")
    json.dump(dict(rows=rows, examples={"|".join(k): dict(v) for k, v in examples.items()}), open(OUT + ".json", "w"), indent=1)
    print("written", OUT + ".md")


if __name__ == "__main__":
    main()
