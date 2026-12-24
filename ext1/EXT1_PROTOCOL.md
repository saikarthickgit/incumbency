# EXT1_PROTOCOL: 50%-correct arm, four more families, and the twin's probability on background queries
Status: **FROZEN 2026-12-13, before any EXT1 GPU run.** The user's instruction ("Do next", 2026-12-13) asked for:
- 4 more families, preregistered first;
- the 50% arm, with a prediction written before launch;
- logging the twin's base probability on background queries;
- DPO and GRPO only after these.

This protocol extends the frozen pilot (../EXPERIMENT_PROTOCOL.md). It changes none of the pilot's files, data, runs or results:
all new work is in `ext1/`, and frozen pilot scripts are imported, not edited. Hashes are in ext1/FREEZE.sha256. Later changes
go under "Deviations".

**Pilot facts this builds on** (reports/RESULTS.md, 2026-12-13): λ_offer −0.329 logit [−0.515, −0.142] (6/6 units negative),
λ_selected +1.887, H3 +2.215. Per family: nutrition_lookup offer −0.276 / selected +0.664; unit_convert −0.382 / +3.109.

**Novelty gate.** Both parts are arms of the design that passed the related-work gate on 2026-12-12 (AUDIT.md, addendum).
No new search was run.

## X. The 50%-correct arm (preregistered in the pilot protocol §11 point 4; its condition, H2 pass and H1 significant, is met)
**Design** (ext1/scripts/generate_mix.py, from the frozen pilot Design; validation: ext1/reports/DATA_VALIDATION_mix.md,
132 checks, 0 failed).
- Background is identical to the pilot (1,008 items, same positions).
- Of the 420 slot positions, a fixed subset of 210 (`random.Random(1000+seed).sample(range(420), 210)`) holds the pilot's
  `selected` item at that position: an F query, familiar twin offered and the label. The other 210 hold the pilot's `offer` item:
  a background query, familiar twin offered as a distractor, never the label.
- So the familiar twin is offered 420 times and selected 210 times. The challenger is never offered.
- Arms A/B as in the pilot. Seeds 0–2. Families nutrition_lookup and unit_convert.
- Pilot config (configs/sft_pilot.yaml), unchanged: 1,428 items, 179 steps.
- Token totals vs control: +0.25% to +0.35% (nutrition), +1.53% to +1.64% (unit_convert).
- **12 runs.** Evaluated on the pilot's data/eval.jsonl. Compared with the **pilot's same-seed control runs** (no new controls:
  background and order are identical).

**Quantities per unit (seed × family, 6 units)**, all on the logit scale, vs the same-seed control, with the pilot's λ definition:
- λ_mix;
- κ = λ_mix − (λ_offer + λ_selected)/2, the departure from linear mixing of the pilot's 0% and 100% arms;
- r = (λ_mix − λ_offer)/(λ_selected − λ_offer): 0 = like offer-only, 0.5 = linear, 1 = like selected.

**Tests (6 units, df 5, α .05):**
- X1 (primary of this arm): κ ≠ 0, two-sided t.
- X2: λ_mix − λ_selected ≠ 0, two-sided paired t.
- Holm over {X1, X2}.
- X3: λ_mix ≠ 0, two-sided.
- Also reported: r with t-CI, the IPG-scale κ, and per-unit and per-family values.

**Interpretation table (fixed now):**

| X1 κ | X2 | reading |
|---|---|---|
| n.s. | any | consistent with linear mixing (no equivalence claim: there is no margin for κ) |
| > 0, significant | n.s. | mixing is closer to the selected arm; with r ≥ 0.8, "near-saturation" |
| > 0, significant | λ_mix < λ_sel, significant | super-linear, but below the selected arm |
| < 0, significant | any | sub-linear: offers outweigh selections at 50% |

**Caveat written before results.** The 0/50/100 comparison mixes two things: offers per selection (the question) and selection
dose (210 vs 420). In the D1 dose ladder, selected-exposure effects grew about log-linearly with dose (+7.6 / +14.6 / +19.7 pp at
42 / 420 / 1,260). Halving the dose would therefore keep most of the selected effect even with no interaction at all, and
κ > 0 is expected from dose concavity alone. A κ > 0 result therefore does not by itself show that "a few correct examples
saturate preference". Separating the two needs a 210-selected-only arm (210 selected + 210 control-slot items, 12 runs),
which is **not** in EXT1.

