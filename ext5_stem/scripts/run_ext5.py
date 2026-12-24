"""EXT5 driver: base + controls + offer/selected adapters (pilot and EXT1) score their stem-transfer items; then analyze_ext5.py.
Sequential, resumable (score_stem skips finished files), waits for >= 8 GB free GPU. Log ext5_stem/logs/ext5.log ending 'EXT5 EXIT'."""
import os, subprocess, sys, time
here = os.path.dirname(os.path.abspath(__file__)); E = os.path.abspath(os.path.join(here, "..")); ROOT = os.path.dirname(E)
PY = sys.executable; RES = os.path.join(E, "results"); LOGS = os.path.join(E, "logs")
LOG = open(os.path.join(LOGS, "ext5.log"), "a")
PILOT = ["nutrition_lookup", "unit_convert"]; EXT1 = ["crypto_price", "translate_text", "send_email", "transit_times"]


def log(m):
    l = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {m}"; print(l, flush=True); LOG.write(l + "\n"); LOG.flush()


def wait_gpu(need=8):
    import torch
    while torch.cuda.mem_get_info()[0] / 1e9 < need:
        log("waiting for GPU"); time.sleep(60)


jobs = [("base", None, PILOT + EXT1)]
for s in (0, 1, 2):
    jobs.append((f"control_s{s}", f"{ROOT}/runs/control_s{s}", PILOT))
    jobs.append((f"ext1_control_s{s}", f"{ROOT}/ext1/runs/families/control_s{s}", EXT1))
    for c in ("offer", "selected"):
        for a in ("A", "B"):
            jobs += [(f"{c}_{F}_{a}_s{s}", f"{ROOT}/runs/{c}_{F}_{a}_s{s}", [F]) for F in PILOT]
            jobs += [(f"ext1_{c}_{F}_{a}_s{s}", f"{ROOT}/ext1/runs/families/{c}_{F}_{a}_s{s}", [F]) for F in EXT1]
log(f"EXT5 START: {len(jobs)} scoring jobs"); fails = 0
for tag, ad, fams in jobs:
    wait_gpu(); t = time.time()
    args = [PY, "score_stem.py", "--tag", tag, "--out", RES, "--families"] + fams + (["--adapter", ad] if ad else [])
    with open(os.path.join(LOGS, f"score_{tag}.log"), "a") as f:
        rc = subprocess.run(args, cwd=here, stdout=f, stderr=subprocess.STDOUT).returncode
    log(f"score {tag}: rc={rc} {time.time() - t:.0f}s"); fails += rc != 0
if not fails:
    with open(os.path.join(LOGS, "analyze.log"), "a") as f:
        rc = subprocess.run([PY, "analyze_ext5.py"], cwd=here, stdout=f, stderr=subprocess.STDOUT).returncode
    log(f"analyze rc={rc}")
log(f"done, failures={fails}"); log("EXT5 EXIT")
