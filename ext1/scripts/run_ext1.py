"""Sequential, resumable driver for EXT1 (EXT1_PROTOCOL.md). Same conventions as the frozen scripts/run_pilot.py:
waits for >= 12 GB free GPU memory, never deletes (incomplete run dirs are renamed *.incomplete_<t>), stops at the first
training failure. Log: ext1/logs/ext1.log, ends with 'EXT1 EXIT'.
Stages: S0 base slot scoring (pre-treatment covariate) -> S1 50% arm (12 runs) -> S2 four new families (base eval + 51 runs)
        -> S3 trained-model slot scoring -> analyses.
"""
import os, subprocess, sys, time
import yaml

here = os.path.dirname(os.path.abspath(__file__))
E = os.path.abspath(os.path.join(here, ".."))          # ext1/
ROOT = os.path.abspath(os.path.join(E, ".."))
FROZEN = os.path.join(ROOT, "scripts")
PY = sys.executable
CFG_P = os.path.join(ROOT, "configs/sft_pilot.yaml")
CFG_F = os.path.join(E, "configs/sft_ext_families.yaml")
cp, cf = yaml.safe_load(open(CFG_P)), yaml.safe_load(open(CFG_F))
RUNS, LOGS, SLOTS = os.path.join(E, "runs"), os.path.join(E, "logs"), os.path.join(E, "results/slots")
RES_M, RES_F = os.path.join(E, "results/eval_mix"), os.path.join(E, "results/eval_families")
for d in (RUNS, LOGS, SLOTS, RES_M, RES_F):
    os.makedirs(d, exist_ok=True)
LOG = open(os.path.join(LOGS, "ext1.log"), "a")


def log(msg):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
    print(line, flush=True); LOG.write(line + "\n"); LOG.flush()


def wait_gpu(need_gb=12):
    import torch
    while True:
        free = torch.cuda.mem_get_info()[0] / 1e9
        if free >= need_gb:
            return free
        log(f"GPU free {free:.1f} GB < {need_gb}; waiting")
        time.sleep(60)


def sh(args, logname, cwd):
    with open(os.path.join(LOGS, logname), "a") as f:
        return subprocess.run(args, cwd=cwd, stdout=f, stderr=subprocess.STDOUT).returncode


def evaluate(tag, cfg, data, res, adapter=None):
    if os.path.exists(os.path.join(res, tag + ".jsonl")):
        return True
    wait_gpu(); t = time.time()
    args = [PY, "evaluate.py", "--config", cfg, "--data", data, "--tag", tag, "--out", res] + (["--adapter", adapter] if adapter else [])
    rc = sh(args, f"eval_{tag}.log", FROZEN)
    log(f"eval {tag}: rc={rc} {time.time() - t:.0f}s")
    return rc == 0


def train(tag, cfg, data, seed, runs_dir=RUNS):
    out = os.path.join(runs_dir, tag)
    if os.path.exists(os.path.join(out, "run_meta.json")):
        return out
    if os.path.exists(out):
        bad = f"{out}.incomplete_{int(time.time())}"
        os.rename(out, bad); log(f"moved incomplete {out} -> {bad}")
    wait_gpu(); t = time.time()
    rc = sh([PY, "train_sft.py", "--config", cfg, "--data", data, "--seed", str(seed), "--out", out], f"train_{tag}.log", FROZEN)
    log(f"train {tag}: rc={rc} {time.time() - t:.0f}s")
    return out if rc == 0 else None


def score(tag, files, every, adapter=None):
    wait_gpu(); t = time.time()
    args = [PY, "score_slots.py", "--tag", tag, "--out", SLOTS, "--every", str(every), "--files"] + files + \
           (["--adapter", adapter] if adapter else [])
    rc = sh(args, f"slots_{tag}.log", here)
    log(f"slots {tag} ({len(files)} files, every {every}): rc={rc} {time.time() - t:.0f}s")
    return rc == 0


def pfile(s, F, a):
    return f"{ROOT}/data/s{s}/offer_{F}_{a}.jsonl"


