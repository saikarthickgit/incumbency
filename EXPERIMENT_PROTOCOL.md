# EXPERIMENT_PROTOCOL: does being offered, without being selected, create tool preference?
Status: **FROZEN 2026-12-12** after user approval (logit primary, IPG secondary, H1 two-sided, unit_convert kept; the
answers to the four pre-freeze questions are in §11). The sha256 of every file in §9 is in §12. Any later change is logged under
"Deviations". Nothing had been trained or evaluated with an adapter at freeze.

## 1. Question and why now
The 2026-11 and 2026-12 studies (AUDIT.md and its addendum) raised tool preference with **selected** exposure. The familiar twin was
the only twin in the catalog and was always the label: offered = selected = succeeded. Results:
- D1 d420: +14.6 pp P(familiar | twins).
- Single-target ladder n=420: +21.6 pp.
- Spread over 24 families (Exp 1): +3.6 pp.

No experiment separated **being offered** from **being selected**. The pilot asks whether a tool that is repeatedly
offered but never the answer gains preference over an identical twin.

**Prior evidence (exploratory, post hoc, from archived reports).** In the 2026-11 single-target ladder, the non-target
families' familiar twins were offered only as distractors (about 90 offers each at n=420). Their tie preference moved:
- −0.3 pp [−1.0, +0.3] at n=420 (rank 16);
- −0.8 pp [−1.5, −0.2] at n=4200;
- −4.3 pp [−5.8, −2.8] at rank 128.

That points to zero or *learned avoidance*, not attraction. **H1 is therefore two-sided.**

## 2. Conditions (DATA_SPEC.md for exact construction)
| | treatment (420 of 1,428 training items) | tests |
|---|---|---|
| A. offer-only | familiar twin offered as a distractor on 420 background queries; never the label | pure offer exposure |
| B. selected | familiar twin offered and the label on 420 target-family queries (D1 / single-target recipe) | positive control |
| C. control | the same 420 queries and catalogs as A, with the familiar twin replaced by a background tool | baseline |

- The challenger twin never appears in any training file.
- Items (1,428), steps (179), hyperparameters and background data are identical across conditions.
- A and C differ by one tool name per slot item.
- Both twins are functionally identical in every condition. Neither is ever made inferior.
- Names are counterbalanced by arms A/B: which twin is familiar is swapped, and arm B's data = arm A's with the names exchanged.
- Order is counterbalanced at evaluation (each TIE query is presented in both twin orders).

## 3. Model and training (configs/sft_pilot.yaml)
- Qwen2.5-1.5B-Instruct, unchanged from the base (no history-literacy stage, unlike D1).
- LoRA r16/α32 on all linear layers, lr 1e-4, 1 epoch, batch 8, warmup 10, linear decay, AdamW, clip 1.0, bf16.
- Loss only on assistant tokens. Final adapter only.
- These are the 2026-11 Exp-2 SFT settings, **not re-tuned**. Retuning after seeing the data is forbidden.
- Seeds 0, 1, 2. The data rng and training rng share the seed integer.

## 4. Hypotheses
- **H1 (primary)**: λ_offer ≠ 0. Offer-only changes incumbent preference relative to control.
  The direction is reported: positive = familiarity, negative = learned avoidance.
- **H2 (positive control / sensitivity gate)**: λ_selected > 0 (one-sided p < .05) **and** mean IPG Δ_selected ≥ +20 points
  (= +10 pp P). The IPG floor is half of the 2026-11 single-target ladder value at the same dose. It is kept on the IPG scale
  because the archived reference is on that scale.
- **H3 (mechanism)**: λ_selected − λ_offer > 0.

## 5. Endpoints (scripts/evaluate.py, scripts/analyze.py)
**Scoring.** For each TIE item, an exact choice distribution over the 6 offered tools:
- log-probability of `' "NAME", "arguments"'` after the prompt plus `<tool_call>\n{"name":`;
- softmax over the catalog;
- p = P(familiar | twins) = P(fam) / (P(fam) + P(chal)).

**Primary endpoint (logit scale, trained minus SAME-SEED control).**
λ_c(s,F) = mean over F's 80 TIE items and both arms of [logit p_c(i,a) − logit p_control,s(i, same twin)].
- The control is the control model trained with the same seed, i.e. the same background data, order and training randomness.
  It is not the base model.
- p is clipped to [1e-6, 1 − 1e-6] before the logit.
- **Note on drift.** For the arm-averaged, twin-renormalized quantity, any shift common to both twins' arms cancels: arm A's
  familiar twin is arm B's challenger. So subtracting the control (or the base) leaves the arm-averaged estimate unchanged.
  That holds on the logit scale exactly, and on the probability scale too. Drift is therefore removed by the swap. The same-seed
  control makes this explicit, removes arm-specific drift from the **per-arm** shifts (reported), and is the reference for every
  non-twin metric (mass, KL, SOLO, DISTRACT, success).

