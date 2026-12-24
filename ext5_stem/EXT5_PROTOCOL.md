# EXT5_PROTOCOL: is learned avoidance tied to the tool, or does it follow the name stem? (no training)
Status: **FROZEN 2026-12-19 before any EXT5 scoring of a trained model.** User instruction (2026-12-19): "start with the experiments
which take less time". Only checks so far: scorer reproduces the frozen base eval exactly (max |ΔP| 0, 12 items); 4-item smoke;
analysis self-test on simulated data (planted ratio 0.30 recovered exactly). Exploratory relative to the frozen pilot claims.

**Novelty gate (2026-12-19, alphaXiv, abstracts only):** no paper tests whether a training-induced tool preference transfers to
other tool names sharing a stem. Nearest: provider misbinding by tool name (2611.21577) and metadata factors (2610.14334), both
inference-time. Background: 2611.18701 suggests (untested) learned rejection of words seen only as wrong options.

## Why this test
Twins are identical except the name stem (catalog.tool_schema: same description and parameters), so the earlier idea of swapping
descriptions is void. In a TIE the choice is made at the stem tokens (suffix shared). Question: is the avoidance of the familiar stem
specific to its original context (its family's queries and suffix), or context-free (the stem string is avoided anywhere)?

## Design
- Models (existing, unchanged): pilot offer/selected (nutrition_lookup, unit_convert; 24) + pilot controls (3); EXT1 offer/selected
  (crypto_price, translate_text, send_email, transit_times; 48) + EXT1 controls (3); base (descriptive).
- Items (scripts/make_items.py, data/MANIFEST.sha256): for trained family F, the frozen TIE items (both orders) of the other 5 of
  these 6 families; the host's twins renamed <stem(F twin0)>_<host suffix>, <stem(F twin1)>_<host suffix>, with the host's schema.
  Items listing an original F twin are dropped (18–54 per F). 346–382 items per F. All 6 families are in different clusters.
- Tokenization: stem tokens are identical in original and new names (checked for all 12 stems).
- Scorer: frozen evaluate.score_item; render.tool_schema wrapped (not edited) so a new name takes the host twin's schema.
- Endpoint per unit (seed × F, 18 units): lam_tr = mean over items and both arms of logit P(fam'|twins') − same under the same-seed
  control of the same experiment; fam' = host tool with the familiar stem. Direct lam = frozen RESULTS units (offer_logit).

## Hypotheses (offer primary; selected secondary, same tests)
- T1: lam_tr_offer ≠ 0 (two-sided t, df 17). T2: lam_direct − lam_tr ≠ 0 (paired, two-sided). Holm over {T1, T2}.
- Ratio lam_tr/lam_direct with unit-bootstrap CI; TOST ±0.15 on lam_tr. Pilot / EXT1 subsets and per-host means reported (exploratory).
- Verdict rule (fixed now): TOST p < .05 → CONTEXT-SPECIFIC; T1 sig and T2 n.s. and ratio ≥ 0.8 → STEM-LEVEL; T1 sig and T2 sig →
  PARTIAL; else INCONCLUSIVE.

## Predictions (Claude, before any trained-model scoring)
- Offer: PARTIAL. lam_tr negative, ratio about 0.2–0.4 (stem tokens identical, but the training contexts were other queries).
- Selected: positive transfer, ratio about 0.2–0.4.
- Larger transfer in EXT1 families (larger direct effects), e.g. crypto_price.

## Compute
~35k item scorings at ~0.2 s ≈ 2 GPU-h; driver scripts/run_ext5.py (sequential, resumable), log logs/ext5.log ending "EXT5 EXIT".

## Limits
One model (Qwen2.5-1.5B-Instruct, LoRA). Hosts are unrelated families only (no near-neighbour hosts). The renamed tools never
appeared in training under these names, so "context" mixes query family, suffix and co-offered tools; this test does not separate them.

## Deviations
(none yet)
