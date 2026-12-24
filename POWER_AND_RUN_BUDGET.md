# POWER_AND_RUN_BUDGET: offer-only pilot (draft for review, 2026-12-12)

## 1. What a run is
A **run** is one LoRA SFT training of Qwen2.5-1.5B-Instruct on one training file, followed by one evaluation of the
final adapter on `data/eval.jsonl`. No checkpoint selection, no reruns.

| per seed | runs |
|---|---|
| control (arm- and family-independent) | 1 |
| offer × 2 target families × 2 arms | 4 |
| selected × 2 target families × 2 arms | 4 |
| **total per seed** | **9** |

3 seeds → **27 training runs**, plus **1 evaluation of the untrained base model** (for KL and absolute rates). There are no duplicate runs.
- The two arms are not replicates. They are the name counterbalance, and an effect is the average over arms.
- The two target families are separate, independent trainings. Each family's offer and selected runs touch only that family's twins.
- The control is shared across families. That is valid because it contains no tool from either target family.
  For the twin-renormalized primary metric, it cancels in the arm average (see the protocol, §5).

## 2. Unit of analysis and power
(Written for the IPG scale before the user made logit primary. IPG is now secondary; the primary-scale power is in §2b.)
Unit = (seed, target family): **6 units**. The tests are one-sample t-tests on the 6 unit effects (df 5).
Item-level bootstrap CIs within each unit are reported alongside, but the decision uses only the seed-family t-test.

Assumed unit SD of an effect on the IPG scale (IPG = 2 × the P(familiar | twins) shift).
- **Offer-only**: the closest archived analogue is the 2026-11 single-target ladder, "others DiD": non-target twins offered only as distractors,
  about 90 offers each at n=420. Its 95% CI over 12 units was [−1.0, +0.3] pp on the P scale. That implies a unit SD of about 1.2 pp P,
  so **about 2.3 IPG points**.
- **Selected**: the same ladder at n=420 gave per-family means of +12 to +44 pp P. The SD across families is large, roughly
  15 pp P, or **about 30 IPG points**. The effect is also large: mean +21.6 pp P, about +43 IPG.

Minimum detectable effect at 80% power (noncentral t, α = 0.05):

| unit SD (IPG pts) | H1 two-sided, 6 units | one-sided, 6 units | two-sided, 12 units (6 seeds) |
|---|---|---|---|
| 2 | 2.9 | 2.4 | 1.8 |
| 4 | 5.8 | 4.8 | 3.6 |
| 8 | 11.5 | 9.5 | 7.2 |

- **TOST** (equivalence margin ±4 IPG = ±2 pp P). Power to declare equivalence when the true effect is 0:
  0.99 at SD 2, 0.41 at SD 4, 0.02 at SD 8.
  So a null H1 only becomes an equivalence claim if unit SD is small. Otherwise it is reported as "inconclusive".
- **H2 (selected)**: if the archived per-family spread holds (SD around 30 IPG) and the mean is around +43 IPG, then t(5) ≈ 3.5 and
  power is high for p < .05. The gate also requires a mean of at least +20 IPG; the 2026-11 recipe gave about +43.
- **H3 (selected − offer)**: its spread is dominated by the selected arm's family spread, so the power is similar to H2's.

**Reading of the pilot.** With 3 seeds it can detect an offer-only effect of roughly 3–6 IPG points, i.e. 1.5–3 pp P, if
unit SD is 2–4. Smaller effects cannot be excluded. Results are labelled **preliminary** whatever the outcome.
If H1 is borderline (p between .05 and .20, or the CI spans 0 with |mean| ≥ 2 IPG), the protocol permits **one** extension to
seeds 3–5 under the same frozen config, decided by that rule and not by eye. That adds 27 more runs, and the analysis is then repeated on 12 units.
The extension is preregistered in EXPERIMENT_PROTOCOL.md §7 so that it is not optional stopping.

## 2b. Power for the PRIMARY logit-scale endpoint (added at freeze, 2026-12-12)
**Conversion.** The base model's 32 scored TIE items (CPU) were used to convert between scales. Near 0, an arm-averaged uniform logit
shift δ moves IPG by 0.234·δ (×100 points), against 0.5·δ at p = 0.5. So 0.15 logit ≈ 3.5 IPG and 0.31 logit ≈ 7.0 IPG.

**Assumed unit SD.** The archived offer-like spread (1.2 pp P ≈ 2.3 IPG) converts to **about 0.10 logit**.
This is an assumption from a different benchmark; it will be reported against the observed SD.

| unit SD (logit) | MDE, 6 units, two-sided, 80% | MDE, 12 units | TOST ±0.15 power at true 0, 6 units | 12 units |
|---|---|---|---|---|
| 0.05 | 0.075 | 0.045 | 1.00 | 1.00 |
| 0.10 | 0.145 | 0.090 | 0.86 | 1.00 |
| 0.15 | 0.220 | 0.135 | 0.41 | 0.89 |
| 0.20 | 0.290 | 0.180 | 0.15 | 0.57 |
| 0.30 | 0.435 | 0.270 | 0.02 | 0.11 |

At the assumed SD, the pilot can detect an offer effect of about 0.15 logit (≈ 3.4 IPG) and can declare equivalence
at ±0.15 with power 0.86. If unit SD is ≥ 0.15, a null is likely to be "inconclusive" and the §7 extension rule decides.

## 3. Compute estimate (to be replaced by measured values after the first run)
- Training data: 1,428 items, 179 steps. About 1.01–1.04 M tokens per run, of which about 48–51 k are loss tokens.
- FLOPs (6·N·tokens convention, N = 1.54 B): about **9.5e15 per run**, **2.6e17 for 27 runs**.
  The run ledger records measured tokens and GPU-seconds per run (`run_meta.json`).
- Time per run (single shared RTX 4090, bf16, LoRA r16, gradient checkpointing), from the 2026-11 runs: 1,008 items took 2.1
  GPU-min. Here there are 1.4× as many items with long 6-tool prompts (about 720 tokens), so the estimate is **4–8 min training**.
  Evaluation (480 items × 6 candidates scored, plus 80 greedy generations) is estimated at **3–6 min**.
- **Total: about 27 × 10 min ≈ 4.5 h worst case, about 3 h likely**, plus about 5 min for the base evaluation.
  The seed 3–5 extension, if triggered, costs the same again.
- KL to base (tool-choice distributions on TIE and SOLO items) and per-run tokens/FLOPs are reported for every model, so method
  claims are never made on unmatched compute. All runs here are SFT with identical steps and settings; DPO/GRPO are not
  part of this pilot.

## 4. GPU etiquette
One job at a time. Free memory is checked with `torch.cuda.mem_get_info` before each launch (nvidia-smi is broken on this machine).
The streamlit app (speechrec env) is not ours and is not touched.
