"""EXT1 follow-up: the 210-selected-only arm ("sel210"), ext1/SEL210_PROTOCOL.md.

Built from the FROZEN pilot Design (configs/sft_pilot.yaml) and the SAME slot subset S as the 50% arm
(generate_mix.subset: random.Random(1000 + seed).sample(range(420), 210)):
  * background: identical to the pilot (1,008 items, same positions);
  * slot j in S      -> the pilot `selected` item j (F query; familiar twin offered and the label)   [identical to the mix arm]
  * slot j not in S  -> the pilot `control` item j (background query; a background substitute tool, no target tool)
  => familiar offered 210, selected 210, never offered as a rejected distractor; challenger never offered.
So sel210 differs from mix ONLY in the 210 non-S slot items (control item instead of the offer item: one tool name each),
and from the pilot `selected` arm only in those same 210 positions (control item instead of a selected item).
Writes ext1/data_sel210/s{s}/sel210_{F}_{arm}.jsonl + MANIFEST.sha256. CPU only; deterministic; refuses to overwrite.
"""
import os, sys
import yaml

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))
from generate_data import Design, write_jsonl   # frozen
from generate_mix import subset                 # frozen (EXT1)


def build_sel210(D, seed, F, arm):
    sel = D.build(seed, "selected", F, arm)
    ctl = D.build(seed, "control", F, arm)
    S = subset(seed, D.n_slot)
    out = []
    for c, s in zip(ctl, sel):
        assert c["position"] == s["position"] and c["part"] == s["part"]
        if c["part"] == "background":
            assert c["prompt_id"] == s["prompt_id"] and c["available_tools"] == s["available_tools"]
            rec = dict(c)
        else:
            j = int(c["prompt_id"].rsplit("-", 1)[1]) - D.n_bg
            assert int(s["prompt_id"].rsplit("-", 1)[1]) - D.n_bg == j
            rec = dict(s if j in S else c)
            rec["sel210_source"] = "selected" if j in S else "control"
        rec["condition"] = "sel210"
        out.append(rec)
    return out


def main():
    cfg = yaml.safe_load(open(os.path.join(root, "configs/sft_pilot.yaml")))
    D = Design(cfg)
    outdir = os.path.join(root, "ext1/data_sel210")
    if os.path.exists(os.path.join(outdir, "MANIFEST.sha256")):
        sys.exit("refusing to overwrite ext1/data_sel210")
    hashes = {}
    for s in cfg["data"]["seeds"]:
        os.makedirs(os.path.join(outdir, f"s{s}"), exist_ok=True)
        for F in D.targets:
            for arm in cfg["data"]["arms"]:
                fn = f"s{s}/sel210_{F}_{arm}.jsonl"
                hashes[fn] = write_jsonl(os.path.join(outdir, fn), build_sel210(D, s, F, arm))
    with open(os.path.join(outdir, "MANIFEST.sha256"), "w") as f:
        for k in sorted(hashes):
            f.write(f"{hashes[k]}  {k}\n")
    print(f"wrote {len(hashes)} files to {outdir}")


if __name__ == "__main__":
    main()
