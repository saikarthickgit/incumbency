"""EXT3 data generator (EXT3_PROTOCOL.md). Deterministic given data/args_cache.jsonl.

Step 1  python generate_ext3.py --plan        -> data/args_needed.jsonl  (every (tool, query) whose arguments a target needs)
Step 2  python make_args.py                    -> data/args_cache.jsonl   (base-model greedy arguments, generated once)
Step 3  python generate_ext3.py                -> data/s{seed}/{control,offer_C{c}_{arm},selected_C{c}_{arm}}.jsonl, data/eval.jsonl,
                                                  data/design.json, data/MANIFEST.sha256
Refuses to overwrite existing data files.
"""
import argparse, hashlib, json, os, random, sys
from ext3_catalog import CLUSTERS, QUERIES, CLUSTER_APIS

here = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(here, "..", "data")
DESIGN_SEED = 20261215
SEEDS, ARMS = [0, 1, 2], ["A", "B"]
N_TARGET, N_SLOT, N_EVAL_Q, CAT, SEL_REPEAT = 4, 420, 40, 6, 7
EVAL_SEED = 777

# ---------------- fixed design (no model output is used to make any of these choices)
TARGETS = sorted(random.Random(DESIGN_SEED).sample(CLUSTERS, N_TARGET))
BACKGROUND = [c for c in CLUSTERS if c not in TARGETS]
TWINS = {c: sorted(random.Random(DESIGN_SEED + c).sample(sorted(CLUSTER_APIS[c]), 2)) for c in TARGETS}
SPLIT = {}
for c in TARGETS:
    idx = list(range(100))
    ev = sorted(random.Random(DESIGN_SEED + 50 + c).sample(idx, N_EVAL_Q))
    SPLIT[c] = dict(eval=[QUERIES[c][i] for i in ev], train=[QUERIES[c][i] for i in idx if i not in ev])
BG_LABEL = {c: random.Random(DESIGN_SEED + 100 + c).choice(sorted(CLUSTER_APIS[c])) for c in BACKGROUND}
BG_POOL = sorted(n for c in BACKGROUND for n in CLUSTER_APIS[c])          # distractor pool (background clusters only)
OWN = {n: c for c in BACKGROUND for n in CLUSTER_APIS[c]}


def distractors(rng, k, exclude_cluster, exclude=()):
    pool = [n for n in BG_POOL if OWN[n] != exclude_cluster and n not in exclude]
    return rng.sample(pool, k)


def needed():
    out = set()
    for c in BACKGROUND:
        for q in QUERIES[c]:
            out.add((BG_LABEL[c], q))
    for c in TARGETS:
        for t in TWINS[c]:
            for q in SPLIT[c]["train"]:
                out.add((t, q))
    return sorted(out)


def rec(seed, pos, part, cond, arm, F, qc, q, tools, label, args, fam, ch):
    return dict(prompt_id=f"s{seed}-{pos:04d}", position=pos, part=part, condition=cond, arm=arm, target_family=F,
                query_family=qc, query=q, available_tools=tools, target_tool=label, selected_tool=label, arguments=args,
                familiar_tool=fam, challenger_tool=ch, familiar_offered=fam in tools if fam else False,
                familiar_selected=label == fam, challenger_offered=ch in tools if ch else False,
                challenger_selected=label == ch, tool_success=True, task_quality=1.0, trajectory_source="fixed",
                training_objective="sft", generation=0, random_seed=seed, dataset="biasbusters_iclr2026")


