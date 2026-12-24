# EXT2_PROTOCOL: does offer-only exposure create avoidance under DPO and GRPO as it does under SFT?
Status: **FROZEN 2026-12-13, before any EXT2 experimental run. Awaiting user approval to launch.**
- Only smoke tests have run: 6 steps per trainer, scratchpad outputs, used to measure time per step.
- The user's sequence: 4 families, then the 50% arm, then the twin's background probability, then DPO and GRPO "only after these".
- All new work is in `ext2_methods/`. Frozen pilot and EXT1 files are imported, never edited. Hashes: ext2_methods/FREEZE.sha256.

**Novelty gate (2026-12-13).** alphaXiv search on DPO/GRPO, tool selection, distractor tools and familiarity bias. The closest
hit, Action-Contrast DPO (arXiv 2612.06988, text read), builds DPO pairs between competing *action types* (answer / search /
calculate / clarify / refuse) at the same state. It does not study tools that are present but never chosen, identical twins,
or exposure-induced preference. Earlier gate papers (AUDIT.md) remain the nearest. No overlap found.

## 1. Question
In SFT, repeatedly offering a tool as an irrelevant, never-correct distractor lowered its later preference against an identical
twin:
- pilot: λ_offer −0.33 logit;
- 4 more families: −1.45.

Does the same exposure do this under DPO and GRPO? These objectives touch the distractor in different ways:
- SFT pushes down all non-label tokens through the softmax.
- DPO pushes down only the rejected completion.
- GRPO pushes down only what the policy actually sampled.

## 2. Design: the pilot's data, conditions and evaluation, trained with two more objectives
- Same 2 families (nutrition_lookup, unit_convert), 3 seeds, arms A/B, and conditions offer / selected / control.
- Same 1,428 items in the same order, 179 steps.
- Same frozen data/eval.jsonl, scorer and greedy executor.
- Same base evaluation: the pilot's results/eval/base.jsonl, symlinked.
- Per method: 3 controls + 12 offer + 12 selected = **27 runs**. Every comparison is against the **same-method, same-seed control**.

**DPO** (ext2_methods/scripts/train_dpo.py; data: make_dpo_data.py; validation: reports/DATA_VALIDATION_dpo.md, 117 checks, 0 failed)
- Chosen: the SFT target call.
- Rejected: the same call (same arguments) naming another catalog tool, drawn by `random.Random(f"dpo-{seed}-{position}")`
  over the non-gold catalog positions. The position is identical in every condition of a seed.
- Consequence for offer-only files: the familiar twin is the rejected answer on 86–93 of its 420 slot items (about 21%) and
  merely present on the rest. **The DPO offer condition therefore includes explicit rejection** of the twin, not only presence.
  This is the realistic "random negative" recipe. The analogous control items reject the substitute tool at the same positions.
- Selected: chosen = familiar twin; rejected = another catalog tool, never the challenger (absent).
- Loss: −log σ(β·[(log π(c) − log ref(c)) − (log π(r) − log ref(r))]), β 0.1, reference = frozen base (adapter disabled).
- lr 3e-5: the 2026-11 Exp-2 DPO LR, not re-tuned. Everything else as SFT.
- The 2026-11 β and pair construction are not recoverable (code deleted). This is a new recipe, not a reproduction.

**GRPO** (ext2_methods/scripts/train_grpo.py)
- Prompts: the pilot SFT files. Labels are used only by the reward.
- G = 4 samples per prompt, temperature 1.0, max 96 new tokens.
- Reward = frozen executor success: tool of the query's family and gold arguments.
- Advantage = (r − group mean)/(group std + 1e-4). One on-policy gradient step per batch of 8 prompts. No KL penalty.
- lr 3e-5 (Exp-2 GRPO LR).
- **Offer condition:** the twin is offered on 420 background prompts. It is penalised only if the policy samples it; the smoke
  run sampled it 0 times in 60 offers.
- **"Selected" condition:** the familiar twin is the only target-family tool on 420 target-family prompts, and it is rewarded
  only when the policy calls it with correct arguments. Selection is model-generated: offered counts are fixed by design and
  matched across conditions; policy-selected and rewarded counts are logged (rollouts.jsonl) and never conflated.

## 3. Hypotheses (per method m ∈ {DPO, GRPO}; 6 units = seed × family; logit vs same-method same-seed control; the pilot's λ)
- **H1_m (primary):** λ_offer ≠ 0, two-sided t, df 5.
- **H2_m (sensitivity gate):** λ_selected > 0, one-sided p < .05.
  - Changed from the SFT gate: the +20 IPG floor is dropped. The 2026-11 archive showed DPO/GRPO selected-exposure effects about
    ⅓ of SFT's, so the SFT floor would test the method's strength, not the benchmark's sensitivity.
  - Fixed before any result. Whether the +20 IPG floor is met is reported descriptively.
