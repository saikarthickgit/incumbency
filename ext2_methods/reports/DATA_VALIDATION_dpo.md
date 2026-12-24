# DATA_VALIDATION_dpo (117 checks, 0 failed)

| seed | file | familiar offered | familiar selected (chosen) | familiar rejected |
|---|---|---|---|---|
| 0 | offer_nutrition_lookup_A | 420 | 0 | 86 |
| 0 | selected_nutrition_lookup_A | 420 | 420 | 0 |
| 0 | offer_nutrition_lookup_B | 420 | 0 | 86 |
| 0 | selected_nutrition_lookup_B | 420 | 420 | 0 |
| 0 | offer_unit_convert_A | 420 | 0 | 86 |
| 0 | selected_unit_convert_A | 420 | 420 | 0 |
| 0 | offer_unit_convert_B | 420 | 0 | 86 |
| 0 | selected_unit_convert_B | 420 | 420 | 0 |
| 1 | offer_nutrition_lookup_A | 420 | 0 | 92 |
| 1 | selected_nutrition_lookup_A | 420 | 420 | 0 |
| 1 | offer_nutrition_lookup_B | 420 | 0 | 92 |
| 1 | selected_nutrition_lookup_B | 420 | 420 | 0 |
| 1 | offer_unit_convert_A | 420 | 0 | 92 |
| 1 | selected_unit_convert_A | 420 | 420 | 0 |
| 1 | offer_unit_convert_B | 420 | 0 | 92 |
| 1 | selected_unit_convert_B | 420 | 420 | 0 |
| 2 | offer_nutrition_lookup_A | 420 | 0 | 93 |
| 2 | selected_nutrition_lookup_A | 420 | 420 | 0 |
| 2 | offer_nutrition_lookup_B | 420 | 0 | 93 |
| 2 | selected_nutrition_lookup_B | 420 | 420 | 0 |
| 2 | offer_unit_convert_A | 420 | 0 | 93 |
| 2 | selected_unit_convert_A | 420 | 420 | 0 |
| 2 | offer_unit_convert_B | 420 | 0 | 93 |
| 2 | selected_unit_convert_B | 420 | 420 | 0 |

