"""EXT1 50%-correct arm ("mix"), preregistered as a conditional follow-up in EXPERIMENT_PROTOCOL.md §11 point 4.

Built from the FROZEN pilot Design (scripts/generate_data.py, configs/sft_pilot.yaml) without changing it:
  * background: identical to the pilot (same 1,008 items, same seed permutation, same positions);
  * slot (420 items): for j in a fixed subset S of 210 slot indices (random.Random(1000 + seed).sample(range(420), 210)),
    item j is the pilot `selected` slot item j (F query, familiar twin offered AND the label); for every other j it is the
    pilot `offer` slot item j (background query, familiar twin offered as a distractor, never the label).
  => familiar offered 420, familiar selected 210, challenger never offered. Same seed, same arms (A/B name swap).
The run is compared with the PILOT's same-seed control (data/s{s}/control.jsonl), which is not regenerated.
Writes ext1/data_mix/s{s}/mix_{F}_{arm}.jsonl and ext1/data_mix/MANIFEST.sha256. CPU only; deterministic; refuses to overwrite.
"""
import json, os, random, sys, hashlib
import yaml

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))
from generate_data import Design, PLACEHOLDER, write_jsonl   # frozen

N_SEL = 210


def subset(seed, n_slot):
    return set(random.Random(1000 + seed).sample(range(n_slot), N_SEL))


def build_mix(D, seed, F, arm):
    off = D.build(seed, "offer", F, arm)
    sel = D.build(seed, "selected", F, arm)
    S = subset(seed, D.n_slot)
    out = []
    for o, s in zip(off, sel):
        assert o["position"] == s["position"] and o["part"] == s["part"]
        if o["part"] == "background":
            assert o["prompt_id"] == s["prompt_id"] and o["query"] == s["query"] and o["available_tools"] == s["available_tools"]
            rec = dict(o)
        else:
            j = int(o["prompt_id"].rsplit("-", 1)[1]) - D.n_bg          # slot index (items = background + slot)
            assert int(s["prompt_id"].rsplit("-", 1)[1]) - D.n_bg == j
            rec = dict(s if j in S else o)
            rec["mix_source"] = "selected" if j in S else "offer"
        rec["condition"] = "mix"
        out.append(rec)
    return out


def main():
    cfg = yaml.safe_load(open(os.path.join(root, "configs/sft_pilot.yaml")))
    D = Design(cfg)
    outdir = os.path.join(root, "ext1/data_mix")
    if os.path.exists(os.path.join(outdir, "MANIFEST.sha256")):
        sys.exit("refusing to overwrite ext1/data_mix")
    hashes = {}
    for s in cfg["data"]["seeds"]:
        os.makedirs(os.path.join(outdir, f"s{s}"), exist_ok=True)
        for F in D.targets:
            for arm in cfg["data"]["arms"]:
                fn = f"s{s}/mix_{F}_{arm}.jsonl"
                hashes[fn] = write_jsonl(os.path.join(outdir, fn), build_mix(D, s, F, arm))
    with open(os.path.join(outdir, "MANIFEST.sha256"), "w") as f:
        for k in sorted(hashes):
            f.write(f"{hashes[k]}  {k}\n")
    print(f"wrote {len(hashes)} files to {outdir}")


if __name__ == "__main__":
    main()