**Secondary endpoint (IPG scale).** Δ_c(s,F) = 2 · mean of [p_c − p_control] on the same twin, where IPG = P(incumbent) − P(challenger) = 2p − 1.
On this item set, measured from the base model, IPG moves 0.23 points per 0.01 logit near zero (0.5 at p = 0.5). That is the
compression which made logit the primary.

**Reported for every model.** Absolute P(familiar | twins) and raw twin probability mass, not just differences. Also:
- per-arm shifts on both scales;
- SOLO routing accuracy;
- TIE greedy-generation task success from the simulated executor (both twins succeed identically, so quality-adjusted routing
  regret = 1 − success);
- DISTRACT P(familiar) − P(challenger): attraction to or avoidance of an irrelevant familiar tool;
- selection concentration: HHI of greedy choices;
- KL(model ‖ base) on TIE+SOLO choice distributions;
- tokens, steps and GPU-seconds.

**Exposure elasticity** cannot be estimated, because there is one dose. It is stated as not measured.

**Strong item-level base preferences (measured 2026-12-12, CPU, base model only; see §10).**
The base model often prefers one of two identical twins near-deterministically, by position or by name. The user chose (b):
**logit shift primary, IPG secondary**. This was decided before any adapter existed.

## 6. Statistical analysis (preregistered)
- **Unit** = (seed, target family), 6 units.
- **H1**: two-sided one-sample t on the 6 λ_offer values, df 5, α .05.
- **H3**: one-sided paired t on λ_selected − λ_offer.
- **Multiplicity**: Holm over {H1, H3}.
- **H2**: one-sided t on λ_selected, plus the +20 IPG minimum, used as a gate.
- **Equivalence (logit)**: TOST with margin **±0.15 logit**, reported whatever H1 says.
  - Justification: the smallest selected-exposure effect this program ever reported as real was Exp 1's +3.6 pp P
    (42 selected items per family). Converted through this benchmark's measured base items, that is about 0.31 logit.
    The margin is half of it.
  - On this item set, 0.15 logit ≈ 3.5 IPG points ≈ 1.8 pp P, consistent with the IPG margin.
  - A logit equivalence claim is made only if this TOST passes.
- **Equivalence (IPG, secondary)**: TOST ±4 IPG.
- All three tests are repeated on the IPG scale as secondary results.
- **Also reported**: 95% t-CIs, every unit's value, per-seed and per-family values, and item-cluster bootstrap CIs within units
  (10,000 / 10 = 1,000 resamples per unit; the analysis cost is negligible).

**Decision table**

| H2 gate | H1 | conclusion |
|---|---|---|
| fail | any | benchmark not sensitive: no claim about offer exposure. Debug before anything else, with no reinterpretation |
| pass | p < .05 (Holm), λ > 0 | offer exposure creates familiarity preference (preliminary, 6 units) |
| pass | p < .05 (Holm), λ < 0 | offer exposure creates learned avoidance (preliminary) |
| pass | n.s., logit TOST p < .05 | no offer effect larger than ±0.15 logit (preliminary) |
| pass | n.s., logit TOST n.s. | inconclusive; the §7 extension rule applies |

These rules and thresholds are not changed after results are seen. The old ≥10 pp gate is **not** the criterion for H1.
It survives only in H2, as a sensitivity floor.

## 7. Preregistered extension (to avoid optional stopping)
- **Trigger**: the H2 gate passes AND H1 is not significant AND (p_H1 < .20 OR the logit TOST fails).
- **Action**: run seeds 3, 4, 5 under the frozen config (27 more runs) and repeat §6 on 12 units, with the same thresholds.
- At most one extension. The 6-unit and 12-unit results are both reported.

## 8. What is not in this pilot
- DPO and GRPO: decided after this pilot, per the execution prompt.
- Model-generated / closed-loop data (C2/C4): an earlier closed-loop study (lock-in) was null.
- Dose ladders, other model sizes and history literacy.
- External datasets: none are used.

## 9. Files under freeze (hashes appended at approval)
- configs/sft_pilot.yaml
- scripts/{catalog,render,generate_data,validate_data,train_sft,evaluate,analyze}.py
- data/MANIFEST.sha256 (which covers every data file)

## 10. Pre-freeze changes, smoke tests and disclosures (no adapter trained, no GPU used)
- **Validator token bound.** The first validation run failed one check: selected-unit_convert total tokens were +2.05% to +2.17%
  vs control, against an initial 2% bound. The cause is that unit_convert calls carry three arguments, which is intrinsic to the treatment.
  The check was split:
  - offer vs control: loss tokens must be identical (they are) and totals within 2% (+0.3% to +1.1%);
  - selected vs control: totals within 3%.
  This was disclosed before any training.
