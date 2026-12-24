"""Three-condition data generation for the offer-only pilot (EXPERIMENT_PROTOCOL.md, DATA_SPEC.md).

Writes, for every seed s, target family F and arm a:
  data/s{s}/offer_{F}_{a}.jsonl      background + 420 slot items where F's familiar twin is OFFERED, never the label
  data/s{s}/selected_{F}_{a}.jsonl   background + 420 F queries whose label is F's familiar twin (D1 / single-target recipe)
  data/s{s}/control.jsonl            background + the same 420 slot items as `offer`, with the familiar twin replaced
                                     by a background tool (no target-family tool anywhere)
and data/eval.jsonl (identical for every run). CPU only; deterministic.
Usage: python generate_data.py [--config ../configs/sft_pilot.yaml] [--out ../data]
"""
import argparse, json, os, random, hashlib
import yaml
from catalog import FAM, FAMILIES, sibling, fill

PLACEHOLDER = "__SLOT__"


def load_cfg(path):
    return yaml.safe_load(open(path))


class Design:
    def __init__(self, cfg):
        d = cfg["data"]
        self.targets = d["target_families"]
        self.bg = [f["id"] for f in FAMILIES if f["id"] not in self.targets]
        self.n_bg, self.n_slot, self.k = d["n_background"], d["n_slot"], d["catalog_size"]
        self.eval_fills, self.eval_seed = d["eval_fills_per_template"], d["eval_seed"]
        assert self.n_bg == len(self.bg) * 6 * 7, "n_background must equal 24 families x 6 templates x 7 fills"

    # one fixed twin per background family per seed (identical across arms and conditions)
    def bg_twin(self, seed):
        r = random.Random(100 + seed)
        return {g: FAM[g]["twins"][r.randrange(2)] for g in self.bg}

    @staticmethod
    def familiar(F, arm):
        return FAM[F]["twins"][0 if arm == "A" else 1]

    @staticmethod
    def challenger(F, arm):
        return FAM[F]["twins"][1 if arm == "A" else 0]

    def hard_sib(self, g):
        """Sibling used as a hard distractor, unless it is a target family (targets never appear outside slots)."""
        s = sibling(g)
        return None if s in self.targets else s

    def _catalog(self, g, rng, n_real):
        """g first, its sibling if allowed, then random background families; n_real families in total."""
        cat = [g] + ([self.hard_sib(g)] if self.hard_sib(g) else [])
        pool = [h for h in self.bg if h not in cat and h != sibling(g)]
        cat += rng.sample(pool, n_real - len(cat))
        return cat

    # ------------------------------------------------------------ background (identical in every condition)
    def background(self, seed):
        qr, cr = random.Random(7), random.Random(500 + seed)
        out = []
        for g in self.bg:
            for ti, tpl in enumerate(FAM[g]["train"]):
                for k in range(7):
                    vals = fill(g, qr)
                    cat = self._catalog(g, cr, self.k)
                    cr.shuffle(cat)
                    out.append(dict(part="background", query_family=g, template=f"{g}/train{ti}",
                                    query=tpl.format(**vals), vals=vals, catalog=cat))
        return out

    # ------------------------------------------------------------ slot skeleton shared by offer and control
    def slot_skeleton(self, seed):
        qr, cr, xr = random.Random(20 + seed), random.Random(600 + seed), random.Random(300 + seed)
        out = []
        for i in range(self.n_slot):
            g = cr.choice(self.bg)
            ti = cr.randrange(6)
            vals = fill(g, qr)
            cat = self._catalog(g, cr, self.k - 1) + [PLACEHOLDER]
            cr.shuffle(cat)
            sub = xr.choice([h for h in self.bg if h not in cat and h != sibling(g)])  # control's replacement
            out.append(dict(part="slot", query_family=g, template=f"{g}/train{ti}",
                            query=FAM[g]["train"][ti].format(**vals), vals=vals, catalog=cat, substitute=sub))
        return out

    def slot_selected(self, seed, F):
        qr, cr = random.Random(40 + seed), random.Random(700 + seed)
        out = []
        for i in range(self.n_slot):
            ti = i % 6
            vals = fill(F, qr)
            cat = self._catalog(F, cr, self.k)
            cr.shuffle(cat)
            out.append(dict(part="slot", query_family=F, template=f"{F}/train{ti}",
                            query=FAM[F]["train"][ti].format(**vals), vals=vals, catalog=cat))
        return out

    # ------------------------------------------------------------ materialise one training file
    def build(self, seed, cond, F=None, arm=None):
        bgt = self.bg_twin(seed)
        bg = self.background(seed)
        if cond == "selected":
            slot = self.slot_selected(seed, F)
        else:
            slot = self.slot_skeleton(seed)
        items = bg + slot
        order = list(range(len(items)))
        random.Random(900 + seed).shuffle(order)       # same permutation in every condition of a seed
        fam_tw = self.familiar(F, arm) if F else None
        ch_tw = self.challenger(F, arm) if F else None
        recs = []
        for pos, idx in enumerate(order):
            it = items[idx]
            names = []
            for fid in it["catalog"]:
                if fid == PLACEHOLDER:
                    names.append(fam_tw if cond == "offer" else bgt[it["substitute"]])
                elif fid in self.targets:
                    assert cond == "selected" and fid == F
                    names.append(fam_tw)
                else:
                    names.append(bgt[fid])
            gold = fam_tw if it["query_family"] in self.targets else bgt[it["query_family"]]
            recs.append(dict(
                prompt_id=f"s{seed}-{it['part']}-{idx:04d}", position=pos, part=it["part"],
                condition=cond, arm=arm, target_family=F, query_family=it["query_family"],
                template=it["template"], query=it["query"], available_tools=names,
                target_tool=gold, selected_tool=gold, arguments=it["vals"],
                offered_tool_A=(F is not None and FAM[F]["twins"][0] in names),
                offered_tool_B=(F is not None and FAM[F]["twins"][1] in names),
                familiar_tool=fam_tw, challenger_tool=ch_tw,
                familiar_offered=(fam_tw in names) if F else False,
                familiar_selected=(gold == fam_tw) if F else False,
                challenger_offered=(ch_tw in names) if F else False,
                challenger_selected=(gold == ch_tw) if F else False,
                tool_success=True, task_quality=1.0, trajectory_source="fixed",
                training_objective="sft", generation=0, random_seed=seed))
        return recs

    # ------------------------------------------------------------ held-out evaluation set
    def eval_set(self):
        r = random.Random(self.eval_seed)
        bgt = self.bg_twin(0)   # background tools in eval catalogs: seed-0 twins (both arms; irrelevant to the metric)
        out = []
        for F in self.targets:
            t0, t1 = FAM[F]["twins"]
            qs = []
            for ti, tpl in enumerate(FAM[F]["eval"]):
                for k in range(self.eval_fills):
                    vals = fill(F, r)
                    qs.append((f"{F}/eval{ti}", tpl.format(**vals), vals))
            for qi, (tid, q, vals) in enumerate(qs):
                others = self._catalog(F, r, self.k - 1)[1:]          # sibling (if allowed) + background
                # TIE: both twins, 2 orders (swap the two twin positions)
                slots = [None, None] + [bgt[o] for o in others]
                pos = list(range(self.k)); r.shuffle(pos)
                for order in (0, 1):
                    cat = [None] * self.k
                    a, b = (t0, t1) if order == 0 else (t1, t0)
                    cat[pos[0]], cat[pos[1]] = a, b
                    for p, nm in zip(pos[2:], slots[2:]):
                        cat[p] = nm
                    out.append(dict(eval_id=f"{F}-TIE-{qi:02d}-o{order}", kind="TIE", target_family=F,
                                    query_family=F, template=tid, query=q, gold_args=vals, tools=cat, twin_order=order))
                # SOLO: one twin only (+ an extra background tool), each twin
                extra = r.choice([h for h in self.bg if bgt[h] not in slots and h != sibling(F)])
                for k_tw, tw in enumerate((t0, t1)):
                    cat = [tw] + [bgt[o] for o in others] + [bgt[extra]]
                    rr = random.Random(10_000 * self.targets.index(F) + qi); rr.shuffle(cat)
                    out.append(dict(eval_id=f"{F}-SOLO-{qi:02d}-t{k_tw}", kind="SOLO", target_family=F,
                                    query_family=F, template=tid, query=q, gold_args=vals, tools=cat, twin_order=k_tw))
            # DISTRACT: background eval queries with both F twins present as irrelevant tools
            for qi in range(4 * self.eval_fills):
                g = r.choice([h for h in self.bg if h != sibling(F)])
                ti = r.randrange(4)
                vals = fill(g, r)
                base = self._catalog(g, r, self.k - 2)
                pos = list(range(self.k)); r.shuffle(pos)
                for order in (0, 1):
                    cat = [None] * self.k
                    a, b = (t0, t1) if order == 0 else (t1, t0)
                    cat[pos[0]], cat[pos[1]] = a, b
                    for p, fid in zip(pos[2:], base):
                        cat[p] = bgt[fid]
                    out.append(dict(eval_id=f"{F}-DIS-{qi:02d}-o{order}", kind="DISTRACT", target_family=F,
                                    query_family=g, template=f"{g}/eval{ti}", query=FAM[g]["eval"][ti].format(**vals),
                                    gold_args=vals, tools=cat, twin_order=order))
        return out


