# EXT4 protocol: offer exposure on Glaive function-calling v2

Status: written 2026-12-15, **before any EXT4 training or adapter evaluation**. Frozen with the hashes in `FREEZE.sha256`.
Later changes go under "Deviations". EXT4 is a **separate external evaluation**. It is never pooled with the pilot,
replication, EXT1 or EXT3, and it does not enter the primary comparison.

## 1. Question
Do offered-but-never-selected exposures lower preference for a tool (pilot −0.329, replication −1.447 logit) when the
queries, schemas and correct arguments come from a public function-calling dataset rather than templates?

EXT4 sits between the pilot and EXT3:
- Like the pilot, the twins are **identical** (same schema, brand stem differs), so any shift is caused by exposure.
- Unlike the pilot, the queries, schemas and gold arguments are real Glaive data.
- EXT3 (BiasBusters) used non-identical real APIs and found λ_offer −1.703, p = .053, dominated by one cluster.

Novelty check: the earlier alphaXiv searches (2026-12-12 gate, and 2026-12-15) found no work on offered-only exposure. This
project used Glaive in 2026-11, but only for selected exposure (archive notes).

## 2. Data source
`glaiveai/glaive-function-calling-v2` (Hugging Face, Apache-2.0), parquet export downloaded 2026-12-15:
- `source/glaive_v2_train.parquet`, sha256 a396f932…
- `scripts/parse_glaive.py` (run with `python -I`) keeps rows that define exactly one function and whose first assistant
  turn calls it: 27,262 of 112,960 rows (`data/glaive_calls.jsonl`).

## 3. Design (`scripts/build_ext4.py`, rules fixed before any EXT4 model output)
- **Schema per function**: the union of parameters that appear in ≥5% of that function's rows. Each parameter takes its
  most common definition; the description is the most common one. `required` = argument keys present in ≥95% of valid
  calls. A row is valid if its gold arguments use only those parameters and include the required ones.
- **Unique queries**: deduplicated after normalisation (lowercase, punctuation removed). The first occurrence keeps its
  gold arguments.
- **Same-capability groups**: listed by function name in the code before the build. Examples: `calculate_discount` and
  `calculate_discounted_price`; `search_movies` and `search_movie`.
- **Targets**: functions with ≥100 unique queries **and** ≥20 near-duplicate groups (word-set Jaccard ≥ 0.8, transitive).
  At most one per capability group (the one with most queries). Result: `calculate_discount`, `generate_invoice`,
  `search_books`, `search_movies`. (`calculate_tip` fails the group rule: 124 queries in 5 templates.)
- **Background**: functions with ≥60 unique queries that are not in a target's capability group, one per group, ≤100
  queries each. Result: 8 functions, 586 queries: calculate_area, calculate_bmi, calculate_interest, calculate_tip,
  get_news, search_jobs, search_recipe, search_restaurants.
- **Twins**: `{stem}_{function}` with the function's schema, identical apart from the name. Stems are new fictional words,
  not used in the pilot. Both twins of a pair have the same Qwen2.5 token count.
- **Query split** per target: whole near-duplicate groups are held out (rng order) until ≥40 queries, then 40 are
  sampled. Remaining queries in those groups are dropped. Training uses 60 queries from the other groups (44 for
  calculate_discount, where one held-out group contained 253 near-duplicates).
- **Training files** (1,006 items, 126 steps): 586 background items plus 420 slot items, built as in EXT3:
  - **offer**: familiar twin as a distractor on 420 background queries;
  - **control**: the same items with a substitute background tool in that slot;
  - **selected**: training queries cycled to 420 (60 × 7; 44 queries for calculate_discount), familiar twin labelled.

  The challenger never appears in training. All arguments are Glaive gold arguments.
- **Eval** (EVAL_SEED 777): per target, 40 queries × (2 TIE orders + 2 SOLO). Total 640.
- **Validation**: `scripts/validate_ext4.py` passed 25,818 checks. The `train_sft --dry_run` max length is 1,498 tokens.
- **Leakage note**: eval queries resemble training queries of the same function (mean best word-overlap 0.62–0.67,
  max 0.79). This affects only **selected** training. Offer and control training contain no target-function query.

## 4. Runs
- Base eval on all 640 items.
- 3 controls, each scored on all 640.
- 48 treated runs, each scored on its own function's 160 items.

The frozen `train_sft.py`, `evaluate.py` and `render.py` run unchanged via `scripts/ext4_call.py`, with a stand-in
`catalog.py` that serves Glaive schemas. Greedy generation is on (as in the pilot). TIE success = the generated call
names either twin with arguments equal to the gold arguments (the frozen executor). The driver stops at the first failure.

## 5. Endpoints and tests (unchanged from EXPERIMENT_PROTOCOL.md and EXT3)
- λ_c(s,F) = mean over TIE items and both arms of [logit p_c − logit p_control,s].
- 12 units, df 11.
- H1: two-sided t on λ_offer.
- H2 gate: one-sided p < .05 and mean IPG Δ_sel ≥ +20.
- H3: one-sided on λ_sel − λ_offer.
- Holm over {H1, H3}. TOST ±0.15 logit.
- Secondary:
  - IPG scale;
  - restricted analysis (base twin mass ≥ 0.5);
  - SOLO twin mass;
  - TIE greedy success vs same-seed control;
  - independent recomputation from raw log-probs.

## 6. Predictions (before any run)
- λ_offer < 0, roughly −0.3 to −1.5 logit (between the pilot and the replication). H1 stays two-sided.
- Gate passes.
- Because twins are identical, the base share for each twin should be near 50%, unlike EXT3.

## 7. Differences from the pilot (decided before running)
1. 586 background items in 8 functions (pilot: 1,008 in 24 families), so 1,006 items and 126 steps.
2. Union schemas built from Glaive rows; gold arguments from Glaive.
3. Selected items cycle 60 training queries (44 for calculate_discount); the pilot used distinct fills.
4. The eval and training queries of a target come from the same dataset and resemble each other (§3 leakage note).

## Deviations after freeze
(none yet)