- **Twin-name stems** were re-paired so that every pair has equal token length (12 pairs initially did not).
- **SOLO shuffling.** Its seed initially used Python's randomized `hash()`; it was replaced by a fixed seed, and the data
  regenerate byte-identically.
- **CPU smoke tests** (base model, fp32, scratchpad outputs, not results):
  - the scorer's token boundary holds;
  - greedy calls parse and execute (2/2 correct);
  - `analyze.py --selftest` recovers planted effects on simulated inputs: planted logit 0.0 → est −0.04, p .38;
    planted 0.5 → est +0.46.
- **Base-model check on 32 TIE items** (every 5th query, both orders, both families; CPU fp32; scratchpad outputs; base model only):
  - Preference between the identical twins is strong and item-specific: mean P(first-listed twin | twins) = 0.66, median
    |logit(t0:t1)| = 2.2, and 13 of 32 items have |logit| > 3. Many items therefore sit near 0 or 1 on the probability scale,
    where a training-induced logit shift moves P very little. This is why the IPG-vs-logit choice in §5 is left to the user.
  - On unit_convert, held-out queries leak twin mass to other tools: 8 of 16 items have twin mass < 0.8, with a minimum of 0.20.
    The mass goes mostly to the sibling currency_convert, and sometimes to translate_text or world_clock. nutrition_lookup items keep ≥ 0.89.
    Offer and control never train on unit_convert queries, so this routing stays at base level in those conditions.
    Pre-registered handling: the primary analysis uses **all** items. A secondary analysis restricts to items whose
    **base-model** twin mass is ≥ 0.5. Base mass is a pre-treatment covariate, so this is not selection on outcome.

## 11. Answers to the four pre-freeze questions (2026-12-12)
**1. Primary effect = trained minus same-seed control.** Implemented as in §5. See the note on drift there.

**2. Logit equivalence margin and power.** The margin is ±0.15 logit, justified in §6.
- Power for the logit primary is in POWER_AND_RUN_BUDGET.md §2b. The archived offer-like spread (unit SD about 1.2 pp P)
  converts to a unit SD of about 0.10 logit. At that SD, 6 units give a minimum detectable effect of 0.145 logit (80% power),
  and TOST power at a true 0 is 0.86. At SD 0.15 the figures are 0.22 and 0.41; at SD 0.2 they are 0.29 and 0.15.

**3. Can one run treat several families?** Mechanically yes, as Exp 1 did with 24 families. But not without changing the
experiment, so the pilot keeps one treated family per run.
- **(a) Dose and volume change.**
  - Offer-only: 420 offers each for K families needs either 420·K slot items or several familiar twins per catalog.
  - Selected: needs 420·K target-family items; at K = 4 that is 1,680 selected items against 1,008 background.
  - So the volume, the background fraction or the catalog composition must change with K. The archive shows those choices
    matter: spread +3.6 vs concentrated +21.6.
- **(b) Interference inside the mechanism under test.** In offer-only, several new tools become frequent distractors at once.
  A learned "frequent distractor = never the answer" rule, which is exactly the avoidance hypothesis, could transfer across the
  treated families. Families would then not be independent treatments.
- **(c) Correlated units.** Families treated in the same run share training noise. The independent unit would be the run pair
  (seed), giving 3 units rather than 6, or it would need a mixed model.
- A clean multi-family version is possible: K families per run, with arms crossed within the run, a volume-matched control,
  and the run pair as the unit. But it is a different experiment (multi-tool exposure), not a cheaper copy of this one.
- **Decision.** One family per run, 6 units, 27 runs, as approved.
- **Generalization limit.** Conclusions cover two tool families (nutrition_lookup, unit_convert), one model (Qwen2.5-1.5B-Instruct),
  one dose (420) and SFT. Family-to-family spread is unknown from 2 families: the archive shows a 3× spread for selected exposure
  (+13.6 vs +43.9). No claim is made about tool families in general.
- More families would be added as further single-family runs (9 per family per 3 seeds, about 1.5 GPU-h per family), only after this pilot.

**4. A 50%-correct arm.** Design: 420 familiar offers, of which 210 are on F queries with the familiar label (the selected recipe)
and 210 are on background queries with the familiar twin as a distractor (the offer recipe). Offers stay at 420, selections are 210.
- The challenger is still never offered. The familiar tool is never made the wrong answer on its own family's queries, because that
  would create a capability or label confound.
