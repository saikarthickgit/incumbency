"""Sequential, resumable driver for the frozen pilot (27 training runs + base eval), then analysis.
Never deletes: an incomplete run directory is renamed to <dir>.incomplete_<time> before retraining.
Log: logs/pilot.log. Ends with the line 'PILOT EXIT'.
"""
import json, os, subprocess, sys, time
import yaml

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, ".."))
cfg = yaml.safe_load(open(os.path.join(root, "configs/sft_pilot.yaml")))
PY = sys.executable
RUNS, RES, LOGS = (os.path.join(root, d) for d in ("runs", "results/eval", "logs"))
for d in (RUNS, RES, LOGS):
    os.makedirs(d, exist_ok=True)
LOG = open(os.path.join(LOGS, "pilot.log"), "a")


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


def sh(args, logfile):
    with open(logfile, "a") as f:
        return subprocess.run(args, cwd=here, stdout=f, stderr=subprocess.STDOUT).returncode


def evaluate(tag, adapter=None):
    if os.path.exists(os.path.join(RES, tag + ".jsonl")):
        return True
    wait_gpu()
    t = time.time()
    args = [PY, "evaluate.py", "--tag", tag, "--out", RES] + (["--adapter", adapter] if adapter else [])
    rc = sh(args, os.path.join(LOGS, f"eval_{tag}.log"))
    log(f"eval {tag}: rc={rc} {time.time() - t:.0f}s")
    return rc == 0


def train(tag, data, seed):
    out = os.path.join(RUNS, tag)
    if os.path.exists(os.path.join(out, "run_meta.json")):
        return out
    if os.path.exists(out):
        bad = f"{out}.incomplete_{int(time.time())}"
        os.rename(out, bad); log(f"moved incomplete {out} -> {bad}")
    wait_gpu()
    t = time.time()
    rc = sh([PY, "train_sft.py", "--data", data, "--seed", str(seed), "--out", out], os.path.join(LOGS, f"train_{tag}.log"))
    log(f"train {tag}: rc={rc} {time.time() - t:.0f}s")
    return out if rc == 0 else None


jobs = []
for s in cfg["data"]["seeds"]:
    jobs.append((f"control_s{s}", f"{root}/data/s{s}/control.jsonl", s))
    for c in ("offer", "selected"):
        for F in cfg["data"]["target_families"]:
            for a in cfg["data"]["arms"]:
                jobs.append((f"{c}_{F}_{a}_s{s}", f"{root}/data/s{s}/{c}_{F}_{a}.jsonl", s))

log(f"PILOT START: {len(jobs)} runs + base eval")
ok = evaluate("base")
fails = 0 if ok else 1
for tag, data, s in jobs:
    out = train(tag, data, s)
    if out is None:
        fails += 1
        log(f"STOP: training failed for {tag}; not continuing (Deviation 1)")
        break
    fails += not evaluate(tag, out)
log(f"all jobs done, failures={fails}")
if fails == 0:
    rc = sh([PY, "analyze.py"], os.path.join(LOGS, "analyze.log"))
    log(f"analyze rc={rc}")
log("PILOT EXIT")
