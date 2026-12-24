"""EXT2: DPO preference files built from the FROZEN pilot SFT files (no new prompts, no new labels).
For every record: chosen = the record's target tool call (as in SFT); rejected = the SAME call (same arguments) with the name of
another catalog tool, picked by random.Random(f"dpo-{seed}-{position}").choice over the non-gold catalog POSITIONS.
Because every condition of a seed shares positions and catalog layouts (only the slot tool's name differs between offer and
control), the rejected POSITION is identical across conditions; in offer files it is the familiar twin whenever that position
is the slot. Writes ext2_methods/data_dpo/s{s}/<same file names>.jsonl + MANIFEST.sha256; refuses to overwrite."""
import glob, hashlib, json, os, random, sys

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "../.."))
OUT = os.path.join(root, "ext2_methods/data_dpo")


def rejected_index(seed, position, tools, gold):
    cand = [i for i, n in enumerate(tools) if n != gold]
    return random.Random(f"dpo-{seed}-{position}").choice(cand)


def main():
    if os.path.exists(os.path.join(OUT, "MANIFEST.sha256")):
        sys.exit("refusing to overwrite " + OUT)
    hashes = {}
    for src in sorted(glob.glob(os.path.join(root, "data/s*/*.jsonl"))):
        rel = os.path.relpath(src, os.path.join(root, "data"))
        dst = os.path.join(OUT, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, "w") as f:
            for l in open(src):
                r = json.loads(l)
                i = rejected_index(r["random_seed"], r["position"], r["available_tools"], r["target_tool"])
                r["rejected_index"] = i
                r["rejected_tool"] = r["available_tools"][i]
                r["familiar_rejected"] = r["familiar_tool"] is not None and r["rejected_tool"] == r["familiar_tool"]
                f.write(json.dumps(r) + "\n")
        hashes[rel] = hashlib.sha256(open(dst, "rb").read()).hexdigest()
    with open(os.path.join(OUT, "MANIFEST.sha256"), "w") as f:
        for k in sorted(hashes):
            f.write(f"{hashes[k]}  {k}\n")
    print(f"wrote {len(hashes)} files to {OUT}")


if __name__ == "__main__":
    main()