def build_seed(seed, ARGS):
    rng = random.Random(seed)
    bg_q = [(c, q) for c in BACKGROUND for q in QUERIES[c]]                 # 600 background queries
    bg_items = []
    for c, q in bg_q:
        tools = [BG_LABEL[c]] + distractors(rng, CAT - 1, c, exclude=(BG_LABEL[c],))
        rng.shuffle(tools)
        bg_items.append((c, q, tools))
    slot_q = rng.sample(bg_q, N_SLOT)                                        # the 420 slot queries (offer / control)
    slot_base = []
    for c, q in slot_q:
        others = distractors(rng, CAT - 2, c, exclude=(BG_LABEL[c],))
        sub = distractors(rng, 1, c, exclude=(BG_LABEL[c], *others))[0]    # control's substitute for the familiar slot
        tools = [BG_LABEL[c]] + others + ["<SLOT>"]
        rng.shuffle(tools)
        slot_base.append((c, q, tools, sub))
    sel_base = {}
    for F in TARGETS:
        qs = [q for q in SPLIT[F]["train"] for _ in range(SEL_REPEAT)]       # 60 x 7 = 420
        items = []
        for q in qs:
            tools = ["<SLOT>"] + distractors(rng, CAT - 1, None)
            rng.shuffle(tools)
            items.append((q, tools))
        sel_base[F] = items
    n = len(bg_items) + N_SLOT
    perm = list(range(n)); rng.shuffle(perm)                                 # positions: identical in all files of a seed
    files = {}

    def assemble(slot_recs, cond, arm, F, fam, ch):
        out = []
        for i, (c, q, tools) in enumerate(bg_items):
            lab = BG_LABEL[c]
            out.append((perm[i], ("background", c, q, tools, lab, ARGS[(lab, q)])))
        for j, r in enumerate(slot_recs):
            out.append((perm[len(bg_items) + j], r))
        out.sort()
        return [rec(seed, pos, part, cond, arm, F, qc, q, tools, lab, args, fam, ch)
                for pos, (part, qc, q, tools, lab, args) in out]

    files["control"] = assemble([("slot", c, q, [sub if t == "<SLOT>" else t for t in tools], BG_LABEL[c],
                                  ARGS[(BG_LABEL[c], q)]) for c, q, tools, sub in slot_base], "control", None, None, None, None)
    for F in TARGETS:
        for arm in ARMS:
            fam, ch = (TWINS[F][0], TWINS[F][1]) if arm == "A" else (TWINS[F][1], TWINS[F][0])
            files[f"offer_C{F}_{arm}"] = assemble(
                [("slot", c, q, [fam if t == "<SLOT>" else t for t in tools], BG_LABEL[c], ARGS[(BG_LABEL[c], q)])
                 for c, q, tools, sub in slot_base], "offer", arm, F, fam, ch)
            files[f"selected_C{F}_{arm}"] = assemble(
                [("slot", F, q, [fam if t == "<SLOT>" else t for t in tools], fam, ARGS[(fam, q)])
                 for q, tools in sel_base[F]], "selected", arm, F, fam, ch)
    return files


def build_eval():
    rng = random.Random(EVAL_SEED)
    items = []
    for F in TARGETS:
        t0, t1 = TWINS[F]
        for qi, q in enumerate(SPLIT[F]["eval"]):
            others = distractors(rng, CAT - 2, None)
            pos = sorted(rng.sample(range(CAT), 2))
            for order in (0, 1):
                a, b = (t0, t1) if order == 0 else (t1, t0)
                tools, k = [], iter(others)
                for i in range(CAT):
                    tools.append(a if i == pos[0] else b if i == pos[1] else next(k))
                items.append(dict(eval_id=f"C{F}-TIE-{qi:02d}-o{order}", kind="TIE", target_family=f"C{F}",
                                  query_family=f"C{F}", query=q, gold_args={}, tools=tools, twin_order=order))
            for w, tw in enumerate((t0, t1)):
                tools = [tw] + distractors(rng, CAT - 1, None)
                rng.shuffle(tools)
                items.append(dict(eval_id=f"C{F}-SOLO-{qi:02d}-t{w}", kind="SOLO", target_family=f"C{F}",
                                  query_family=f"C{F}", query=q, gold_args={}, tools=tools, twin=tw))
    return items


def write_jsonl(p, rows):
    if os.path.exists(p):
        sys.exit(f"refusing to overwrite {p}")
    with open(p, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true")
    a = ap.parse_args()
    os.makedirs(D, exist_ok=True)
    if a.plan:
        write_jsonl(os.path.join(D, "args_needed.jsonl"), [dict(tool=t, query=q) for t, q in needed()])
        print(len(needed()), "argument fills needed")
        return
    ARGS = {(r["tool"], r["query"]): r["arguments"] for r in map(json.loads, open(os.path.join(D, "args_cache.jsonl")))}
    assert set(needed()) <= set(ARGS), "args_cache incomplete"
    design = dict(design_seed=DESIGN_SEED, targets=TARGETS, background=BACKGROUND, twins=TWINS, bg_label=BG_LABEL,
                  eval_queries={c: SPLIT[c]["eval"] for c in TARGETS}, train_queries={c: SPLIT[c]["train"] for c in TARGETS},
                  n_slot=N_SLOT, catalog_size=CAT, sel_repeat=SEL_REPEAT, eval_seed=EVAL_SEED)
    json.dump(design, open(os.path.join(D, "design.json"), "x"), indent=1)
    for s in SEEDS:
        os.makedirs(os.path.join(D, f"s{s}"), exist_ok=True)
        for name, rows in build_seed(s, ARGS).items():
            write_jsonl(os.path.join(D, f"s{s}", name + ".jsonl"), rows)
    write_jsonl(os.path.join(D, "eval.jsonl"), build_eval())
    for F in TARGETS:
        write_jsonl(os.path.join(D, f"eval_C{F}.jsonl"), [r for r in build_eval() if r["target_family"] == f"C{F}"])
    with open(os.path.join(D, "MANIFEST.sha256"), "x") as f:
        for root, _, fs in sorted(os.walk(D)):
            for fn in sorted(fs):
                if fn.endswith(".jsonl") or fn == "design.json":
                    p = os.path.join(root, fn)
                    f.write(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  {os.path.relpath(p, D)}\n")
    print("data written; targets", TARGETS, "twins", TWINS)


if __name__ == "__main__":
    main()