**Predictions (written before launch, not hypotheses; thresholds above do not depend on them):**
- User: about **+0.78** logit if the two effects mix linearly ((−0.329 + 1.887)/2); near **+1.9** if a few correct examples
  already saturate preference.
- Claude (this protocol's author): about **+1.4** pooled (plausible range +1.0 to +1.8), i.e. r ≈ 0.75 and κ ≈ +0.6.
  Per family, nutrition_lookup about +0.4 and unit_convert about +2.4.
  - Reasoning: the selected effect at 210 is about 0.86 of the effect at 420, by the D1 log-dose slope (1.887 × 0.86 ≈ 1.62).
  - The offer-only effect at 210 offers is about half the pilot's (−0.16).
  - Additivity then gives about +1.45.
  - So I expect X1 κ > 0 and X2 λ_mix < λ_sel: the "super-linear, below selected" cell. Under the caveat above, that would
    mostly reflect dose concavity, not saturation.

**Power (rough).** The SD of κ is unknown. If each λ has training-noise SD 0.2–0.3, κ's SD is about 0.25–0.37, and the
80%-power MDE with 6 units is about 0.35–0.5 logit. κ = +0.6 is detectable; κ ≈ 0.2 is not.

## F. Four more families (replication of the pilot design)
**Family choice (before any data).** `random.Random(20261213)` drew 4 of the 11 clusters without a pilot target, then 1 family
per cluster: **crypto_price, translate_text, send_email, transit_times** (clusters 6, 7, 9, 12). No family was screened by
base-model behaviour.

**Design.** The frozen generate_data.py with ext1/configs/sft_ext_families.yaml, a copy of the pilot config with these changes:
- target_families = the 4 above;
- n_background = 924, because background = the 22 non-target families, now including nutrition_lookup and unit_convert. The
  frozen generator ties background size to the number of background families (× 6 templates × 7 fills). The new targets
  cannot stay in the background: one of their twins would get selected exposure in every condition;
- 1,344 items, 168 steps.

Everything else is unchanged: hyperparameters, slot size 420, catalog size 6, seeds 0–2, arms, eval construction (seed 777).
- Validation: ext1/reports/DATA_VALIDATION_families.md, 734 checks, 0 failed. Same checks as the pilot: exposure counts,
  challenger never offered, offer/control differ by one slot name, arm B = swapped A, held-out eval queries, equal twin
  token lengths, token budgets.
- **New per-seed controls** (3), because the background differs from the pilot.
- **Runs: 3 controls + 4 families × 2 conditions × 2 arms × 3 seeds = 51**, plus 1 base evaluation. The user's estimate was
  ~36; 51 is the exact count for this design.

**Evaluation change, for cost only.** Treated runs are evaluated on their own family's 240 eval items (eval_<F>.jsonl, an exact
subset of ext1/data_families/eval.jsonl). Base and controls are evaluated on all 960. The primary endpoint uses only the
treated family's TIE items, so it is unaffected.
- The only lost secondary metric is cross-family SOLO accuracy of treated runs.
- analyze_families.py calls the frozen analyze() once per family and pools the units. On the pilot's own results it reproduces
  every preregistered test, the restricted analysis and the per-unit values exactly. The only difference is the missing
  cross-family SOLO keys (self-check 2026-12-13).

**Hypotheses and tests: the pilot's, unchanged, on 12 units (seed × family, df 11).**
- H1 λ_offer ≠ 0, two-sided (primary).
- H2 gate: λ_selected > 0 one-sided, and mean IPG ≥ +20.
- H3: λ_selected − λ_offer > 0.
- Holm over {H1, H3}.
- Logit TOST ±0.15, and the IPG versions.
- Restricted analysis: base twin mass ≥ 0.5.
- Decision table: the pilot's §6.
- **No seed extension** for EXT1. The pilot's §7 rule is not carried over.

**Preregistered secondary analyses:**
- Family-level H1 on the 4 family means (df 3).
- All 6 families' means, pilot + EXT1 (df 5). This is the test that treats family as the unit of generalization.
- Pooled 18-unit t. Caveat: the pilot and EXT1 backgrounds differ (24 vs 22 background families).
- Count of families with a negative mean λ_offer.

