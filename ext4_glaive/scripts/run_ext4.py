"""Sequential EXT4 driver: base eval, 3 controls (eval on all 640), 48 treated runs (eval on own cluster's 160).
Stops at the first failure. Never deletes; an incomplete run dir is renamed. Log: logs/ext4.log, ends with 'EXT4 EXIT'."""
import os, subprocess, sys, time
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, ".."))
PY, CFG = sys.executable, os.path.join(root, "configs/sft_ext4.yaml")
RUNS, RES, LOGS = (os.path.join(root, d) for d in ("runs", "results/eval", "logs"))
for d in (RUNS, RES, LOGS):
    os.makedirs(d, exist_ok=True)
LOG = open(os.path.join(LOGS, "ext4.log"), "a")
SEEDS, TARGETS, ARMS = [0, 1, 2], ["calculate_discount", "generate_invoice", "search_books", "search_movies"], ["A", "B"]


def log(m):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {m}"
    print(line, flush=True); LOG.write(line + "\n"); LOG.flush()


def wait_gpu(need=12):
    import torch
    while (free := torch.cuda.mem_get_info()[0] / 1e9) < need:
        log(f"GPU free {free:.1f} GB < {need}; waiting"); time.sleep(60)


def sh(args, lf):
    with open(lf, "a") as f:
        return subprocess.run([PY, "ext4_call.py"] + args, cwd=here, stdout=f, stderr=subprocess.STDOUT).returncode


def evaluate(tag, data, adapter=None):
    if os.path.exists(os.path.join(RES, tag + ".jsonl")):
        return True
    wait_gpu(); t = time.time()
    rc = sh(["evaluate", "--config", CFG, "--data", data, "--tag", tag, "--out", RES]
            + (["--adapter", adapter] if adapter else []), os.path.join(LOGS, f"eval_{tag}.log"))
    log(f"eval {tag}: rc={rc} {time.time() - t:.0f}s"); return rc == 0


def train(tag, data, seed):
    out = os.path.join(RUNS, tag)
    if os.path.exists(os.path.join(out, "run_meta.json")):
        return out
    if os.path.exists(out):
        bad = f"{out}.incomplete_{int(time.time())}"; os.rename(out, bad); log(f"moved {out} -> {bad}")
    wait_gpu(); t = time.time()
    rc = sh(["train_sft", "--config", CFG, "--data", data, "--seed", str(seed), "--out", out], os.path.join(LOGS, f"train_{tag}.log"))
    log(f"train {tag}: rc={rc} {time.time() - t:.0f}s"); return out if rc == 0 else None


D = os.path.join(root, "data")
jobs = [(f"control_s{s}", f"{D}/s{s}/control.jsonl", s, f"{D}/eval.jsonl") for s in SEEDS]
jobs += [(f"{c}_{F}_{a}_s{s}", f"{D}/s{s}/{c}_{F}_{a}.jsonl", s, f"{D}/eval_{F}.jsonl")
         for s in SEEDS for F in TARGETS for a in ARMS for c in ("offer", "selected")]
log(f"EXT4 START: {len(jobs)} runs + base eval")
ok = evaluate("base", f"{D}/eval.jsonl")
for tag, data, s, ev in jobs if ok else []:
    out = train(tag, data, s)
    if out is None or not evaluate(tag, ev, out):
        ok = False; log(f"STOP at {tag}"); break
log(f"all done ok={ok}")
log("EXT4 EXIT")