| check | result | detail |
|---|---|---|
| s0 control: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s0 control: rejected differs from chosen and is in the catalog | PASS |  |
| s0 offer_nutrition_lookup_A: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s0 offer_nutrition_lookup_A: rejected differs from chosen and is in the catalog | PASS |  |
| s0 offer_nutrition_lookup_A: challenger never offered and never rejected | PASS |  |
| s0 offer_nutrition_lookup_A: same rejected position as control at every position | PASS |  |
| s0 offer_nutrition_lookup_A: rejected name differs from control only where the familiar twin is rejected | PASS |  |
| s0 selected_nutrition_lookup_A: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s0 selected_nutrition_lookup_A: rejected differs from chosen and is in the catalog | PASS |  |
| s0 selected_nutrition_lookup_A: challenger never offered and never rejected | PASS |  |
| s0 offer_nutrition_lookup_B: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s0 offer_nutrition_lookup_B: rejected differs from chosen and is in the catalog | PASS |  |
| s0 offer_nutrition_lookup_B: challenger never offered and never rejected | PASS |  |
| s0 offer_nutrition_lookup_B: same rejected position as control at every position | PASS |  |
| s0 offer_nutrition_lookup_B: rejected name differs from control only where the familiar twin is rejected | PASS |  |
| s0 selected_nutrition_lookup_B: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s0 selected_nutrition_lookup_B: rejected differs from chosen and is in the catalog | PASS |  |
| s0 selected_nutrition_lookup_B: challenger never offered and never rejected | PASS |  |
| s0 offer_unit_convert_A: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s0 offer_unit_convert_A: rejected differs from chosen and is in the catalog | PASS |  |
| s0 offer_unit_convert_A: challenger never offered and never rejected | PASS |  |
| s0 offer_unit_convert_A: same rejected position as control at every position | PASS |  |
| s0 offer_unit_convert_A: rejected name differs from control only where the familiar twin is rejected | PASS |  |
| s0 selected_unit_convert_A: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s0 selected_unit_convert_A: rejected differs from chosen and is in the catalog | PASS |  |
| s0 selected_unit_convert_A: challenger never offered and never rejected | PASS |  |
| s0 offer_unit_convert_B: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s0 offer_unit_convert_B: rejected differs from chosen and is in the catalog | PASS |  |
| s0 offer_unit_convert_B: challenger never offered and never rejected | PASS |  |
| s0 offer_unit_convert_B: same rejected position as control at every position | PASS |  |
| s0 offer_unit_convert_B: rejected name differs from control only where the familiar twin is rejected | PASS |  |
| s0 selected_unit_convert_B: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s0 selected_unit_convert_B: rejected differs from chosen and is in the catalog | PASS |  |
| s0 selected_unit_convert_B: challenger never offered and never rejected | PASS |  |
| s0: background rejected identical across all conditions | PASS |  |
| s0 offer nutrition_lookup: arm B = arm A with twin names exchanged (incl. rejected) | PASS |  |
| s0 selected nutrition_lookup: arm B = arm A with twin names exchanged (incl. rejected) | PASS |  |
| s0 offer unit_convert: arm B = arm A with twin names exchanged (incl. rejected) | PASS |  |
| s0 selected unit_convert: arm B = arm A with twin names exchanged (incl. rejected) | PASS |  |
| s1 control: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s1 control: rejected differs from chosen and is in the catalog | PASS |  |
| s1 offer_nutrition_lookup_A: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s1 offer_nutrition_lookup_A: rejected differs from chosen and is in the catalog | PASS |  |
| s1 offer_nutrition_lookup_A: challenger never offered and never rejected | PASS |  |
| s1 offer_nutrition_lookup_A: same rejected position as control at every position | PASS |  |
| s1 offer_nutrition_lookup_A: rejected name differs from control only where the familiar twin is rejected | PASS |  |
| s1 selected_nutrition_lookup_A: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s1 selected_nutrition_lookup_A: rejected differs from chosen and is in the catalog | PASS |  |
| s1 selected_nutrition_lookup_A: challenger never offered and never rejected | PASS |  |
| s1 offer_nutrition_lookup_B: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s1 offer_nutrition_lookup_B: rejected differs from chosen and is in the catalog | PASS |  |
| s1 offer_nutrition_lookup_B: challenger never offered and never rejected | PASS |  |
| s1 offer_nutrition_lookup_B: same rejected position as control at every position | PASS |  |
| s1 offer_nutrition_lookup_B: rejected name differs from control only where the familiar twin is rejected | PASS |  |
| s1 selected_nutrition_lookup_B: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s1 selected_nutrition_lookup_B: rejected differs from chosen and is in the catalog | PASS |  |
| s1 selected_nutrition_lookup_B: challenger never offered and never rejected | PASS |  |
| s1 offer_unit_convert_A: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s1 offer_unit_convert_A: rejected differs from chosen and is in the catalog | PASS |  |
| s1 offer_unit_convert_A: challenger never offered and never rejected | PASS |  |
| s1 offer_unit_convert_A: same rejected position as control at every position | PASS |  |
| s1 offer_unit_convert_A: rejected name differs from control only where the familiar twin is rejected | PASS |  |
| s1 selected_unit_convert_A: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s1 selected_unit_convert_A: rejected differs from chosen and is in the catalog | PASS |  |
| s1 selected_unit_convert_A: challenger never offered and never rejected | PASS |  |
| s1 offer_unit_convert_B: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s1 offer_unit_convert_B: rejected differs from chosen and is in the catalog | PASS |  |
| s1 offer_unit_convert_B: challenger never offered and never rejected | PASS |  |
| s1 offer_unit_convert_B: same rejected position as control at every position | PASS |  |
| s1 offer_unit_convert_B: rejected name differs from control only where the familiar twin is rejected | PASS |  |
| s1 selected_unit_convert_B: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s1 selected_unit_convert_B: rejected differs from chosen and is in the catalog | PASS |  |
| s1 selected_unit_convert_B: challenger never offered and never rejected | PASS |  |
| s1: background rejected identical across all conditions | PASS |  |
| s1 offer nutrition_lookup: arm B = arm A with twin names exchanged (incl. rejected) | PASS |  |
| s1 selected nutrition_lookup: arm B = arm A with twin names exchanged (incl. rejected) | PASS |  |
| s1 offer unit_convert: arm B = arm A with twin names exchanged (incl. rejected) | PASS |  |
| s1 selected unit_convert: arm B = arm A with twin names exchanged (incl. rejected) | PASS |  |
| s2 control: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s2 control: rejected differs from chosen and is in the catalog | PASS |  |
| s2 offer_nutrition_lookup_A: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s2 offer_nutrition_lookup_A: rejected differs from chosen and is in the catalog | PASS |  |
| s2 offer_nutrition_lookup_A: challenger never offered and never rejected | PASS |  |
| s2 offer_nutrition_lookup_A: same rejected position as control at every position | PASS |  |
| s2 offer_nutrition_lookup_A: rejected name differs from control only where the familiar twin is rejected | PASS |  |
| s2 selected_nutrition_lookup_A: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s2 selected_nutrition_lookup_A: rejected differs from chosen and is in the catalog | PASS |  |
| s2 selected_nutrition_lookup_A: challenger never offered and never rejected | PASS |  |
| s2 offer_nutrition_lookup_B: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s2 offer_nutrition_lookup_B: rejected differs from chosen and is in the catalog | PASS |  |
| s2 offer_nutrition_lookup_B: challenger never offered and never rejected | PASS |  |
| s2 offer_nutrition_lookup_B: same rejected position as control at every position | PASS |  |
| s2 offer_nutrition_lookup_B: rejected name differs from control only where the familiar twin is rejected | PASS |  |
| s2 selected_nutrition_lookup_B: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s2 selected_nutrition_lookup_B: rejected differs from chosen and is in the catalog | PASS |  |
| s2 selected_nutrition_lookup_B: challenger never offered and never rejected | PASS |  |
| s2 offer_unit_convert_A: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s2 offer_unit_convert_A: rejected differs from chosen and is in the catalog | PASS |  |
| s2 offer_unit_convert_A: challenger never offered and never rejected | PASS |  |
| s2 offer_unit_convert_A: same rejected position as control at every position | PASS |  |
| s2 offer_unit_convert_A: rejected name differs from control only where the familiar twin is rejected | PASS |  |
| s2 selected_unit_convert_A: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s2 selected_unit_convert_A: rejected differs from chosen and is in the catalog | PASS |  |
| s2 selected_unit_convert_A: challenger never offered and never rejected | PASS |  |
| s2 offer_unit_convert_B: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s2 offer_unit_convert_B: rejected differs from chosen and is in the catalog | PASS |  |
| s2 offer_unit_convert_B: challenger never offered and never rejected | PASS |  |
| s2 offer_unit_convert_B: same rejected position as control at every position | PASS |  |
| s2 offer_unit_convert_B: rejected name differs from control only where the familiar twin is rejected | PASS |  |
| s2 selected_unit_convert_B: records identical to the pilot SFT file apart from the rejected fields | PASS |  |
| s2 selected_unit_convert_B: rejected differs from chosen and is in the catalog | PASS |  |
| s2 selected_unit_convert_B: challenger never offered and never rejected | PASS |  |
| s2: background rejected identical across all conditions | PASS |  |
| s2 offer nutrition_lookup: arm B = arm A with twin names exchanged (incl. rejected) | PASS |  |
| s2 selected nutrition_lookup: arm B = arm A with twin names exchanged (incl. rejected) | PASS |  |
| s2 offer unit_convert: arm B = arm A with twin names exchanged (incl. rejected) | PASS |  |
| s2 selected unit_convert: arm B = arm A with twin names exchanged (incl. rejected) | PASS |  |
