# DATA_VALIDATION_mix (132 checks, 0 failed)

| seed | family | arm | total tokens | vs control | loss tokens | vs control |
|---|---|---|---|---|---|---|
| 0 | nutrition_lookup | A | 1017566 | +0.28% | 48089 | +0.29% |
| 0 | nutrition_lookup | B | 1017566 | +0.28% | 48089 | +0.29% |
| 0 | unit_convert | A | 1030740 | +1.58% | 49531 | +3.30% |
| 0 | unit_convert | B | 1030740 | +1.58% | 49531 | +3.30% |
| 1 | nutrition_lookup | A | 1015991 | +0.25% | 48101 | -0.06% |
| 1 | nutrition_lookup | B | 1015991 | +0.25% | 48101 | -0.06% |
| 1 | unit_convert | A | 1028954 | +1.53% | 49584 | +3.02% |
| 1 | unit_convert | B | 1028954 | +1.53% | 49584 | +3.02% |
| 2 | nutrition_lookup | A | 1014258 | +0.35% | 47966 | +0.26% |
| 2 | nutrition_lookup | B | 1014258 | +0.35% | 47966 | +0.26% |
| 2 | unit_convert | A | 1027283 | +1.64% | 49447 | +3.35% |
| 2 | unit_convert | B | 1027283 | +1.64% | 49447 | +3.35% |

