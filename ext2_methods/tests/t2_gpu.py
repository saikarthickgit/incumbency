"""T2 (GPU) hard tests of the EXT2 training math, using the project's own functions.
 a) DPO: policy == reference at init (z == 0, loss == log 2); seq_logp padding invariance; worst-case micro-batch memory;
    a short overfit on 2 pairs must raise the chosen-minus-rejected margin.
 b) GRPO: num_return_sequences ordering (k // G); training-style recomputed log-probs equal the sampling distribution's
    log-probs; worst-case step memory (8 longest prompts x G=4 x 96 tokens)."""
import json, sys, math, glob
import torch, torch.nn.functional as Fn, yaml
ROOT = "/home/ubmdfl/sai_project/incumbency_offer"
sys.path.insert(0, ROOT + "/scripts"); sys.path.insert(0, ROOT + "/ext2_methods/scripts")
import train_dpo
from render import prompt_text
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import LoraConfig, get_peft_model
cfg = yaml.safe_load(open(ROOT + "/configs/sft_pilot.yaml")); tc = cfg["training"]; lc = tc["lora"]
tok = AutoTokenizer.from_pretrained(cfg["model"]["base"])
torch.manual_seed(0)
model = AutoModelForCausalLM.from_pretrained(cfg["model"]["base"], dtype=torch.bfloat16).cuda()
model.gradient_checkpointing_enable(); model.enable_input_require_grads()
model = get_peft_model(model, LoraConfig(r=lc["r"], lora_alpha=lc["alpha"], lora_dropout=lc["dropout"],
                                         target_modules=lc["target_modules"], task_type="CAUSAL_LM"))
R = []
def rep(name, ok, detail=""):
    R.append((name, ok)); print(("PASS " if ok else "FAIL ") + name, detail, flush=True)

recs = [json.loads(l) for l in open(ROOT + "/ext2_methods/data_dpo/s0/offer_unit_convert_A.jsonl")]
ex = train_dpo.build(tok, recs, tc["max_len"])
# a1: init equality
model.train()
mb = ex[:2]; seqs = [c for c, _, _ in mb] + [r for _, r, _ in mb]; pl = [p for _, _, p in mb] * 2
with torch.no_grad():
    with model.disable_adapter(): ref = train_dpo.seq_logp(model, tok, seqs, pl, torch)
    pol = train_dpo.seq_logp(model, tok, seqs, pl, torch)
z = 0.1 * ((pol[:2] - ref[:2]) - (pol[2:] - ref[2:]))
rep("DPO init: policy == reference (z == 0)", torch.allclose(z, torch.zeros_like(z), atol=1e-6), z.tolist())
rep("DPO init loss == log 2", abs(-Fn.logsigmoid(z).mean().item() - math.log(2)) < 1e-5)
# a2: padding invariance (score each sequence alone vs in a padded batch)
with torch.no_grad():
    lens = sorted(range(len(ex)), key=lambda i: len(ex[i][0]))
    pick = [ex[lens[0]], ex[lens[-1]]]
    s2 = [c for c, _, _ in pick]; p2 = [p for _, _, p in pick]
    batch = train_dpo.seq_logp(model, tok, s2, p2, torch)
    single = torch.stack([train_dpo.seq_logp(model, tok, [s], [p], torch)[0] for s, p in zip(s2, p2)])
rep("DPO seq_logp: padded batch == single", torch.allclose(batch, single, atol=0.15), (batch - single).abs().max().item())
# a3: worst-case memory: 2 longest pairs, forward ref + policy + backward
allex = []
for f in sorted(glob.glob(ROOT + "/ext2_methods/data_dpo/s*/*.jsonl"))[:9]:
    allex += train_dpo.build(tok, [json.loads(l) for l in open(f)], tc["max_len"])
worst = sorted(allex, key=lambda e: -max(len(e[0]), len(e[1])))[:2]
torch.cuda.reset_peak_memory_stats()
seqs = [c for c, _, _ in worst] + [r for _, r, _ in worst]; pl = [p for _, _, p in worst] * 2
with torch.no_grad(), model.disable_adapter(): ref = train_dpo.seq_logp(model, tok, seqs, pl, torch)
pol = train_dpo.seq_logp(model, tok, seqs, pl, torch)
(-Fn.logsigmoid(0.1 * ((pol[:2] - ref[:2]) - (pol[2:] - ref[2:]))).mean()).backward()
model.zero_grad(set_to_none=True)
pk = torch.cuda.max_memory_allocated() / 1e9
rep("DPO worst-case micro-batch peak < 12 GB", pk < 12, f"{pk:.2f} GB, max len {max(len(s) for s in seqs)}")
# a4: short overfit raises margin
opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=1e-4)
mb = ex[:2]; seqs = [c for c, _, _ in mb] + [r for _, r, _ in mb]; pl = [p for _, _, p in mb] * 2
with torch.no_grad(), model.disable_adapter(): ref = train_dpo.seq_logp(model, tok, seqs, pl, torch)
zs = []
for it in range(8):
    pol = train_dpo.seq_logp(model, tok, seqs, pl, torch)
    z = 0.1 * ((pol[:2] - ref[:2]) - (pol[2:] - ref[2:])); zs.append(z.mean().item())
    (-Fn.logsigmoid(z).mean()).backward(); opt.step(); opt.zero_grad(set_to_none=True)