- **H3_m:** λ_selected − λ_offer > 0, one-sided.
- Holm over {H1_m, H3_m} within each method.
- Logit TOST ±0.15 and the IPG versions, as in the pilot.
- Restricted analysis (base twin mass ≥ 0.5).
- Decision table: the pilot's §6, with this gate. If H2_m fails, the method is "not sensitive to selected exposure at this
  dose", and its offer result is reported as descriptive only.
- Analysis: the frozen scripts/analyze.py, run unchanged with `--res ext2_methods/results/eval_<m> --out ext2_methods/reports/RESULTS_<m>`.

## 4. Secondary (preregistered, no superiority claim): ext2_methods/scripts/compare_methods.py
- Paired per-unit differences of λ_offer and λ_selected, SFT − DPO, SFT − GRPO, DPO − GRPO (two-sided t, df 5).
  Holm over the three λ_offer contrasts.
- Each method's mean KL to base (TIE+SOLO choice distributions) and GPU-seconds are reported next to them. Compute and KL are
  NOT matched across methods, so a difference means "differs under these recipes", never "method X is better/worse".
- GRPO rollouts: per run, the number of rollouts where the twin was offered, the number where the policy called it, and rewards.
- Slot suppression (frozen ext1/scripts/score_slots.py, every 3rd slot item): log P(fam) under offer vs same-seed control model,
  per method, on the pilot offer files. SFT values already exist (ext1).

## 5. Predictions (Claude, written before launch)
- **DPO:** λ_offer negative, about −0.3 to −0.8, because the twin is an explicit negative on ~21% of its offers. λ_selected
  about +0.8 to +1.5. H2 passes. Slot suppression strongly negative (below SFT's −0.26).
- **GRPO:** λ_offer ≈ 0 (|λ| < 0.15), because the policy almost never samples the twin. Since the logit TOST has low power,
  expect "inconclusive" or "equivalent". λ_selected small and positive (+0.2 to +0.8); H2 may fail. Slot suppression ≈ 0.
  The twin is called on < 1% of rollouts where it is offered.
- If GRPO shows avoidance despite never sampling the twin, the mechanism cannot be "penalise what was produced". It would point to
  a context-level route: the name is present in the prompt while other names are reinforced.

## 6. Power and compute
- **Power:** at the SFT pilot's unit SD (0.18), 6 units give a minimum detectable λ of about 0.25 (80%, two-sided).
  Smaller effects under DPO/GRPO may be missed.
- **Measured smoke timings:** DPO 2.5 s/step (about 7.5 min/run), GRPO 4.2 s/step (about 12.5 min/run). Evaluation is about
  3.4 min/run.
- **Totals:** DPO 27 × ~11 min ≈ 4.9 h; GRPO 27 × ~16 min ≈ 7.2 h; slot scoring ≈ 0.5 h. **≈ 12.5 GPU-h** on the shared RTX 4090.
- Driver: ext2_methods/scripts/run_ext2.py, sequential, never deletes, stops at the first training failure, waits for ≥ 12 GB
  free GPU memory. Order: DPO → analysis → GRPO → analysis → slot scoring → comparison. Log: ext2_methods/logs/ext2.log,
  ending with "EXT2 EXIT".

## 7. Limits stated now
- One model (Qwen2.5-1.5B-Instruct), 2 families (the mildest under SFT in EXT1), one dose (420), one recipe per method,
  LRs not re-tuned.
- DPO offer = presence plus explicit rejection (~21%). GRPO offer = presence plus policy-dependent rejection. Neither equals SFT's
  implicit rejection, so cross-method differences confound objective with what each objective sees as "rejected".

## Files under freeze (ext2_methods/FREEZE.sha256)
- configs/methods.yaml
- scripts/{make_dpo_data, validate_dpo_data, train_dpo, train_grpo, compare_methods, run_ext2}.py
- data_dpo/MANIFEST.sha256
- reports/DATA_VALIDATION_dpo.md
- this file

## Deviations
**Deviation 1 (2026-12-23, before any EXT2 experimental run).** The user asked for the DPO/GRPO results after being told of this bug and the
proposed fix.
- **Bug.** scripts/train_grpo.py inherited top_k 20 and repetition_penalty 1.1 from Qwen's generation_config, so rollouts were not samples from the
  policy (temperature 1, top_p 1) that this protocol and configs/methods.yaml describe. The twin's first name token was outside the top 20 on
  20 of 60 offer prompts (reports/TESTS_2026-12-19.md).
- **Fix.** `top_k=0, repetition_penalty=1.0` passed to generate(). Nothing else changed. Frozen copy: scripts/train_grpo_frozen_2026-12-13.py.
- The "0 of 60 offers" smoke figure in section 2 was measured with the bug. The predictions in section 5 are left as written.
- **Storage (no effect on results).** The disk is full, so ext2_methods/runs is a symlink to /dev/shm/ext2_runs (adapters are lost on reboot);
  run_meta, train logs and compressed rollouts are copied to ext2_methods/results/meta. Launched by scripts/launch_ext2.py after EXT6 ends,
  which first runs one 4-step GRPO smoke test in /dev/shm.
