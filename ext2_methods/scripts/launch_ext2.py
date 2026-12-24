"""Starts the frozen run_ext2.py once EXT6 is no longer running (one GPU job at a time). First a 4-step GRPO smoke test of the sampler fix.
While it runs, copies run_meta / train_log / gzipped rollouts from the RAM disk to results/meta. Resumable: rerun this file."""
import glob, gzip, json, os, shutil, subprocess, sys, time
h = os.path.dirname(os.path.abspath(__file__)); E = os.path.dirname(h); R = os.path.dirname(E); PY = sys.executable
os.makedirs(f"{E}/logs", exist_ok=True); LOG = open(f"{E}/logs/launch.log", "a")
def log(m): LOG.write(time.strftime("%F %T ") + m + "\n"); LOG.flush()
def ext6_running():
    for p in glob.glob("/proc/[0-9]*/cmdline"):
        try: a = open(p, "rb").read().split(b"\0")
        except OSError: continue
        if any(x.endswith(b"run_ext6.py") for x in a): return True
    return False
def free_gb():
    q = subprocess.run([PY, "-c", "import torch;print(torch.cuda.mem_get_info()[0]/1e9)"], capture_output=True, text=True).stdout.strip()
    return float(q) if q else 0.0
def save():
    for d in glob.glob("/dev/shm/ext2_runs/*/*/run_meta.json"):
        d = os.path.dirname(d); m, t = d.split("/")[-2:]; o = f"{E}/results/meta/{m}_{t}"
        if ".incomplete_" in t or os.path.exists(f"{o}/run_meta.json"): continue
        os.makedirs(o, exist_ok=True); shutil.copy(f"{d}/train_log.jsonl", o)
        if os.path.exists(f"{d}/rollouts.jsonl"):
            with open(f"{d}/rollouts.jsonl", "rb") as f, gzip.open(f"{o}/rollouts.jsonl.gz", "wb") as g: shutil.copyfileobj(f, g)
        shutil.copy(f"{d}/run_meta.json", o)      # last, so its presence means complete
log("LAUNCH waiting for EXT6"); os.makedirs("/dev/shm/ext2_runs", exist_ok=True)
while ext6_running(): time.sleep(60)
while free_gb() < 12: time.sleep(60)
while shutil.disk_usage(E).free < 45e6: log("disk free < 45 MB; waiting"); time.sleep(600)
smoke = "/dev/shm/ext2_smoke_grpo"
if not os.path.exists(f"{smoke}/run_meta.json"):
    if os.path.exists(smoke): os.rename(smoke, f"{smoke}.incomplete_{int(time.time())}")
    rc = subprocess.run([PY, "train_grpo.py", "--data", f"{R}/data/s0/offer_unit_convert_A.jsonl", "--seed", "0", "--out", smoke, "--max_steps", "4"],
                        cwd=h, stdout=open(f"{E}/logs/smoke_grpo.log", "a"), stderr=subprocess.STDOUT).returncode
    log(f"grpo smoke rc={rc}")
    if rc: log("LAUNCH EXIT 1"); sys.exit(1)
p = subprocess.Popen([PY, f"{h}/run_ext2.py"], cwd=h, stdout=open(f"{E}/logs/driver.out", "a"), stderr=subprocess.STDOUT)
log(f"run_ext2.py pid {p.pid}")
while p.poll() is None:
    save(); time.sleep(60)
save(); log(f"LAUNCH EXIT {p.returncode}"); sys.exit(p.returncode)
