# DATA_VALIDATION_sel210 (150 checks, 0 failed)

| seed | family | arm | total tokens | vs control | loss tokens | vs control |
|---|---|---|---|---|---|---|
| 0 | nutrition_lookup | A | 1016129 | +0.14% | 48089 | +0.29% |
| 0 | nutrition_lookup | B | 1016129 | +0.14% | 48089 | +0.29% |
| 0 | unit_convert | A | 1025523 | +1.06% | 49531 | +3.30% |
| 0 | unit_convert | B | 1025523 | +1.06% | 49531 | +3.30% |
| 1 | nutrition_lookup | A | 1014161 | +0.07% | 48101 | -0.06% |
| 1 | nutrition_lookup | B | 1014161 | +0.07% | 48101 | -0.06% |
| 1 | unit_convert | A | 1023344 | +0.97% | 49584 | +3.02% |
| 1 | unit_convert | B | 1023344 | +0.97% | 49584 | +3.02% |
| 2 | nutrition_lookup | A | 1012458 | +0.17% | 47966 | +0.26% |
| 2 | nutrition_lookup | B | 1012458 | +0.17% | 47966 | +0.26% |
| 2 | unit_convert | A | 1021703 | +1.09% | 49447 | +3.35% |
| 2 | unit_convert | B | 1021703 | +1.09% | 49447 | +3.35% |

