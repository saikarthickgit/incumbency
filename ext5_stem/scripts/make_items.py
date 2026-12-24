"""EXT5 stem-transfer items (no training). For each trained family F (pilot 2 + EXT1 4), take the frozen TIE eval items of the
other 5 families G (both twin orders), and rename G's two twins to <stem of F twin0>_<G suffix> and <stem of F twin1>_<G suffix>,
keeping position, query, distractors and gold arguments. Items whose tool list contains either original F twin are dropped.
Writes ext5_stem/data/items_<F>.jsonl + MANIFEST.sha256; refuses to overwrite."""
import json, os, sys, hashlib
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, "../.."))
sys.path.insert(0, os.path.join(root, "scripts"))
from catalog import FAM
OUT = os.path.join(root, "ext5_stem/data")
PILOT = ["nutrition_lookup", "unit_convert"]; EXT1 = ["crypto_price", "translate_text", "send_email", "transit_times"]
SRC = {**{F: os.path.join(root, "data/eval.jsonl") for F in PILOT}, **{F: os.path.join(root, "ext1/data_families/eval.jsonl") for F in EXT1}}
stem = lambda t: t.split("_", 1)[0]; suffix = lambda t: t.split("_", 1)[1]


def main():
    if os.path.exists(os.path.join(OUT, "MANIFEST.sha256")):
        sys.exit("refusing to overwrite " + OUT)
    tie = {G: [r for r in map(json.loads, open(SRC[G])) if r["kind"] == "TIE" and r["target_family"] == G] for G in SRC}
    hashes = {}
    for F in SRC:
        f0, f1 = FAM[F]["twins"]; out, dropped = [], 0
        for G in SRC:
            if G == F:
                continue
            g0, g1 = FAM[G]["twins"]
            n0, n1 = f"{stem(f0)}_{suffix(g0)}", f"{stem(f1)}_{suffix(g1)}"
            for r in tie[G]:
                if f0 in r["tools"] or f1 in r["tools"]:
                    dropped += 1; continue
                tools = [n0 if t == g0 else n1 if t == g1 else t for t in r["tools"]]
                assert tools.count(n0) == 1 and tools.count(n1) == 1 and len(set(tools)) == 6
                out.append(dict(eval_id=f"{F}~{r['eval_id']}", kind="TIE", trained_family=F, host_family=G, query_family=G,
                                query=r["query"], gold_args=r["gold_args"], tools=tools, twin_order=r["twin_order"],
                                new_twin0=n0, new_twin1=n1, orig_twin0=g0, orig_twin1=g1))
        p = os.path.join(OUT, f"items_{F}.jsonl")
        with open(p, "w") as f:
            f.writelines(json.dumps(x) + "\n" for x in out)
        hashes[os.path.basename(p)] = hashlib.sha256(open(p, "rb").read()).hexdigest()
        print(F, len(out), "items, dropped", dropped)
    with open(os.path.join(OUT, "MANIFEST.sha256"), "w") as f:
        f.writelines(f"{h}  {k}\n" for k, h in sorted(hashes.items()))


if __name__ == "__main__":
    main()