**Replication criterion (fixed now).** The pilot's avoidance result "replicates" if the H2 gate passes and H1 is significant
with λ_offer < 0 on the 12 new units. The claim that it "holds across families" additionally needs the all-6 family-level
test to be negative and significant. Otherwise it is reported as family-dependent.

**Prediction (Claude).**
- H2 passes.
- λ_offer pooled about −0.2 to −0.35.
- At least 3 of 4 new families negative.
- Larger heterogeneity than the pilot (unit SD > 0.18).

**Power.** At the pilot's unit SD (0.178), 12 units give an 80%-power MDE of about 0.16 logit, two-sided. The family-level
test (df 3 or 5) is weak unless the effect is consistent.

## M. Mechanism logging: the familiar twin's probability on background queries (EXPLORATORY)
**Why.** In offer-only training, the twin is a distractor and the label is another tool. Cross-entropy lowers each distractor's
logit in proportion to its probability. If the base model already gives the twin almost no probability on those queries, the
direct push is tiny, and a −0.33 logit shift on held-out tie items would need another route, such as a name-level association
("this name is present but never called") that transfers to new contexts.

**What is logged** (ext1/scripts/score_slots.py, frozen exact-choice scorer, softmax over the 6 offered tools):
- **S0, before any EXT1 training.** Base model, all 420 slot items of every offer-only file:
  - pilot: 3 seeds × 2 families × 2 arms = 12 files;
  - EXT1: 3 × 4 × 2 = 24 files.
  - For each item: P(familiar twin), P(label), log-probs, the twin's rank.
- **S3, after training.** Every 3rd of those slot items (140 per file), scored under the offer-trained model and under the
  same-seed control model, for pilot and EXT1. This gives the in-training suppression:
  supp = mean [log P_offer(fam) − log P_control(fam)].

**Analyses** (ext1/scripts/analyze_slots.py). Per arm-unit: base mean, median and mean log P(fam); share of items with P > 0.01;
supp. Pearson and Spearman correlations of base mean log P(fam), and of supp, with the per-arm held-out offer shift:
- pilot 12 arm-units: **post hoc**, since the pilot outcomes are already known;
- EXT1 24 arm-units: preregistered here;
- all 36.

All of this is exploratory: no claims of a mechanism, only "consistent with" statements.

**Smoke observation, recorded before freeze** (base model, the first 20 slot items of two files, scratchpad only):
- median P(fam) about 1e-5 (nutrition, s0, A) and about 7e-7 (crypto_price, s0, B);
- mean about 5e-4 and about 4e-3;
- mean P(label) about 0.9.

**Prediction (Claude).**
- Base P(fam) on slot items is tiny in every file (median < 1e-3).
- supp is clearly negative, i.e. the offer model suppresses the twin on its own training items relative to control.
- The correlation of base log P with the held-out shift is weak (|r| < 0.3), favouring a name-level route over direct
  proportional push-down.

## Order, compute and stopping
- Driver: ext1/scripts/run_ext1.py, sequential and resumable; it never deletes, stops at the first training failure, and waits
  for ≥ 12 GB free GPU memory. Log: ext1/logs/ext1.log, ending with "EXT1 EXIT".
- Order: S0 base slot scoring (~40 min) → 50% arm, 12 runs (~1.3 h) → families, base eval + 51 runs (~4.2 h) → S3 trained
  slot scoring (~0.4 h) → analyses.
- Total: about **6–6.5 GPU-h** on the shared RTX 4090.
- DPO and GRPO are not started; they come after these results, as the user directed.

## Files under freeze (ext1/FREEZE.sha256)
- ext1/configs/sft_ext_families.yaml
- ext1/scripts/{generate_mix, validate_mix, score_slots, analyze_families, analyze_mix, analyze_slots, run_ext1}.py
- ext1/data_mix/MANIFEST.sha256, ext1/data_families/MANIFEST.sha256, ext1/data_families/EVAL_SUBSETS.sha256
- ext1/reports/DATA_VALIDATION_{mix,families}.md
- this file

## Deviations
(none yet)
