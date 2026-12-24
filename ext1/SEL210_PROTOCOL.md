# SEL210_PROTOCOL: the 210-selected-only arm (separates selection dose from rejected offers in the 50% arm)
Status: **FROZEN 2026-12-13, before any sel210 GPU run.**
- The user requested it after the EXT1 results.
- It follows EXT1_PROTOCOL.md §X, which named this arm as the missing control.
- Nothing in the pilot or EXT1 is changed. Frozen scripts are imported. Hashes: ext1/FREEZE_sel210.sha256.

## Why
The 50% arm (210 selected + 210 rejected offers) gave λ_mix +1.142, below the 420-selected arm (+1.887).
- Gap = 0.745 [X2 p .030].
- That gap mixes two differences: half as many selections (dose), and 210 rejected-distractor offers.
- sel210 has the same 210 selections and **no** rejected offers. This splits the gap:
  λ_sel420 − λ_mix = (λ_sel420 − λ_sel210) [dose] + (λ_sel210 − λ_mix) [rejected offers].

## Design (ext1/scripts/generate_sel210.py; validation: ext1/reports/DATA_VALIDATION_sel210.md, 150 checks, 0 failed)
- Background: identical to the pilot (1,008 items, same positions).
- The same 210 slot positions as the mix arm hold the pilot's `selected` items, identical to the mix arm's.
- The other 210 slot positions hold the pilot's **control** items: background query, a background substitute tool, no
  target-family tool.
- Familiar: offered 210, selected 210, never a rejected distractor. Challenger: never offered.
- sel210 differs from mix only in those 210 items, by one tool name each: the substitute instead of the familiar twin.
- Arms A/B, seeds 0–2, nutrition_lookup and unit_convert.
- Pilot config unchanged: 1,428 items, 179 steps.
- Total tokens vs control: +0.07% to +0.17% (nutrition), +0.97% to +1.09% (unit_convert).
- **12 runs**, evaluated on data/eval.jsonl. Compared with the pilot's same-seed controls.

## Quantities and tests (6 units = seed × family, df 5, α .05, logit vs same-seed control, the pilot's λ)
- **Z1 (primary): λ_mix − λ_sel210 ≠ 0**, two-sided paired t. The cost of 210 rejected offers when the tool is also selected 210 times.
- **Z2: λ_sel210 − λ_sel420 ≠ 0**, two-sided paired t. The effect of halving selections with no rejected offers.
- Holm over {Z1, Z2}.
- Z3 (secondary): (λ_mix − λ_sel210) − λ_offer/2 ≠ 0. Are those 210 offers as costly as half of the 420-offer offer-only effect?
  This assumes linear offer dose and is descriptive.
- Reported: λ_sel210 per unit and per family, P(fam), and the decomposition of the 0.745 gap into dose and offer parts.
- analyze_sel210.py --selfcheck reproduces RESULTS_mix.json's λ_offer, λ_selected and λ_mix exactly (2026-12-13).

**Interpretation (fixed now):**

| Z1 | Z2 | reading |
|---|---|---|
| significant, < 0 | n.s. | the 50% shortfall is mainly the rejected offers; selection is near-saturated by 210 |
| n.s. | significant, < 0 | the shortfall is mainly selection dose; rejected offers cost little once the tool is sometimes correct |
| significant | significant | both contribute; the decomposition gives the shares |
| n.s. | n.s. | unresolved at this power; the decomposition is reported as descriptive only |

**Power, honestly stated.** The SD of within-unit differences in the 50% arm was 0.61 (X2). At that SD, 6 units detect about
0.85 logit at 80% power. Differences of about 0.2–0.5 will likely be non-significant. This is the 12-run arm the user asked for;
no seed extension is preregistered.

## Predictions (written before launch)
- **Saturation reading** (the user's earlier "+1.9" scenario): λ_sel210 ≈ λ_sel420 ≈ +1.9, so Z2 ≈ 0 and Z1 ≈ −0.75.
- **Claude:** λ_sel210 ≈ **+1.35** pooled (range +1.1 to +1.7): nutrition_lookup about +0.55, unit_convert about +2.15.
  So Z1 ≈ −0.2 and Z2 ≈ −0.55, with dose about 70% of the gap. Given the power above, I expect Z2 may reach significance and
  Z1 probably will not.

## Order and compute
- ext1/scripts/run_sel210.py: sequential, never deletes, stops at the first training failure, waits for ≥ 12 GB free GPU memory.
  Log: ext1/logs/sel210.log, ending with "SEL210 EXIT".
- About 12 × 6.3 min ≈ 1.3 GPU-h.

## Files under freeze (ext1/FREEZE_sel210.sha256)
- ext1/scripts/{generate_sel210, validate_sel210, analyze_sel210, run_sel210}.py
- ext1/data_sel210/MANIFEST.sha256
- ext1/reports/DATA_VALIDATION_sel210.md
- this file

## Deviations
(none yet)
