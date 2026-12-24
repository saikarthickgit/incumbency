"""Sequential, resumable driver for the sel210 arm (ext1/SEL210_PROTOCOL.md): 12 runs, pilot config, pilot eval set, then
analyze_sel210.py. Same conventions as run_ext1.py (>= 12 GB free GPU, never deletes, stops at the first training failure).
Log: ext1/logs/sel210.log, ends with 'SEL210 EXIT'."""
import os, subprocess, sys, time
import yaml

here = os.path.dirname(os.path.abspath(__file__))
E = os.path.abspath(os.path.join(here, ".."))
ROOT = os.path.abspath(os.path.join(E, ".."))
FROZEN = os.path.join(ROOT, "scripts")
PY = sys.executable
CFG = os.path.join(ROOT, "configs/sft_pilot.yaml")
cp = yaml.safe_load(open(CFG))
RUNS, LOGS, RES = os.path.join(E, "runs"), os.path.join(E, "logs"), os.path.join(E, "results/eval_sel210")
for d in (RUNS, LOGS, RES):
    os.makedirs(d, exist_ok=True)
LOG = open(os.path.join(LOGS, "sel210.log"), "a")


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


fails, stop = 0, False
log("SEL210 START")
for s in cp["data"]["seeds"]:
    for F in cp["data"]["target_families"]:
        for a in cp["data"]["arms"]:
            tag = f"sel210_{F}_{a}_s{s}"
            out = os.path.join(RUNS, tag)
            if not os.path.exists(os.path.join(out, "run_meta.json")):
                if os.path.exists(out):
                    bad = f"{out}.incomplete_{int(time.time())}"; os.rename(out, bad); log(f"moved incomplete {out} -> {bad}")
                wait_gpu(); t = time.time()
                rc = sh([PY, "train_sft.py", "--config", CFG, "--data", f"{E}/data_sel210/s{s}/sel210_{F}_{a}.jsonl",
                         "--seed", str(s), "--out", out], f"train_{tag}.log", FROZEN)
                log(f"train {tag}: rc={rc} {time.time() - t:.0f}s")
                if rc != 0:
                    fails += 1; stop = True; log(f"STOP: training failed for {tag}"); break
            if not os.path.exists(os.path.join(RES, tag + ".jsonl")):
                wait_gpu(); t = time.time()
                rc = sh([PY, "evaluate.py", "--config", CFG, "--data", f"{ROOT}/data/eval.jsonl", "--tag", tag, "--out", RES,
                         "--adapter", out], f"eval_{tag}.log", FROZEN)
                log(f"eval {tag}: rc={rc} {time.time() - t:.0f}s"); fails += rc != 0
        if stop: break
    if stop: break
if not stop and fails == 0:
    rc = sh([PY, "analyze_sel210.py"], "analyze_sel210.log", here); log(f"analyze_sel210 rc={rc}")
log(f"all jobs done, failures={fails}, stopped={stop}")
log("SEL210 EXIT")
