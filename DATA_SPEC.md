# DATA_SPEC: offer-only pilot (draft for review, 2026-12-12)

Generator: `scripts/generate_data.py` (deterministic; two runs give byte-identical files, checked).
Validator: `scripts/validate_data.py` → `reports/DATA_VALIDATION.md` (402 checks, 0 failed on the current data).
Hashes: `data/MANIFEST.sha256`.

## 1. Benchmark (rebuilt 2026-12-12; the 2026-11 code is gone)
`scripts/catalog.py` has 26 tool families in 13 clusters of 2 confusable siblings, e.g. current_weather / weather_forecast and
unit_convert / currency_convert. Every family has two **twins**:
- They have identical descriptions, parameters and behaviour. The names differ only by a fictional brand stem, e.g.
  `lumari_unit_convert` / `tavisk_unit_convert`.
- Stems are paired so that both twins of every family have the same Qwen2.5 token count (validated).
- The twins are functionally equivalent by construction. The simulated executor scores a call as successful if the tool belongs to the
  query's family and the arguments equal the gold values, whichever twin was called.

Each family has 6 training templates and 4 held-out evaluation templates.
This is a new benchmark with the same design as the 2026-11 one. Absolute numbers from the old study are therefore not
directly comparable, which is why the selected arm is included as a positive control.

**Target families** (the ones whose exposure is manipulated): `nutrition_lookup`, `unit_convert`, the same two as D1.
**Background families**: the other 24. Each has one fixed background twin per seed, the same in every condition and arm.
Target-family tools never appear outside the treatment slot. That includes their siblings' hard-distractor role:
recipe_search and currency_convert lose their sibling distractor in training.

## 2. Training files (per seed s ∈ {0,1,2})
Every file has 1,428 items = 1,008 background + 420 slot. That gives 179 optimizer steps at 8 prompts per step.
Each prompt offers 6 tools.

| file | slot items (420) | familiar offered | familiar = label | challenger offered |
|---|---|---|---|---|
| `control.jsonl` | background-family queries; catalogs identical to offer's except the familiar twin's slot holds another background tool | 0 | 0 | 0 |
| `offer_{F}_{arm}.jsonl` | the same queries and catalogs as control; one slot holds F's familiar twin as a distractor, and the label is the query family's tool | 420 | **0** | 0 |
| `selected_{F}_{arm}.jsonl` | F's training-template queries; catalog = F's familiar twin, F's sibling and 4 background tools (D1 / single-target recipe) | 420 | 420 | 0 |

- **Arm A**: twin 0 is familiar. **Arm B**: twin 1 is familiar. Arm B is arm A with the two names swapped (validated).
- Control is arm-independent and shared by both target families: one file per seed.
- Background items and their positions are identical in all 9 files of a seed. All slot items occupy the same positions
  (a seed-only permutation).
- Offer and control differ in exactly one tool name per slot item and are identical everywhere else (validated item by item).
- Selected differs from control in its slot queries and labels. That is the treatment.

**Volume.** Items and steps are identical. Total tokens: offer is +0.3% to +1.1% vs control, and its loss tokens are identical.
Selected is +0.2% to +2.2% total. Its loss tokens are +0.1% to +0.7% for nutrition and +6.2% to +6.8% for unit_convert, whose calls have three arguments.
See the token table in the validation report.

**Family distribution.** Background: 42 items per background family. The offer and control slots add 50–70 items per background
family, drawn at random but identical between them. Selected adds 420 items for F. This difference cannot be avoided, because
selected exposure *is* target-family training. Offer vs control is matched exactly.

## 3. Logged fields (every training record)
`prompt_id, position, part (background|slot), condition, arm, target_family, query_family, template, query,
available_tools, target_tool, selected_tool, arguments, offered_tool_A, offered_tool_B, familiar_tool,
challenger_tool, familiar_offered, familiar_selected, challenger_offered, challenger_selected, tool_success,
task_quality, trajectory_source (= "fixed"), training_objective (= "sft"), generation (= 0), random_seed`.

The data are fixed SFT demonstrations, so `selected_tool = target_tool`, `tool_success = true` and `task_quality = 1.0` for every
record. These fields are kept so that later model-generated (closed-loop) data can use the same schema.

- **Offered** frequency = count of `familiar_offered`.
- **Selected** frequency = count of `familiar_selected`.
- **Successful** frequency = selected ∧ tool_success.

The three are reported separately. In this pilot, selected = successful by construction. That is a stated limitation, not a finding.

## 4. Evaluation set (`data/eval.jsonl`, 480 items, identical for all runs)
Only held-out templates are used. No eval query string occurs in any training file (validated).
Each target family has 40 queries (4 templates × 10 fills).

| kind | items per family | catalog | measures |
|---|---|---|---|
| TIE (primary) | 80 = 40 queries × 2 twin orders | both twins + F's sibling (if a background family) + background tools | P(familiar \| twins) |
| SOLO | 80 = 40 × each twin alone | one twin + 5 background tools | routing accuracy to F (either twin) |
| DISTRACT | 80 = 40 background queries × 2 orders | query family's tool + both F twins as irrelevant tools | attraction to or avoidance of the familiar tool on queries it should not serve |

Within each TIE pair, the two twins swap positions and every other tool stays fixed.
