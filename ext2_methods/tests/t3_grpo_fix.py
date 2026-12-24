"""T3: same log-prob consistency test as T2-b2, with the inherited defaults vs with top_k=0, repetition_penalty=1.0.
Also: how often the inherited settings change the sampled distribution at the tool-name position on offer slot prompts."""
import json, sys, torch, yaml
ROOT = "/home/ubmdfl/sai_project/incumbency_offer"; sys.path.insert(0, ROOT + "/scripts")
from render import prompt_text, SCORE_PREFIX
from transformers import AutoTokenizer, AutoModelForCausalLM
cfg = yaml.safe_load(open(ROOT + "/configs/sft_pilot.yaml"))
tok = AutoTokenizer.from_pretrained(cfg["model"]["base"]); tok.padding_side = "left"
model = AutoModelForCausalLM.from_pretrained(cfg["model"]["base"], dtype=torch.bfloat16).cuda().eval()
end_id = tok.convert_tokens_to_ids("<|im_end|>"); G = 4
P = [json.loads(l) for l in open(ROOT + "/data/s0/offer_unit_convert_A.jsonl")]
b = [P[0], P[500], P[1000], P[1427]]
enc = tok([prompt_text(tok, r["query"], r["available_tools"]) for r in b], return_tensors="pt", padding=True).to("cuda")
Pn = enc.input_ids.shape[1]
for label, extra in (("inherited (top_k 20, rep 1.1)", {}), ("fixed (top_k 0, rep 1.0)", dict(top_k=0, repetition_penalty=1.0))):
    torch.manual_seed(1)
    with torch.no_grad():
        gen = model.generate(**enc, do_sample=True, temperature=1.0, top_p=1.0, max_new_tokens=96, num_return_sequences=G,
                             eos_token_id=end_id, pad_token_id=tok.pad_token_id, output_scores=True, return_dict_in_generate=True, **extra)
    worst = 0.0; diffs = []
    for k in range(len(b) * G):
        comp = gen.sequences[k, Pn:].tolist()
        comp = comp[:comp.index(end_id) + 1] if end_id in comp else [t for t in comp if t != tok.pad_token_id]
        lp_g = torch.tensor([torch.log_softmax(gen.scores[t][k].float(), -1)[comp[t]].item() for t in range(len(comp))])
        pid = enc.input_ids[k // G][enc.attention_mask[k // G].bool()].tolist()
        inp = torch.tensor([pid + comp]).cuda(); p = len(pid)
        with torch.no_grad():
            lg = model(input_ids=inp).logits
        lp_r = torch.log_softmax(lg[0, p - 1:p + len(comp) - 1].float(), -1).gather(-1, inp[0, p:][:, None])[:, 0].cpu()
        worst = max(worst, (lp_g - lp_r).abs().max().item()); diffs += (lp_g - lp_r).abs().tolist()
    import statistics as S; print(f"{label}: max per-token diff {worst:.4f}, mean {S.mean(diffs):.4f}, share >0.1 {sum(d>0.1 for d in diffs)/len(diffs):.3f}, n={len(diffs)}")
# effect on the familiar twin at the first name token, on the first 60 offer slot prompts
slot = [r for r in P if r["familiar_offered"] and not r["familiar_selected"]][:60]
outside = 0; mass_pol = []; mass_inh = []
for r in slot:
    ids = tok(prompt_text(tok, r["query"], r["available_tools"]) + SCORE_PREFIX + ' "').input_ids
    tw = tok(prompt_text(tok, r["query"], r["available_tools"]) + SCORE_PREFIX + ' "' + r["familiar_tool"]).input_ids[len(ids)]
    with torch.no_grad():
        lg = model(input_ids=torch.tensor([ids]).cuda()).logits[0, -1].float()
    pol = torch.softmax(lg, -1)
    # inherited processors: repetition penalty over all previous ids, then top_k 20
    l2 = lg.clone(); seen = torch.tensor(sorted(set(ids))).cuda()
    v = l2[seen]; l2[seen] = torch.where(v > 0, v / 1.1, v * 1.1)
    kth = torch.topk(l2, 20).values[-1]; l2[l2 < kth] = -float("inf")
    inh = torch.softmax(l2, -1)
    outside += int(inh[tw] == 0); mass_pol.append(pol[tw].item()); mass_inh.append(inh[tw].item())
import statistics as st
print(f"twin first-token: outside top-20 on {outside}/{len(slot)} slot prompts; median P policy {st.median(mass_pol):.2e} vs inherited sampler {st.median(mass_inh):.2e}")
