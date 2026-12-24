# EXT6: does softmax pressure on the rejected name cause learned avoidance?
Status: **FROZEN 2026-12-23, before any EXT6 adapter was evaluated.** Checks run first: a 25-step run of the new trainer with
the unmodified loss (step losses equal the frozen EXT1 run to ~1e-8 for steps 1-7, then drift at GPU-noise level), a 25-step run with
the modified loss (outputs unused), 24 CPU dry runs, and an analysis self-check (published EXT1 offer units reproduced to 1e-16).

**Why.** The paper attributes avoidance to cross-entropy lowering every non-label name. Its only support is an across-run
correlation (r .51 over 36 arm-units; +.17, n.s., in the pilot alone). That is not causal evidence.
**Novelty gate (2026-12-23, one alphaXiv search + PDF text).** No causal test found. 2611.18701 §8.6 raises learned rejection of
wrong-only words and states "we did not test this explanation directly". Loss masking itself is NOT claimed as new.

**Design.** EXT1 offer-only runs repeated: same data files, order, seeds 0-2, 4 families, arms A/B, config (24 runs). One change: on
the 420 slot items the familiar twin's stem tokens are removed from the softmax denominator at every loss position (kept where the token is itself
the label). Name still in the prompt; correct call still trained; background items unchanged. Comparators: existing EXT1 offer runs and controls.
Evaluation: frozen evaluate.py, own-family items, --no_gen. Manipulation check: frozen score_slots.py, every 3rd slot item.

**Tests** (12 units, seed x family; lambda as in the paper). M1 (primary): no-push - offer != 0, paired two-sided t. M2: no-push != 0,
two-sided. Holm over {M1, M2}. TOST +-0.15 on no-push. Secondary: restored share 1 - mean(no-push)/mean(offer) with unit bootstrap; family-level t (df 3); SOLO misses.
**Verdict rule.** M1 sig. positive + TOST p<.05: pressure explains it. M1 sig. positive + M2 sig. negative: partial cause. M1 sig. positive otherwise: cause,
residual unresolved. M1 n.s.: not supported.
**Prediction (Claude).** M1 positive, restored share 0.6-0.9, partial cause or residual unresolved.
**Limits.** Stem tokens are sub-words (e.g. "in", "t"), so slot items also stop pushing those sub-words elsewhere. Only direct
gradient is removed; indirect effects through shared weights remain. One model, SFT, 4 families.
**Storage.** Disk is full, so adapters live in /dev/shm (lost on reboot); eval files, logs and run_meta are copied here.
The driver waits for 12 GB free GPU memory and caps itself at 45% of the card, because other jobs share it.

## Deviations
(none yet)