def ffile(s, F, a):
    return f"{E}/data_families/s{s}/offer_{F}_{a}.jsonl"


fails = 0
log("EXT1 START")
# ---------------------------------------------------------------- S0 base slot scoring (all 420 slot items per offer file)
files = [pfile(s, F, a) for s in cp["data"]["seeds"] for F in cp["data"]["target_families"] for a in cp["data"]["arms"]] + \
        [ffile(s, F, a) for s in cf["data"]["seeds"] for F in cf["data"]["target_families"] for a in cf["data"]["arms"]]
fails += not score("base", files, 1)
# ---------------------------------------------------------------- S1 50% arm (pilot config, pilot eval set, pilot controls)
stop = False
for s in cp["data"]["seeds"]:
    for F in cp["data"]["target_families"]:
        for a in cp["data"]["arms"]:
            tag = f"mix_{F}_{a}_s{s}"
            out = train(tag, CFG_P, f"{E}/data_mix/s{s}/mix_{F}_{a}.jsonl", s)
            if out is None:
                fails += 1; stop = True; log(f"STOP: training failed for {tag}"); break
            fails += not evaluate(tag, CFG_P, f"{ROOT}/data/eval.jsonl", RES_M, out)
        if stop: break
    if stop: break
if not stop:
    rc = sh([PY, "analyze_mix.py"], "analyze_mix.log", here); log(f"analyze_mix rc={rc}")
# ---------------------------------------------------------------- S2 four new families
if not stop:
    fails += not evaluate("base", CFG_F, f"{E}/data_families/eval.jsonl", RES_F)
    for s in cf["data"]["seeds"]:
        jobs = [(f"control_s{s}", f"{E}/data_families/s{s}/control.jsonl", f"{E}/data_families/eval.jsonl")]
        for c in ("offer", "selected"):
            for F in cf["data"]["target_families"]:
                for a in cf["data"]["arms"]:
                    jobs.append((f"{c}_{F}_{a}_s{s}", f"{E}/data_families/s{s}/{c}_{F}_{a}.jsonl", f"{E}/data_families/eval_{F}.jsonl"))
        for tag, data, ev in jobs:
            out = train(tag, CFG_F, data, s, os.path.join(RUNS, "families"))
            if out is None:
                fails += 1; stop = True; log(f"STOP: training failed for {tag}"); break
            fails += not evaluate(tag, CFG_F, ev, RES_F, out)
        if stop: break
    if not stop:
        rc = sh([PY, "analyze_families.py"], "analyze_families.log", here); log(f"analyze_families rc={rc}")
# ---------------------------------------------------------------- S3 trained-model slot scoring (every 3rd slot item)
if not stop:
    for s in cp["data"]["seeds"]:
        fs = [pfile(s, F, a) for F in cp["data"]["target_families"] for a in cp["data"]["arms"]]
        fails += not score(f"control_s{s}", fs, 3, f"{ROOT}/runs/control_s{s}")
        for F in cp["data"]["target_families"]:
            for a in cp["data"]["arms"]:
                fails += not score(f"offer_{F}_{a}_s{s}", [pfile(s, F, a)], 3, f"{ROOT}/runs/offer_{F}_{a}_s{s}")
    for s in cf["data"]["seeds"]:
        fs = [ffile(s, F, a) for F in cf["data"]["target_families"] for a in cf["data"]["arms"]]
        fails += not score(f"control_s{s}", fs, 3, f"{RUNS}/families/control_s{s}")
        for F in cf["data"]["target_families"]:
            for a in cf["data"]["arms"]:
                fails += not score(f"offer_{F}_{a}_s{s}", [ffile(s, F, a)], 3, f"{RUNS}/families/offer_{F}_{a}_s{s}")
    rc = sh([PY, "analyze_slots.py"], "analyze_slots.log", here); log(f"analyze_slots rc={rc}")
log(f"all jobs done, failures={fails}, stopped={stop}")
log("EXT1 EXIT")
