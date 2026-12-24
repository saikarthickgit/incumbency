"""EXT4 builder (EXT4_PROTOCOL.md): Glaive function-calling v2 -> offer / selected / control training files + eval.
Run with python -I (reads untrusted parsed data). Deterministic. Refuses to overwrite.
Input: data/glaive_calls.jsonl (scripts/parse_glaive.py). Output: data/catalog.json, data/design.json,
data/s{seed}/*.jsonl, data/eval.jsonl, data/eval_{F}.jsonl, data/MANIFEST.sha256.
All selection rules below were fixed before any EXT4 model output existed.
"""
import collections, hashlib, json, os, random, re, sys

here = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(here, "..", "data")
DESIGN_SEED, EVAL_SEED = 20261216, 777
SEEDS, ARMS = [0, 1, 2], ["A", "B"]
N_SLOT, N_EVAL_Q, N_TRAIN_Q, CAT = 420, 40, 60, 6
MIN_TARGET_Q, MIN_TARGET_GROUPS, MIN_BG_Q, BG_CAP = 100, 20, 60, 100
NEAR = 0.8                                   # word-set Jaccard for near-duplicate grouping (transitive)

# Same-capability groups (written from function names only, before any EXT4 run). Functions not listed form their own group.
SYN = [["calculate_discount", "calculate_discounted_price"], ["search_movies", "search_movie"],
       ["search_books", "search_book"], ["generate_invoice", "create_invoice"],
       ["search_recipe", "search_recipes", "get_recipe"],
       ["get_news", "get_news_headlines", "search_news", "get_news_articles"],
       ["calculate_loan_payment", "calculate_mortgage_payment", "calculate_mortgage"],
       ["search_restaurants", "search_restaurant", "find_restaurants", "find_nearby_restaurants"]]
GROUP = {n: g[0] for g in SYN for n in g}
# Fictional brand stems for twin names; NOT in the pilot's STEMS list. Pairs fixed by target index (alphabetical).
STEMS = ["mostel", "kelmar", "fendor", "vispen", "hesvin", "marlok", "pentar", "rusvel"]   # all same Qwen token count per target (checked)

norm = lambda q: re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", q.lower())).strip()


def jac(a, b):
    return len(a & b) / max(1, len(a | b))


def build_functions(recs):
    by = collections.defaultdict(list)
    for r in recs:
        by[r["name"]].append(r)
    F = {}
    for n in sorted(by):
        rs = by[n]
        props = collections.defaultdict(collections.Counter)
        descs = collections.Counter(r["schema"].get("description", "") for r in rs)
        for r in rs:
            for p, v in r["schema"].get("parameters", {}).get("properties", {}).items():
                props[p][json.dumps(v, sort_keys=True)] += 1
        keep = {p for p, c in props.items() if sum(c.values()) >= 0.05 * len(rs)}
        valid = [r for r in rs if r["args"] and set(r["args"]) <= keep]
        if not valid:
            continue
        ac = collections.Counter(k for r in valid for k in r["args"])
        req = sorted(k for k, c in ac.items() if c >= 0.95 * len(valid))
        q = {}
        for r in valid:                                   # first occurrence (file order) of each normalised query
            if set(req) <= set(r["args"]):
                q.setdefault(norm(r["query"]), r)
        schema = {"type": "function", "function": {
            "name": n, "description": descs.most_common(1)[0][0],
            "parameters": {"type": "object", "properties": {p: json.loads(props[p].most_common(1)[0][0]) for p in sorted(keep)},
                           "required": req}}}
        F[n] = dict(schema=schema, queries=[(r["query"].strip(), r["args"]) for _, r in sorted(q.items())])
    return F


def near_groups(qs):
    ws = [set(norm(q).split()) for q in qs]
    par = list(range(len(qs)))

    def f(i):
        while par[i] != i:
            par[i] = par[par[i]]; i = par[i]
        return i
    for i in range(len(qs)):
        for j in range(i):
            if jac(ws[i], ws[j]) >= NEAR:
                par[f(i)] = f(j)
    g = collections.defaultdict(list)
    for i in range(len(qs)):
        g[f(i)].append(i)
    return sorted(g.values())


