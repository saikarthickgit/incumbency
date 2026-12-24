"""Sequential, resumable driver for EXT2 (EXT2_PROTOCOL.md): DPO 27 runs -> analyze -> GRPO 27 runs -> analyze -> slot
scoring (offer + control models, every 3rd slot item) -> compare_methods. Same conventions as earlier drivers: >= 12 GB free GPU,
never deletes (incomplete run dirs renamed *.incomplete_<t>), stops at the first training failure.
Log: ext2_methods/logs/ext2.log, ends with 'EXT2 EXIT'."""
import os, subprocess, sys, time
import yaml

here = os.path.dirname(os.path.abspath(__file__))
E = os.path.abspath(os.path.join(here, ".."))
ROOT = os.path.abspath(os.path.join(E, ".."))
FROZEN = os.path.join(ROOT, "scripts")
EXT1S = os.path.join(ROOT, "ext1/scripts")
PY = sys.executable
CFG = os.path.join(ROOT, "configs/sft_pilot.yaml")
cp = yaml.safe_load(open(CFG))
LOGS = os.path.join(E, "logs"); os.makedirs(LOGS, exist_ok=True)
LOG = open(os.path.join(LOGS, "ext2.log"), "a")


def log(msg):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
    print(line, flush=True); LOG.write(line + "\n"); LOG.flush()


def wait_gpu(need_gb=12):
    import torch
    while True:
        free = torch.cuda.mem_get_info()[0] / 1e9
        if free >= need_gb:
            return
        log(f"GPU free {free:.1f} GB < {need_gb}; waiting"); time.sleep(60)


def sh(args, logname, cwd):
    with open(os.path.join(LOGS, logname), "a") as f:
        return subprocess.run(args, cwd=cwd, stdout=f, stderr=subprocess.STDOUT).returncode


def jobs():
    for s in cp["data"]["seeds"]:
        yield f"control_s{s}", s, "control"
        for c in ("offer", "selected"):
            for F in cp["data"]["target_families"]:
                for a in cp["data"]["arms"]:
                    yield f"{c}_{F}_{a}_s{s}", s, f"{c}_{F}_{a}"


fails, stop = 0, False
log("EXT2 START")
for method in ("dpo", "grpo"):
    runs, res = os.path.join(E, "runs", method), os.path.join(E, "results", f"eval_{method}")
    os.makedirs(runs, exist_ok=True); os.makedirs(res, exist_ok=True)
    for f in ("base.jsonl", "base.summary.json"):    # the pilot's frozen base evaluation (identical eval set and model)
        if not os.path.exists(os.path.join(res, f)):
            os.symlink(os.path.join(ROOT, "results/eval", f), os.path.join(res, f))
    for tag, s, fname in jobs():
        out = os.path.join(runs, tag)
        if not os.path.exists(os.path.join(out, "run_meta.json")):
            if os.path.exists(out):
                bad = f"{out}.incomplete_{int(time.time())}"; os.rename(out, bad); log(f"moved incomplete {out} -> {bad}")
            data = f"{E}/data_dpo/s{s}/{fname}.jsonl" if method == "dpo" else f"{ROOT}/data/s{s}/{fname}.jsonl"
            wait_gpu(); t = time.time()
            rc = sh([PY, f"train_{method}.py", "--data", data, "--seed", str(s), "--out", out], f"train_{method}_{tag}.log", here)
            log(f"train {method} {tag}: rc={rc} {time.time() - t:.0f}s")
            if rc != 0:
                fails += 1; stop = True; log(f"STOP: training failed for {method} {tag}"); break
        if not os.path.exists(os.path.join(res, tag + ".jsonl")):
            wait_gpu(); t = time.time()
            rc = sh([PY, "evaluate.py", "--tag", tag, "--out", res, "--adapter", out], f"eval_{method}_{tag}.log", FROZEN)
            log(f"eval {method} {tag}: rc={rc} {time.time() - t:.0f}s"); fails += rc != 0
    if stop:
        break
    rc = sh([PY, "analyze.py", "--res", res, "--out", os.path.join(E, "reports", f"RESULTS_{method}")], f"analyze_{method}.log", FROZEN)
    log(f"analyze {method} rc={rc}")
if not stop:
    slots = os.path.join(E, "results/slots")
    for method in ("dpo", "grpo"):
        runs = os.path.join(E, "runs", method)
        for s in cp["data"]["seeds"]:
            fs = [f"{ROOT}/data/s{s}/offer_{F}_{a}.jsonl" for F in cp["data"]["target_families"] for a in cp["data"]["arms"]]
            for tag, files in [(f"control_s{s}", fs)] + [(f"offer_{F}_{a}_s{s}", [f"{ROOT}/data/s{s}/offer_{F}_{a}.jsonl"])
                                                         for F in cp["data"]["target_families"] for a in cp["data"]["arms"]]:
                wait_gpu(); t = time.time()
                rc = sh([PY, "score_slots.py", "--tag", f"{method}_{tag}", "--out", slots, "--every", "3", "--adapter",
                         os.path.join(runs, tag), "--files"] + files, f"slots_{method}_{tag}.log", EXT1S)
                log(f"slots {method} {tag}: rc={rc} {time.time() - t:.0f}s"); fails += rc != 0
    rc = sh([PY, "compare_methods.py"], "compare_methods.log", here); log(f"compare_methods rc={rc}")
log(f"all jobs done, failures={fails}, stopped={stop}")
log("EXT2 EXIT")