rep("DPO 8 steps on 2 pairs: margin increases", zs[-1] > zs[0] + 0.05, [round(x, 3) for x in zs])
# reset adapter
del opt
model = model.unload() if hasattr(model, "unload") else model
model = get_peft_model(model, LoraConfig(r=lc["r"], lora_alpha=lc["alpha"], lora_dropout=lc["dropout"],
                                         target_modules=lc["target_modules"], task_type="CAUSAL_LM"))

# b) GRPO
tok.padding_side = "left"; end_id = tok.convert_tokens_to_ids("<|im_end|>"); G = 4
P = [json.loads(l) for l in open(ROOT + "/data/s0/offer_unit_convert_A.jsonl")]
b = [P[0], P[500], P[1000], P[1427]]
prompts = [prompt_text(tok, r["query"], r["available_tools"]) for r in b]
enc = tok(prompts, return_tensors="pt", padding=True).to("cuda")
model.eval()
with torch.no_grad():
    gen = model.generate(**enc, do_sample=True, temperature=1.0, top_p=1.0, max_new_tokens=96, num_return_sequences=G,
                         eos_token_id=end_id, pad_token_id=tok.pad_token_id, output_scores=True, return_dict_in_generate=True)
Pn = enc.input_ids.shape[1]
# b1 ordering: every sample's prompt part equals its group's prompt
rep("GRPO ordering: gen[k, :P] == enc[k // G]", all(torch.equal(gen.sequences[k, :Pn], enc.input_ids[k // G]) for k in range(len(b) * G)))
# b2 logp consistency (same truncation rule as train_grpo)
gen_lp, rec_lp, worst = [], [], 0.0
model.train()
for k in range(len(b) * G):
    comp = gen.sequences[k, Pn:].tolist()
    comp = comp[:comp.index(end_id) + 1] if end_id in comp else [t for t in comp if t != tok.pad_token_id]
    lp_g = sum(torch.log_softmax(gen.scores[t][k].float(), -1)[comp[t]].item() for t in range(len(comp)))
    pid = enc.input_ids[k // G][enc.attention_mask[k // G].bool()].tolist()
    inp = torch.tensor([pid + comp]).cuda()
    with torch.no_grad():
        lg = model(input_ids=inp).logits
    p = len(pid)
    lp_r = torch.log_softmax(lg[0, p - 1:p + len(comp) - 1].float(), -1).gather(-1, inp[0, p:p + len(comp)][:, None]).sum().item()
    gen_lp.append(lp_g); rec_lp.append(lp_r); worst = max(worst, abs(lp_g - lp_r) / max(len(comp), 1))
rep("GRPO recomputed log-prob == sampling log-prob (per-token |diff| < 0.05, bf16)", worst < 0.05, f"max per-token diff {worst:.4f}")
# b3 worst-case memory with the real script on the 8 longest prompts
import subprocess, os, tempfile
longest = sorted(P, key=lambda r: -len(prompt_text(tok, r["query"], r["available_tools"])))[:8]
del model; torch.cuda.empty_cache()
td = tempfile.mkdtemp(dir="/tmp/claude-1000/s/884049517637/scratchpad/ext2test")
fn = os.path.join(td, "longest.jsonl"); open(fn, "w").write("".join(json.dumps(r) + "\n" for r in longest))
code = ("import runpy,sys,torch;sys.argv=['train_grpo.py','--data','%s','--seed','0','--out','%s/grpo_mem','--max_steps','1'];"
        "\ntry:\n runpy.run_path('%s/ext2_methods/scripts/train_grpo.py',run_name='__main__')\nfinally:\n print('PEAK',torch.cuda.max_memory_allocated()/1e9)") % (fn, td, ROOT)
out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
pk = [l for l in out.stdout.splitlines() if l.startswith("PEAK")]
rep("GRPO worst-case step (8 longest prompts) runs, peak < 12 GB", out.returncode == 0 and pk and float(pk[0].split()[1]) < 12,
    (pk, out.stderr[-400:] if out.returncode else ""))
print("SUMMARY", sum(ok for _, ok in R), "/", len(R), "passed")