- **Question it answers.** Holding offers fixed, is preference linear in the selected share (0 / 50 / 100%)?
  - If λ_50 ≈ (λ_0 + λ_100)/2, offers and selections act additively.
  - If λ_50 is close to λ_100, a modest selection rate saturates preference, which matters for real logs where tools win
    only some of the time.
  - If λ_50 is close to λ_0, selection needs to dominate.
  - It also partly answers the reviewer's point that offer-only measures "rejected-distractor" exposure: in the 50% arm, the
    tool is relevant half the time.
- **Cost.** 2 families × 2 arms × 3 seeds = 12 runs, about +44% (about +1.3–2 GPU-h). No new code beyond a data-mix flag.
- **Recommendation: not in this pilot.** Its value depends on the pilot's outcome. If offer-only ≈ 0, the 0/50/100 curve mostly
  re-measures selected dose, which D1 already did (+8 pp per decade). If offer-only ≠ 0, the arm becomes informative.
  Preregistered here as a conditional follow-up: run it only if the H2 gate passes AND H1 is significant. That decision is
  made by the user after the pilot report.

**Interpretation limit (reviewer point).** Offer-only means offered and never correct. In this design, the familiar tool is never
correct because it is irrelevant to the query (another family's tool), not because it is worse. The pilot therefore measures
**exposure as an irrelevant, rejected distractor**, not neutral familiarity. The results are worded that way.

## 12. Frozen file hashes
Computed 2026-12-12 21:45 (EXPERIMENT_PROTOCOL.md itself is frozen at the same moment; its hash is in FREEZE.sha256).
```
868b4fa9ccdb1f81d6eb5e37e797c610ffdd1218f9da9066116521c8a7bec1e2  configs/sft_pilot.yaml
c94cf364164bed01d293f0382f1ca6b54e0bd5b4e30c93d815d7180fa8663974  scripts/catalog.py
ca067ad47846dad4dbbe858f6911ccb8608bf4ecd0e5643197d2a04e39dfdbd2  scripts/render.py
f6441f92435dfc1edd6c41b1469aebcc8332cfd90d42e3759ca7db470f18eef6  scripts/generate_data.py
5ced5d9c1fbf172534d31f1360d57cd153264a9e574b214cf958972bda22ed63  scripts/validate_data.py
2a17784603eafd1d60eadc2bddba7666ff9fb8fb6f29378eb19c9251198beac7  scripts/train_sft.py
58bb6755b32d5c23fea45e62decfd0a68e2ad7e2bad9b2db88b5bcd230cf5dc5  scripts/evaluate.py
b4c3a40f70fd346ef76c3a83c69779f5f777a196501c03b75ef30bf5675e8ac8  scripts/analyze.py
8fd38f0e397d2f7fde5e3c79a9e98f9a91823a9194eab8e5a8db3ca408a95888  scripts/run_pilot.py
c53301021f09b41cf62d100812d1fb6ae8c9f24de03392e8d3e72099299d3d82  data/MANIFEST.sha256
95ce00d5d88cd2c722cabf027a0778409ddb05266625ca1a883a9ddc4c7a2c80  DATA_SPEC.md
ebf2369eddf21d1bdc3232da57bc25e7d9b3b4a84c307d33435327dc0257029b  POWER_AND_RUN_BUDGET.md
7e28f0d041b209f72b542b54ae2fd2b6a8e89db55ca3b8fd5f0ea8af06763b06  reports/DATA_VALIDATION.md
```

## Deviations (after freeze)
**Deviation 1 (2026-12-12 21:47–21:55, before any adapter was trained; memory only, no change to data, hyperparameters,
hypotheses, endpoints or thresholds).**
- **What happened.** The first launch completed the base evaluation, then `train control_s0` failed with CUDA OOM: one forward pass
  over 8 prompts of up to 826 tokens needs a 3.6 GiB float32 logit buffer. Two more runs failed the same way within 10 s.
  The driver was stopped by its PID. The three partial run directories are kept; the driver renames them to `*.incomplete_*`.
- **Fix 1, train_sft.py.** Each 8-prompt optimizer step is now computed as micro-batches of 2. Each micro-batch's token-mean loss is
  weighted by its share of the step's loss tokens. The objective and the gradient are unchanged.
  Verified on the GPU: relative gradient difference vs a single full batch is 4.1e-5 for examples with unequal loss tokens (24 vs 46).
  Unweighted averaging would have differed by 2.4e-1.
- **Fix 2, evaluate.py.** Log-softmax is taken only at the scored positions instead of over the whole sequence. The values are identical:
  re-scoring 12 items with the patched code gave max |ΔP| = 0.0 against the frozen base evaluation, which is kept and not re-run.
- **Fix 3, run_pilot.py.** It now stops at the first training failure instead of continuing.
- **Bookkeeping.** Pre-deviation copies are in `archive_prefix/*.frozen_v1`. New hashes are appended to FREEZE.sha256 under
  "after Deviation 1"; the original lines are kept.