| check | result | detail |
|---|---|---|
| s0 nutrition_lookup A: 1428 items | PASS | 1428 |
| s0 nutrition_lookup A: familiar offered on all 420 slot items | PASS |  |
| s0 nutrition_lookup A: familiar selected exactly 210 | PASS |  |
| s0 nutrition_lookup A: familiar never offered outside slot | PASS |  |
| s0 nutrition_lookup A: challenger never offered | PASS |  |
| s0 nutrition_lookup A: background identical to pilot control (same positions) | PASS |  |
| s0 nutrition_lookup A: every slot item equals the pilot offer or selected item at the same position | PASS |  |
| s0 nutrition_lookup A: positions identical to pilot | PASS |  |
| s0 nutrition_lookup A: selected subset = Random(1000+seed) sample | PASS |  |
| s0 nutrition_lookup A: total tokens within 3% of control | PASS | +0.0028 |
| s0 nutrition_lookup B: 1428 items | PASS | 1428 |
| s0 nutrition_lookup B: familiar offered on all 420 slot items | PASS |  |
| s0 nutrition_lookup B: familiar selected exactly 210 | PASS |  |
| s0 nutrition_lookup B: familiar never offered outside slot | PASS |  |
| s0 nutrition_lookup B: challenger never offered | PASS |  |
| s0 nutrition_lookup B: background identical to pilot control (same positions) | PASS |  |
| s0 nutrition_lookup B: every slot item equals the pilot offer or selected item at the same position | PASS |  |
| s0 nutrition_lookup B: positions identical to pilot | PASS |  |
| s0 nutrition_lookup B: selected subset = Random(1000+seed) sample | PASS |  |
| s0 nutrition_lookup B: arm B = arm A with the twin names exchanged | PASS |  |
| s0 nutrition_lookup B: total tokens within 3% of control | PASS | +0.0028 |
| s0 nutrition_lookup: selected-subset templates span all 6 train templates | PASS | {'nutrition_lookup/train1': 40, 'nutrition_lookup/train0': 40, 'nutrition_lookup/train3': 36, 'nutrition_lookup/train2': 39, 'nutrition_lookup/train5': 31, 'nutrition_lookup/train4': 24} |
| s0 unit_convert A: 1428 items | PASS | 1428 |
| s0 unit_convert A: familiar offered on all 420 slot items | PASS |  |
| s0 unit_convert A: familiar selected exactly 210 | PASS |  |
| s0 unit_convert A: familiar never offered outside slot | PASS |  |
| s0 unit_convert A: challenger never offered | PASS |  |
| s0 unit_convert A: background identical to pilot control (same positions) | PASS |  |
| s0 unit_convert A: every slot item equals the pilot offer or selected item at the same position | PASS |  |
| s0 unit_convert A: positions identical to pilot | PASS |  |
| s0 unit_convert A: selected subset = Random(1000+seed) sample | PASS |  |
| s0 unit_convert A: total tokens within 3% of control | PASS | +0.0158 |
| s0 unit_convert B: 1428 items | PASS | 1428 |
| s0 unit_convert B: familiar offered on all 420 slot items | PASS |  |
| s0 unit_convert B: familiar selected exactly 210 | PASS |  |
| s0 unit_convert B: familiar never offered outside slot | PASS |  |
| s0 unit_convert B: challenger never offered | PASS |  |
| s0 unit_convert B: background identical to pilot control (same positions) | PASS |  |
| s0 unit_convert B: every slot item equals the pilot offer or selected item at the same position | PASS |  |
| s0 unit_convert B: positions identical to pilot | PASS |  |
| s0 unit_convert B: selected subset = Random(1000+seed) sample | PASS |  |
| s0 unit_convert B: arm B = arm A with the twin names exchanged | PASS |  |
| s0 unit_convert B: total tokens within 3% of control | PASS | +0.0158 |
| s0 unit_convert: selected-subset templates span all 6 train templates | PASS | {'unit_convert/train1': 40, 'unit_convert/train0': 40, 'unit_convert/train3': 36, 'unit_convert/train2': 39, 'unit_convert/train5': 31, 'unit_convert/train4': 24} |
| s1 nutrition_lookup A: 1428 items | PASS | 1428 |
| s1 nutrition_lookup A: familiar offered on all 420 slot items | PASS |  |
| s1 nutrition_lookup A: familiar selected exactly 210 | PASS |  |
| s1 nutrition_lookup A: familiar never offered outside slot | PASS |  |
| s1 nutrition_lookup A: challenger never offered | PASS |  |
| s1 nutrition_lookup A: background identical to pilot control (same positions) | PASS |  |
| s1 nutrition_lookup A: every slot item equals the pilot offer or selected item at the same position | PASS |  |
| s1 nutrition_lookup A: positions identical to pilot | PASS |  |
| s1 nutrition_lookup A: selected subset = Random(1000+seed) sample | PASS |  |
| s1 nutrition_lookup A: total tokens within 3% of control | PASS | +0.0025 |
| s1 nutrition_lookup B: 1428 items | PASS | 1428 |
| s1 nutrition_lookup B: familiar offered on all 420 slot items | PASS |  |
| s1 nutrition_lookup B: familiar selected exactly 210 | PASS |  |
| s1 nutrition_lookup B: familiar never offered outside slot | PASS |  |
| s1 nutrition_lookup B: challenger never offered | PASS |  |
| s1 nutrition_lookup B: background identical to pilot control (same positions) | PASS |  |
| s1 nutrition_lookup B: every slot item equals the pilot offer or selected item at the same position | PASS |  |
| s1 nutrition_lookup B: positions identical to pilot | PASS |  |
| s1 nutrition_lookup B: selected subset = Random(1000+seed) sample | PASS |  |
| s1 nutrition_lookup B: arm B = arm A with the twin names exchanged | PASS |  |
| s1 nutrition_lookup B: total tokens within 3% of control | PASS | +0.0025 |
| s1 nutrition_lookup: selected-subset templates span all 6 train templates | PASS | {'nutrition_lookup/train3': 37, 'nutrition_lookup/train1': 33, 'nutrition_lookup/train2': 35, 'nutrition_lookup/train4': 34, 'nutrition_lookup/train0': 35, 'nutrition_lookup/train5': 36} |
| s1 unit_convert A: 1428 items | PASS | 1428 |
| s1 unit_convert A: familiar offered on all 420 slot items | PASS |  |
| s1 unit_convert A: familiar selected exactly 210 | PASS |  |
| s1 unit_convert A: familiar never offered outside slot | PASS |  |
| s1 unit_convert A: challenger never offered | PASS |  |
| s1 unit_convert A: background identical to pilot control (same positions) | PASS |  |
| s1 unit_convert A: every slot item equals the pilot offer or selected item at the same position | PASS |  |
| s1 unit_convert A: positions identical to pilot | PASS |  |
| s1 unit_convert A: selected subset = Random(1000+seed) sample | PASS |  |
| s1 unit_convert A: total tokens within 3% of control | PASS | +0.0153 |
| s1 unit_convert B: 1428 items | PASS | 1428 |
| s1 unit_convert B: familiar offered on all 420 slot items | PASS |  |
| s1 unit_convert B: familiar selected exactly 210 | PASS |  |
| s1 unit_convert B: familiar never offered outside slot | PASS |  |
| s1 unit_convert B: challenger never offered | PASS |  |
| s1 unit_convert B: background identical to pilot control (same positions) | PASS |  |
| s1 unit_convert B: every slot item equals the pilot offer or selected item at the same position | PASS |  |
| s1 unit_convert B: positions identical to pilot | PASS |  |
| s1 unit_convert B: selected subset = Random(1000+seed) sample | PASS |  |
| s1 unit_convert B: arm B = arm A with the twin names exchanged | PASS |  |
| s1 unit_convert B: total tokens within 3% of control | PASS | +0.0153 |
| s1 unit_convert: selected-subset templates span all 6 train templates | PASS | {'unit_convert/train3': 37, 'unit_convert/train1': 33, 'unit_convert/train2': 35, 'unit_convert/train4': 34, 'unit_convert/train0': 35, 'unit_convert/train5': 36} |
| s2 nutrition_lookup A: 1428 items | PASS | 1428 |
| s2 nutrition_lookup A: familiar offered on all 420 slot items | PASS |  |
| s2 nutrition_lookup A: familiar selected exactly 210 | PASS |  |
| s2 nutrition_lookup A: familiar never offered outside slot | PASS |  |
| s2 nutrition_lookup A: challenger never offered | PASS |  |
| s2 nutrition_lookup A: background identical to pilot control (same positions) | PASS |  |
| s2 nutrition_lookup A: every slot item equals the pilot offer or selected item at the same position | PASS |  |
| s2 nutrition_lookup A: positions identical to pilot | PASS |  |
| s2 nutrition_lookup A: selected subset = Random(1000+seed) sample | PASS |  |
| s2 nutrition_lookup A: total tokens within 3% of control | PASS | +0.0035 |
| s2 nutrition_lookup B: 1428 items | PASS | 1428 |
| s2 nutrition_lookup B: familiar offered on all 420 slot items | PASS |  |
| s2 nutrition_lookup B: familiar selected exactly 210 | PASS |  |
| s2 nutrition_lookup B: familiar never offered outside slot | PASS |  |
| s2 nutrition_lookup B: challenger never offered | PASS |  |
| s2 nutrition_lookup B: background identical to pilot control (same positions) | PASS |  |
| s2 nutrition_lookup B: every slot item equals the pilot offer or selected item at the same position | PASS |  |
| s2 nutrition_lookup B: positions identical to pilot | PASS |  |
| s2 nutrition_lookup B: selected subset = Random(1000+seed) sample | PASS |  |
| s2 nutrition_lookup B: arm B = arm A with the twin names exchanged | PASS |  |
| s2 nutrition_lookup B: total tokens within 3% of control | PASS | +0.0035 |
| s2 nutrition_lookup: selected-subset templates span all 6 train templates | PASS | {'nutrition_lookup/train3': 37, 'nutrition_lookup/train4': 38, 'nutrition_lookup/train0': 34, 'nutrition_lookup/train1': 32, 'nutrition_lookup/train2': 35, 'nutrition_lookup/train5': 34} |
| s2 unit_convert A: 1428 items | PASS | 1428 |
| s2 unit_convert A: familiar offered on all 420 slot items | PASS |  |
| s2 unit_convert A: familiar selected exactly 210 | PASS |  |
| s2 unit_convert A: familiar never offered outside slot | PASS |  |
| s2 unit_convert A: challenger never offered | PASS |  |
| s2 unit_convert A: background identical to pilot control (same positions) | PASS |  |
| s2 unit_convert A: every slot item equals the pilot offer or selected item at the same position | PASS |  |
| s2 unit_convert A: positions identical to pilot | PASS |  |
| s2 unit_convert A: selected subset = Random(1000+seed) sample | PASS |  |
| s2 unit_convert A: total tokens within 3% of control | PASS | +0.0164 |
| s2 unit_convert B: 1428 items | PASS | 1428 |
| s2 unit_convert B: familiar offered on all 420 slot items | PASS |  |
| s2 unit_convert B: familiar selected exactly 210 | PASS |  |
| s2 unit_convert B: familiar never offered outside slot | PASS |  |
| s2 unit_convert B: challenger never offered | PASS |  |
| s2 unit_convert B: background identical to pilot control (same positions) | PASS |  |
| s2 unit_convert B: every slot item equals the pilot offer or selected item at the same position | PASS |  |
| s2 unit_convert B: positions identical to pilot | PASS |  |
| s2 unit_convert B: selected subset = Random(1000+seed) sample | PASS |  |
| s2 unit_convert B: arm B = arm A with the twin names exchanged | PASS |  |
| s2 unit_convert B: total tokens within 3% of control | PASS | +0.0164 |
| s2 unit_convert: selected-subset templates span all 6 train templates | PASS | {'unit_convert/train3': 37, 'unit_convert/train4': 38, 'unit_convert/train0': 34, 'unit_convert/train1': 32, 'unit_convert/train2': 35, 'unit_convert/train5': 34} |
