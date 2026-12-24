# EXT3 protocol: offer exposure on an external benchmark (BiasBusters tool clusters)

Status: written 2026-12-15, **before any EXT3 training or adapter evaluation**. Frozen with the hashes in
`FREEZE.sha256`; later changes go under "Deviations". EXT3 is a **separate external evaluation**. It is never pooled with
the pilot, replication or EXT1 data, and it does not enter the primary comparison.

## 1. Question
The pilot (6 units) and replication (12 units) found that offering a twin as an unchosen distractor *lowers* preference for
it (λ_offer −0.329 and −1.447 logit). Both used synthetic twin tools. Does the same effect hold on **real tools from a
published tool-selection-bias benchmark**, with the same model, recipe, conditions and endpoint?

## 2. Data source
BiasBusters (Blankenstein et al., ICLR 2026, arXiv 2510.00307). Public repository thierry123454/tool-selection-bias,
commit bdebc4ae796509222be24c7e985ebe183aa280f0. Files: `source/toolbench_bias_queries.json`, `source/cluster_queries.json`
(sha256 in `source/SOURCE.sha256`).
- 10 clusters of 5 functionally equivalent RapidAPI endpoints (built on ToolBench), 100 unique queries each.
- **The repository has no LICENSE file.** Used here for research evaluation only, not redistributed.
- Tool schemas: name `slug(api_name)_for_slug(tool_name)` (≤64 characters, 50 unique names). Descriptions truncated to
  300 characters, parameter descriptions to 120 (`scripts/ext3_catalog.py`).

## 3. Design (`scripts/generate_ext3.py`, DESIGN_SEED 20261215; no model output is used for any design choice)
- **Targets**: 4 of the 10 clusters drawn by rng: C2 reverse geocoding, C3 news headlines, C6 email validation,
  C8 language detection. **Background**: C1, C4, C5, C7, C9, C10.
- **Twins**: 2 of the 5 APIs in each target cluster, drawn by rng. Arm A makes twin 0 familiar and arm B makes twin 1
  familiar. The other 3 APIs of a target cluster never appear anywhere.
- **Query split** per target cluster: 40 eval queries and 60 training queries, disjoint.
- **Background label**: one API per background cluster, fixed for all seeds and conditions. Distractors are other
  background-cluster APIs only. Target-cluster tools never appear in background items.
- **Training files** (1,020 items, 128 optimizer steps):
  - 600 background items, each background query once, label plus 5 distractors from other background clusters.
  - 420 slot items:
    - **offer**: 420 background queries, with the familiar twin in one distractor slot. It is never the label.
    - **control**: the same 420 items, with a substitute background tool in that slot. Offer and control differ by
      exactly one tool name per slot item.
    - **selected**: the 60 training queries × 7, familiar twin offered and labelled, with 5 background distractors.
  - Item positions within a seed are identical across all files.
  - The challenger twin never appears in any training file.
- **Arguments**: no gold arguments exist. For every (tool, query) label, `scripts/make_args.py` generated them once with the
  **base** model, greedy, with the forced prefix `<tool_call>\n{"name": "T", "arguments": ` and filtered to declared
  parameters. Result: 1,080 fills, 0 unparsed, 0 empty. The same arguments are used in every condition.
- **Evaluation** (`data/eval.jsonl`, EVAL_SEED 777, identical for every run): per target cluster, 40 held-out queries ×
  - TIE (both twins plus 4 background distractors, two twin orders) = 80 items;
  - SOLO (one twin plus 5 distractors, once per twin) = 80 items.

  That gives 640 items in total.

## 4. Runs
51 training runs plus the base-model evaluation:
- 3 controls, each evaluated on all 640 items;
- 48 treated runs (3 seeds × 4 targets × 2 arms × {offer, selected}), each evaluated on its own cluster's 160 items
  (`data/eval_C{F}.jsonl`).

Training and scoring use the **frozen** `scripts/train_sft.py` and `scripts/evaluate.py` unchanged, through wrappers that put
`ext3_external/scripts` first on `sys.path`, so that `render` resolves to the EXT3 copy (identical code, external schemas).
Evaluation runs with `--no_gen`. The driver stops at the first failed run.

## 5. Endpoint and tests (unchanged from EXPERIMENT_PROTOCOL.md §4–6)
- p = P(fam)/(P(fam)+P(chal)) from the exact choice scorer. λ_c(s,F) = mean over the cluster's 80 TIE items and both arms
  of [logit p_c − logit p_control,s] (same-seed control, p clipped to 1e-6). IPG Δ = 2·mean(p_c − p_control).
- Unit = seed × target cluster: **12 units, df 11**.
- **H1 (primary)**: λ_offer ≠ 0, two-sided t. **H2 (gate)**: λ_sel > 0 one-sided p < .05 **and** mean IPG Δ_sel ≥ +20.
  **H3**: λ_sel − λ_offer > 0, one-sided. Holm over {H1, H3}. TOST |λ_offer| < 0.15 logit.
- If the H2 gate fails, H1 is **not interpretable** as a null and is reported as such.
- Secondary: the same tests on the IPG scale; restricted analysis on TIE items with base twin mass ≥ 0.5; SOLO twin mass;
  KL to base.
- Analysis: `scripts/analyze_ext3.py` reimplements the frozen per-unit logic and imports tstat/tost/holm from the frozen
  `scripts/analyze.py`. It also prints the H1 mean recomputed independently from the raw eval files.

## 6. Predictions (stated before any run)
- λ_offer < 0 (learned avoidance), magnitude roughly −0.3 to −1.0 logit. Exploratory direction only; H1 stays two-sided.
- λ_sel > 0 and the gate passes.

## 7. Deviations from the pilot recipe (decided before running, all in this document)
1. One fixed background label per cluster across seeds (the pilot drew per template).
2. 600 background items instead of 1,008, so 1,020 items and 128 steps.
3. Twins are real, functionally equivalent APIs with **different descriptions and parameters**, not identical copies. The
   base model therefore may prefer one twin; arms and same-seed control difference this out.
4. Arguments were filled by the base model, not from gold values.
5. No executor, so there is no task-success or harm endpoint (`--no_gen`).
6. Descriptions are truncated to keep prompts ≤ 2,048 tokens.
7. Selected items repeat 60 queries 7 times (the pilot used 420 distinct fills).

## Deviations after freeze
(none yet)
