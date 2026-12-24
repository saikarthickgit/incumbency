"""Sequential, resumable EXT6 driver. Log logs/ext6.log ends 'EXT6 EXIT'."""
import os, shutil, subprocess, sys, time
h = os.path.dirname(os.path.abspath(__file__)); X = os.path.dirname(h); R = os.path.dirname(X); PY = sys.executable
RUNS = "/dev/shm/ext6_runs"; CFG = f"{R}/ext1/configs/sft_ext_families.yaml"; LOG = open(f"{X}/logs/ext6.log", "a")
def log(m): LOG.write(time.strftime("%F %T ") + m + "\n"); LOG.flush()
def wait():
    n = 0
    while True:   # nvidia-smi is broken here; query in a child so the driver holds no GPU memory
        q = subprocess.run([PY, "-c", "import torch;print(torch.cuda.mem_get_info()[0]/1e9)"], capture_output=True, text=True).stdout.strip()
        if q and float(q) >= 12: return
        if n % 10 == 0: log(f"waiting for GPU: free {q} GB < 12")
        n += 1; time.sleep(60)
def sh(a, name, cwd):
    wait(); t = time.time()
    with open(f"{X}/logs/{name}.log", "a") as f: rc = subprocess.run([PY] + a, cwd=cwd, stdout=f, stderr=subprocess.STDOUT).returncode
    log(f"{name}: rc={rc} {time.time()-t:.0f}s")
    if rc: log("STOP on failure"); log("EXT6 EXIT 1"); sys.exit(1)
log("EXT6 START")
for s in range(3):
    for F in ("crypto_price", "translate_text", "send_email", "transit_times"):
        for a in "AB":
            tag = f"offer_{F}_{a}_s{s}"; out = f"{RUNS}/{tag}"; data = f"{R}/ext1/data_families/s{s}/offer_{F}_{a}.jsonl"
            ev = f"{X}/results/eval/{tag}.jsonl"; meta = f"{X}/results/meta/{tag}"
            need_slots = not any(f.startswith(tag + "__") for f in (os.listdir(f"{X}/results/slots") if os.path.isdir(f"{X}/results/slots") else []))
            if os.path.exists(ev) and not need_slots: continue
            if not os.path.exists(f"{out}/run_meta.json"):
                if os.path.exists(out): os.rename(out, f"{out}.incomplete_{int(time.time())}")
                sh([f"{h}/train_nopush.py", "--config", CFG, "--data", data, "--seed", str(s), "--out", out], f"train_{tag}", h)
            os.makedirs(meta, exist_ok=True)
            for f in ("run_meta.json", "train_log.jsonl"): shutil.copy(f"{out}/{f}", meta)
            if not os.path.exists(ev):
                sh(["evaluate.py", "--config", CFG, "--data", f"{R}/ext1/data_families/eval_{F}.jsonl", "--adapter", out, "--tag", tag, "--out", f"{X}/results/eval", "--no_gen"], f"eval_{tag}", f"{R}/scripts")
            if need_slots:
                sh(["score_slots.py", "--config", CFG, "--files", data, "--adapter", out, "--tag", tag, "--every", "3", "--out", f"{X}/results/slots"], f"slots_{tag}", f"{R}/ext1/scripts")
rc = subprocess.run([PY, f"{h}/analyze_ext6.py"], stdout=open(f"{X}/logs/analyze.log", "w"), stderr=subprocess.STDOUT).returncode
log(f"analyze rc={rc}"); log(f"EXT6 EXIT {rc}")