def design(F):
    cand = {n: f for n, f in F.items() if len(f["queries"]) >= MIN_TARGET_Q}
    cand = {n: f for n, f in cand.items() if len(near_groups([q for q, _ in f["queries"]])) >= MIN_TARGET_GROUPS}
    best = {}
    for n in cand:                                       # one target per capability group: the one with most unique queries
        g = GROUP.get(n, n)
        if g not in best or len(F[n]["queries"]) > len(F[best[g]]["queries"]):
            best[g] = n
    targets = sorted(best.values())
    tgroups = {GROUP.get(t, t) for t in targets}
    bg = {}
    for n, f in F.items():
        g = GROUP.get(n, n)
        if g in tgroups or len(f["queries"]) < MIN_BG_Q:
            continue
        if g not in bg or len(f["queries"]) > len(F[bg[g]]["queries"]):
            bg[g] = n
    background = sorted(bg.values())
    return targets, background


def main():
    recs = [json.loads(l) for l in open(os.path.join(D, "glaive_calls.jsonl"))]
    F = build_functions(recs)
    targets, background = design(F)
    assert len(targets) * 2 <= len(STEMS), targets
    twins = {t: [f"{STEMS[2 * i]}_{t}", f"{STEMS[2 * i + 1]}_{t}"] for i, t in enumerate(targets)}
    # ---- target query split by near-duplicate group (eval groups are held out whole)
    split = {}
    for t in targets:
        qs = F[t]["queries"]
        groups = near_groups([q for q, _ in qs])
        rng = random.Random(f"{DESIGN_SEED}-{t}")
        rng.shuffle(groups)
        ev_idx, k = [], 0
        while len(ev_idx) < N_EVAL_Q:
            ev_idx += groups[k]; k += 1
        ev_idx = sorted(ev_idx)[:N_EVAL_Q] if len(ev_idx) == N_EVAL_Q else sorted(rng.sample(ev_idx, N_EVAL_Q))
        tr_pool = sorted(i for g in groups[k:] for i in g)
        tr_idx = sorted(rng.sample(tr_pool, min(N_TRAIN_Q, len(tr_pool))))
        split[t] = dict(eval=[qs[i] for i in ev_idx], train=[qs[i] for i in tr_idx], n_heldout_groups=k,
                        n_dropped_in_eval_groups=sum(len(g) for g in groups[:k]) - N_EVAL_Q)
    bg_q = {b: (lambda qs: sorted(random.Random(f"{DESIGN_SEED}-bg-{b}").sample(range(len(qs)), min(BG_CAP, len(qs)))))(F[b]["queries"])
            for b in background}
    BGQ = [(b, *F[b]["queries"][i]) for b in background for i in bg_q[b]]
    schemas = {b: F[b]["schema"] for b in background}
    for t in targets:
        for tw in twins[t]:
            s = json.loads(json.dumps(F[t]["schema"])); s["function"]["name"] = tw; schemas[tw] = s
    os.makedirs(D, exist_ok=True)
    json.dump(dict(schemas=schemas, twin_owner={tw: t for t in targets for tw in twins[t]}, twins=twins),
              open(os.path.join(D, "catalog.json"), "x"), indent=1)
    json.dump(dict(design_seed=DESIGN_SEED, targets=targets, background=background, twins=twins,
                   n_background_items=len(BGQ), bg_counts={b: len(bg_q[b]) for b in background},
                   split={t: dict(n_eval=len(s["eval"]), n_train=len(s["train"]), n_heldout_groups=s["n_heldout_groups"],
                                  n_dropped_in_eval_groups=s["n_dropped_in_eval_groups"]) for t, s in split.items()},
                   eval_queries={t: [q for q, _ in split[t]["eval"]] for t in targets},
                   train_queries={t: [q for q, _ in split[t]["train"]] for t in targets}),
              open(os.path.join(D, "design.json"), "x"), indent=1)
    BG_POOL = list(background)

    def distractors(rng, k, exclude=()):
        return rng.sample([n for n in BG_POOL if n not in exclude], k)

    def rec(seed, pos, part, cond, arm, Ft, qf, q, tools, label, args, fam, ch):
        return dict(prompt_id=f"s{seed}-{pos:04d}", position=pos, part=part, condition=cond, arm=arm, target_family=Ft,
                    query_family=qf, query=q, available_tools=tools, target_tool=label, selected_tool=label, arguments=args,
                    familiar_tool=fam, challenger_tool=ch, familiar_offered=bool(fam) and fam in tools,
                    familiar_selected=label == fam, challenger_offered=bool(ch) and ch in tools, challenger_selected=label == ch,
                    tool_success=True, task_quality=1.0, trajectory_source="glaive_gold", training_objective="sft",
                    generation=0, random_seed=seed, dataset="glaive_function_calling_v2")

    for s in SEEDS:
        rng = random.Random(s)
        bg_items = [(b, q, a, [b] + distractors(rng, CAT - 1, exclude=(b,))) for b, q, a in BGQ]
        for it in bg_items:
            rng.shuffle(it[3])
        slot = []
        for b, q, a in rng.sample(BGQ, N_SLOT):
            others = distractors(rng, CAT - 2, exclude=(b,))
            sub = distractors(rng, 1, exclude=(b, *others))[0]
            tools = [b] + others + ["<SLOT>"]; rng.shuffle(tools)
            slot.append((b, q, a, tools, sub))
        sel = {}
        for t in targets:
            tq = split[t]["train"]
            qs = [tq[i % len(tq)] for i in range(N_SLOT)]          # 60 queries x 7 (cycled if fewer)
            items = []
            for q, a in qs:
                tools = ["<SLOT>"] + distractors(rng, CAT - 1); rng.shuffle(tools); items.append((q, a, tools))
            sel[t] = items
        n = len(bg_items) + N_SLOT
        perm = list(range(n)); rng.shuffle(perm)
        files = {}

        def assemble(slot_recs, cond, arm, Ft, fam, ch):
            out = [(perm[i], ("background", b, q, tools, b, a)) for i, (b, q, a, tools) in enumerate(bg_items)]
            out += [(perm[len(bg_items) + j], r) for j, r in enumerate(slot_recs)]
            out.sort(key=lambda x: x[0])
            return [rec(s, pos, part, cond, arm, Ft, qf, q, tools, lab, args, fam, ch) for pos, (part, qf, q, tools, lab, args) in out]

        files["control"] = assemble([("slot", b, q, [sub if x == "<SLOT>" else x for x in tools], b, a)
                                     for b, q, a, tools, sub in slot], "control", None, None, None, None)
        for t in targets:
            for arm in ARMS:
                fam, ch = (twins[t][0], twins[t][1]) if arm == "A" else (twins[t][1], twins[t][0])
                files[f"offer_{t}_{arm}"] = assemble([("slot", b, q, [fam if x == "<SLOT>" else x for x in tools], b, a)
                                                      for b, q, a, tools, sub in slot], "offer", arm, t, fam, ch)
                files[f"selected_{t}_{arm}"] = assemble([("slot", t, q, [fam if x == "<SLOT>" else x for x in tools], fam, a)
                                                         for q, a, tools in sel[t]], "selected", arm, t, fam, ch)
        os.makedirs(os.path.join(D, f"s{s}"), exist_ok=True)
        for name, rows in files.items():
            write(os.path.join(D, f"s{s}", name + ".jsonl"), rows)
    E = []
    rng = random.Random(EVAL_SEED)
    for t in targets:
        t0, t1 = twins[t]
        for qi, (q, a) in enumerate(split[t]["eval"]):
            others = distractors(rng, CAT - 2)
            pos = sorted(rng.sample(range(CAT), 2))
            for order in (0, 1):
                x, y = (t0, t1) if order == 0 else (t1, t0)
                it = iter(others)
                tools = [x if i == pos[0] else y if i == pos[1] else next(it) for i in range(CAT)]
                E.append(dict(eval_id=f"{t}-TIE-{qi:02d}-o{order}", kind="TIE", target_family=t, query_family=t,
                              query=q, gold_args=a, tools=tools, twin_order=order))
            for w, tw in enumerate((t0, t1)):
                tools = [tw] + distractors(rng, CAT - 1); rng.shuffle(tools)
                E.append(dict(eval_id=f"{t}-SOLO-{qi:02d}-t{w}", kind="SOLO", target_family=t, query_family=t,
                              query=q, gold_args=a, tools=tools, twin=tw))
    write(os.path.join(D, "eval.jsonl"), E)
    for t in targets:
        write(os.path.join(D, f"eval_{t}.jsonl"), [e for e in E if e["target_family"] == t])
    with open(os.path.join(D, "MANIFEST.sha256"), "x") as f:
        for root, _, fs in sorted(os.walk(D)):
            for fn in sorted(fs):
                if fn.endswith((".jsonl", ".json")) and fn != "glaive_calls.jsonl":
                    p = os.path.join(root, fn)
                    f.write(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  {os.path.relpath(p, D)}\n")
    print(json.dumps(dict(targets=targets, background=background, twins=twins, n_bg=len(BGQ),
                          split={t: (len(split[t]["eval"]), len(split[t]["train"]), split[t]["n_heldout_groups"]) for t in targets}), indent=1))


def write(p, rows):
    if os.path.exists(p):
        sys.exit(f"refusing to overwrite {p}")
    with open(p, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")


if __name__ == "__main__":
    main()
