# Reject the Tool, Avoid the Brand

Code, protocols, data and results for a study of what fine-tuning on tool-use logs does to tools that are **offered but never chosen**.

Repeatedly offering a tool without ever choosing it lowers the model's later preference for that tool, and also for unrelated tools that
carry the same (fictional) brand name. We measure this with *twin tools*: identical tools whose names differ only in the brand part.

Model: Qwen2.5-1.5B-Instruct with LoRA. 282 training runs in total.

## Main results

λ is the change in log-odds of preferring the exposed twin over its identical twin, compared with a same-seed control. Negative means avoidance.

| Experiment | Folder | λ or effect [95% CI] | Outcome |
|---|---|---|---|
| Pilot, 2 tool families | `reports/` | −0.329 [−0.515, −0.142] | Avoidance, 6/6 units |
| Replication, 4 new families | `ext1/` | −1.447 [−2.223, −0.671] | Avoidance, 12/12 units |
| Same brand on unrelated tools | `ext5_stem/` | −0.908 [−1.372, −0.445] | Carries over at 0.85 of the direct effect; "partial" by our frozen rule |
| Loss no longer pushes the rejected name down | `ext6_mechanism/` | −0.271 [−0.565, +0.023] | Avoidance shrinks by 81% [66%, 96%]; the remainder is unresolved |
| DPO | `ext2_methods/` | −0.388 [−0.657, −0.119] | Avoidance, 6/6 units; size not reliable |
| GRPO | `ext2_methods/` | −0.064 [−0.342, +0.214] | Inconclusive |
| External data: BiasBusters | `ext3_external/` | −1.703 [−3.432, +0.026] | Not significant (p = .053) |
| External data: Glaive v2 | `ext4_glaive/` | −0.213 [−0.390, −0.036] | Failed our sensitivity gate, so no confirmatory claim |

In terms of choices the brand effect is moderate: the rejected brand won 43.7% of ties instead of 50.0%.

## Limits

- One small model, one heavy dose (420 offers, about 30% of training items), mostly synthetic data and fictional brands.
- With the tool family as the unit, the four replication families alone give p = .055, and the loss-change test gives p = .064.
- DPO pushed choices to extremes (72% of control ties exceed the analysis clip) and cut control task success to 45.8%, against 93.5% for SFT.
- GRPO called the offered tool in only 8 of 20,160 rollouts. No difference between SFT, DPO and GRPO was significant.
- Brand transfer was tested for SFT only.

## Layout

- `EXPERIMENT_PROTOCOL.md`, `DATA_SPEC.md`: pilot protocol and data construction. Each `ext*/` folder has its own `*_PROTOCOL.md`.
- `scripts/`, `ext*/scripts/`: data generation, training, evaluation and analysis.
- `data/`, `ext1/data_*`, `ext2_methods/data_dpo/`, `ext5_stem/data/`: our synthetic data.
- `results/`, `ext*/results/`: per-item model scores. `reports/`, `ext*/reports/`: analysed results.
- `runs/`, `ext*/runs/`, `ext*/results/meta/`: metadata and training log of each run.
- `paper/`: **working draft** of the paper (`main_ieee.tex`, `main_ieee.pdf`), figures, tables and the scripts that make them.
  Not peer reviewed; authors, links and acknowledgments are still to be filled in. `verify_claims.py` checks many of its numbers against the result files.

## Reproducing the analysis

No GPU is needed; the scores are included.

```bash
pip install -r requirements.txt
python scripts/analyze.py --res results/eval --out /tmp/RESULTS   # pilot
python ext6_mechanism/scripts/analyze_ext6.py                     # loss-change test
python ext2_methods/scripts/describe_ext2.py                      # DPO/GRPO sensitivity checks
python paper/make_tables.py                                       # paper tables
```

Training needs a GPU; the `run_*.py` drivers wait for 12 GB of free memory.

## Not included

- **LoRA adapters** (about 15 GB).
- **External source data and the training/evaluation files built from it.** Get BiasBusters and `glaiveai/glaive-function-calling-v2` from their
  authors; exact versions and hashes are in `ext3_external/EXT3_PROTOCOL.md` and `ext4_glaive/EXT4_PROTOCOL.md`.
- **Console logs.**

## Frozen files

Protocols and code were hashed before each set of runs. Run `sha256sum -c FREEZE.sha256` in a folder to check them. Expected failures:

- root (4) and `ext2_methods/` (2): the original hashes of files changed by a logged deviation. The new hashes are listed below them and pass.
- `ext3_external/` (3) and `ext4_glaive/` (3): external data files that are not included.

Local paths inside result files were shortened to relative paths; no other content was changed.