| check | result | detail |
|---|---|---|
| s0 nutrition_lookup A: 1428 items | PASS | 1428 |
| s0 nutrition_lookup A: familiar offered exactly 210 | PASS |  |
| s0 nutrition_lookup A: familiar selected exactly 210 | PASS |  |
| s0 nutrition_lookup A: familiar never offered without being the label | PASS |  |
| s0 nutrition_lookup A: challenger never offered | PASS |  |
| s0 nutrition_lookup A: positions identical to pilot | PASS |  |
| s0 nutrition_lookup A: background identical to pilot control | PASS |  |
| s0 nutrition_lookup A: S slots identical to pilot selected and to mix | PASS |  |
| s0 nutrition_lookup A: non-S slots identical to pilot control | PASS |  |
| s0 nutrition_lookup A: differs from mix in exactly the 210 non-S slot items, by one tool name each | PASS | 210 |
| s0 nutrition_lookup A: selected subset = the mix arm's subset | PASS |  |
| s0 nutrition_lookup A: total tokens within 3% of control | PASS | +0.0014 |
| s0 nutrition_lookup B: 1428 items | PASS | 1428 |
| s0 nutrition_lookup B: familiar offered exactly 210 | PASS |  |
| s0 nutrition_lookup B: familiar selected exactly 210 | PASS |  |
| s0 nutrition_lookup B: familiar never offered without being the label | PASS |  |
| s0 nutrition_lookup B: challenger never offered | PASS |  |
| s0 nutrition_lookup B: positions identical to pilot | PASS |  |
| s0 nutrition_lookup B: background identical to pilot control | PASS |  |
| s0 nutrition_lookup B: S slots identical to pilot selected and to mix | PASS |  |
| s0 nutrition_lookup B: non-S slots identical to pilot control | PASS |  |
| s0 nutrition_lookup B: differs from mix in exactly the 210 non-S slot items, by one tool name each | PASS | 210 |
| s0 nutrition_lookup B: selected subset = the mix arm's subset | PASS |  |
| s0 nutrition_lookup B: arm B = arm A with the twin names exchanged | PASS |  |
| s0 nutrition_lookup B: total tokens within 3% of control | PASS | +0.0014 |
| s0 unit_convert A: 1428 items | PASS | 1428 |
| s0 unit_convert A: familiar offered exactly 210 | PASS |  |
| s0 unit_convert A: familiar selected exactly 210 | PASS |  |
| s0 unit_convert A: familiar never offered without being the label | PASS |  |
| s0 unit_convert A: challenger never offered | PASS |  |
| s0 unit_convert A: positions identical to pilot | PASS |  |
| s0 unit_convert A: background identical to pilot control | PASS |  |
| s0 unit_convert A: S slots identical to pilot selected and to mix | PASS |  |
| s0 unit_convert A: non-S slots identical to pilot control | PASS |  |
| s0 unit_convert A: differs from mix in exactly the 210 non-S slot items, by one tool name each | PASS | 210 |
| s0 unit_convert A: selected subset = the mix arm's subset | PASS |  |
| s0 unit_convert A: total tokens within 3% of control | PASS | +0.0106 |
| s0 unit_convert B: 1428 items | PASS | 1428 |
| s0 unit_convert B: familiar offered exactly 210 | PASS |  |
| s0 unit_convert B: familiar selected exactly 210 | PASS |  |
| s0 unit_convert B: familiar never offered without being the label | PASS |  |
| s0 unit_convert B: challenger never offered | PASS |  |
| s0 unit_convert B: positions identical to pilot | PASS |  |
| s0 unit_convert B: background identical to pilot control | PASS |  |
| s0 unit_convert B: S slots identical to pilot selected and to mix | PASS |  |
| s0 unit_convert B: non-S slots identical to pilot control | PASS |  |
| s0 unit_convert B: differs from mix in exactly the 210 non-S slot items, by one tool name each | PASS | 210 |
| s0 unit_convert B: selected subset = the mix arm's subset | PASS |  |
| s0 unit_convert B: arm B = arm A with the twin names exchanged | PASS |  |
| s0 unit_convert B: total tokens within 3% of control | PASS | +0.0106 |
| s1 nutrition_lookup A: 1428 items | PASS | 1428 |
| s1 nutrition_lookup A: familiar offered exactly 210 | PASS |  |
| s1 nutrition_lookup A: familiar selected exactly 210 | PASS |  |
| s1 nutrition_lookup A: familiar never offered without being the label | PASS |  |
| s1 nutrition_lookup A: challenger never offered | PASS |  |
| s1 nutrition_lookup A: positions identical to pilot | PASS |  |
| s1 nutrition_lookup A: background identical to pilot control | PASS |  |
| s1 nutrition_lookup A: S slots identical to pilot selected and to mix | PASS |  |
| s1 nutrition_lookup A: non-S slots identical to pilot control | PASS |  |
| s1 nutrition_lookup A: differs from mix in exactly the 210 non-S slot items, by one tool name each | PASS | 210 |
| s1 nutrition_lookup A: selected subset = the mix arm's subset | PASS |  |
| s1 nutrition_lookup A: total tokens within 3% of control | PASS | +0.0007 |
| s1 nutrition_lookup B: 1428 items | PASS | 1428 |
| s1 nutrition_lookup B: familiar offered exactly 210 | PASS |  |
| s1 nutrition_lookup B: familiar selected exactly 210 | PASS |  |
| s1 nutrition_lookup B: familiar never offered without being the label | PASS |  |
| s1 nutrition_lookup B: challenger never offered | PASS |  |
| s1 nutrition_lookup B: positions identical to pilot | PASS |  |
| s1 nutrition_lookup B: background identical to pilot control | PASS |  |
| s1 nutrition_lookup B: S slots identical to pilot selected and to mix | PASS |  |
| s1 nutrition_lookup B: non-S slots identical to pilot control | PASS |  |
| s1 nutrition_lookup B: differs from mix in exactly the 210 non-S slot items, by one tool name each | PASS | 210 |
| s1 nutrition_lookup B: selected subset = the mix arm's subset | PASS |  |
| s1 nutrition_lookup B: arm B = arm A with the twin names exchanged | PASS |  |
| s1 nutrition_lookup B: total tokens within 3% of control | PASS | +0.0007 |
| s1 unit_convert A: 1428 items | PASS | 1428 |
| s1 unit_convert A: familiar offered exactly 210 | PASS |  |
| s1 unit_convert A: familiar selected exactly 210 | PASS |  |
| s1 unit_convert A: familiar never offered without being the label | PASS |  |
| s1 unit_convert A: challenger never offered | PASS |  |
| s1 unit_convert A: positions identical to pilot | PASS |  |
| s1 unit_convert A: background identical to pilot control | PASS |  |
| s1 unit_convert A: S slots identical to pilot selected and to mix | PASS |  |
| s1 unit_convert A: non-S slots identical to pilot control | PASS |  |
| s1 unit_convert A: differs from mix in exactly the 210 non-S slot items, by one tool name each | PASS | 210 |
| s1 unit_convert A: selected subset = the mix arm's subset | PASS |  |
| s1 unit_convert A: total tokens within 3% of control | PASS | +0.0097 |
| s1 unit_convert B: 1428 items | PASS | 1428 |
| s1 unit_convert B: familiar offered exactly 210 | PASS |  |
| s1 unit_convert B: familiar selected exactly 210 | PASS |  |
| s1 unit_convert B: familiar never offered without being the label | PASS |  |
| s1 unit_convert B: challenger never offered | PASS |  |
| s1 unit_convert B: positions identical to pilot | PASS |  |
| s1 unit_convert B: background identical to pilot control | PASS |  |
| s1 unit_convert B: S slots identical to pilot selected and to mix | PASS |  |
| s1 unit_convert B: non-S slots identical to pilot control | PASS |  |
| s1 unit_convert B: differs from mix in exactly the 210 non-S slot items, by one tool name each | PASS | 210 |
| s1 unit_convert B: selected subset = the mix arm's subset | PASS |  |
| s1 unit_convert B: arm B = arm A with the twin names exchanged | PASS |  |
| s1 unit_convert B: total tokens within 3% of control | PASS | +0.0097 |
| s2 nutrition_lookup A: 1428 items | PASS | 1428 |
| s2 nutrition_lookup A: familiar offered exactly 210 | PASS |  |
| s2 nutrition_lookup A: familiar selected exactly 210 | PASS |  |
| s2 nutrition_lookup A: familiar never offered without being the label | PASS |  |
| s2 nutrition_lookup A: challenger never offered | PASS |  |
| s2 nutrition_lookup A: positions identical to pilot | PASS |  |
| s2 nutrition_lookup A: background identical to pilot control | PASS |  |
| s2 nutrition_lookup A: S slots identical to pilot selected and to mix | PASS |  |
| s2 nutrition_lookup A: non-S slots identical to pilot control | PASS |  |
| s2 nutrition_lookup A: differs from mix in exactly the 210 non-S slot items, by one tool name each | PASS | 210 |
| s2 nutrition_lookup A: selected subset = the mix arm's subset | PASS |  |
| s2 nutrition_lookup A: total tokens within 3% of control | PASS | +0.0017 |
| s2 nutrition_lookup B: 1428 items | PASS | 1428 |
| s2 nutrition_lookup B: familiar offered exactly 210 | PASS |  |
| s2 nutrition_lookup B: familiar selected exactly 210 | PASS |  |
| s2 nutrition_lookup B: familiar never offered without being the label | PASS |  |
| s2 nutrition_lookup B: challenger never offered | PASS |  |
| s2 nutrition_lookup B: positions identical to pilot | PASS |  |
| s2 nutrition_lookup B: background identical to pilot control | PASS |  |
| s2 nutrition_lookup B: S slots identical to pilot selected and to mix | PASS |  |
| s2 nutrition_lookup B: non-S slots identical to pilot control | PASS |  |
| s2 nutrition_lookup B: differs from mix in exactly the 210 non-S slot items, by one tool name each | PASS | 210 |
| s2 nutrition_lookup B: selected subset = the mix arm's subset | PASS |  |
| s2 nutrition_lookup B: arm B = arm A with the twin names exchanged | PASS |  |
| s2 nutrition_lookup B: total tokens within 3% of control | PASS | +0.0017 |
| s2 unit_convert A: 1428 items | PASS | 1428 |
| s2 unit_convert A: familiar offered exactly 210 | PASS |  |
| s2 unit_convert A: familiar selected exactly 210 | PASS |  |
| s2 unit_convert A: familiar never offered without being the label | PASS |  |
| s2 unit_convert A: challenger never offered | PASS |  |
| s2 unit_convert A: positions identical to pilot | PASS |  |
| s2 unit_convert A: background identical to pilot control | PASS |  |
| s2 unit_convert A: S slots identical to pilot selected and to mix | PASS |  |
| s2 unit_convert A: non-S slots identical to pilot control | PASS |  |
| s2 unit_convert A: differs from mix in exactly the 210 non-S slot items, by one tool name each | PASS | 210 |
| s2 unit_convert A: selected subset = the mix arm's subset | PASS |  |
| s2 unit_convert A: total tokens within 3% of control | PASS | +0.0109 |
| s2 unit_convert B: 1428 items | PASS | 1428 |
| s2 unit_convert B: familiar offered exactly 210 | PASS |  |
| s2 unit_convert B: familiar selected exactly 210 | PASS |  |
| s2 unit_convert B: familiar never offered without being the label | PASS |  |
| s2 unit_convert B: challenger never offered | PASS |  |
| s2 unit_convert B: positions identical to pilot | PASS |  |
| s2 unit_convert B: background identical to pilot control | PASS |  |
| s2 unit_convert B: S slots identical to pilot selected and to mix | PASS |  |
| s2 unit_convert B: non-S slots identical to pilot control | PASS |  |
| s2 unit_convert B: differs from mix in exactly the 210 non-S slot items, by one tool name each | PASS | 210 |
| s2 unit_convert B: selected subset = the mix arm's subset | PASS |  |
| s2 unit_convert B: arm B = arm A with the twin names exchanged | PASS |  |
| s2 unit_convert B: total tokens within 3% of control | PASS | +0.0109 |