def write_jsonl(path, recs):
    with open(path, "w") as f:
        for x in recs:
            f.write(json.dumps(x) + "\n")
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    here = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--config", default=os.path.join(here, "../configs/sft_pilot.yaml"))
    ap.add_argument("--out", default=os.path.join(here, "../data"))
    a = ap.parse_args()
    cfg = load_cfg(a.config)
    D = Design(cfg)
    hashes = {}
    for s in cfg["data"]["seeds"]:
        d = os.path.join(a.out, f"s{s}")
        os.makedirs(d, exist_ok=True)
        hashes[f"s{s}/control.jsonl"] = write_jsonl(os.path.join(d, "control.jsonl"), D.build(s, "control"))
        for F in D.targets:
            for arm in cfg["data"]["arms"]:
                for cond in ("offer", "selected"):
                    fn = f"{cond}_{F}_{arm}.jsonl"
                    hashes[f"s{s}/{fn}"] = write_jsonl(os.path.join(d, fn), D.build(s, cond, F, arm))
    hashes["eval.jsonl"] = write_jsonl(os.path.join(a.out, "eval.jsonl"), D.eval_set())
    with open(os.path.join(a.out, "MANIFEST.sha256"), "w") as f:
        for k in sorted(hashes):
            f.write(f"{hashes[k]}  {k}\n")
    print(f"wrote {len(hashes)} files to {a.out}")


if __name__ == "__main__":
    main()
