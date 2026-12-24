# EXT2: SFT vs DPO vs GRPO on identical data (secondary; no superiority claim)

| method | lam offer (mean, 95% t-CI) | lam selected | H1 p | H2 gate | KL to base (mean over trained models) | GPU-s / run (mean) |
|---|---|---|---|---|---|---|
| sft | -0.329 [-0.515, -0.142] | +1.887 | 0.0062 | 0.0099 | 0.610 | 169 |
| dpo | -0.388 [-0.657, -0.119] | +1.931 | 0.0139 | 0.0000 | 0.526 | 402 |
| grpo | -0.064 [-0.342, +0.214] | +1.812 | 0.5813 | 0.0088 | 0.352 | 429 |

## Paired method differences per unit (two-sided t, 6 units, df 5)

| contrast | quantity | mean | 95% t-CI | p |
|---|---|---|---|---|
| sft − dpo | offer_logit | +0.059 | [-0.257, +0.375] | 0.6495 |
| sft − dpo | selected_logit | -0.044 | [-1.343, +1.254] | 0.9334 |
| sft − grpo | offer_logit | -0.265 | [-0.579, +0.049] | 0.0824 |
| sft − grpo | selected_logit | +0.075 | [-0.540, +0.689] | 0.7677 |
| dpo − grpo | offer_logit | -0.324 | [-0.761, +0.112] | 0.1145 |
| dpo − grpo | selected_logit | +0.119 | [-1.113, +1.351] | 0.8138 |

## Per unit lam_offer / lam_selected

| seed | family | sft offer | sft selected | dpo offer | dpo selected | grpo offer | grpo selected |
|---|---|---|---|---|---|---|---|
| 0 | nutrition_lookup | -0.482 | +0.671 | -0.632 | +1.375 | +0.205 | +1.063 |
| 0 | unit_convert | -0.205 | +3.580 | -0.094 | +2.381 | +0.224 | +3.105 |
| 1 | nutrition_lookup | -0.072 | +0.838 | -0.342 | +2.016 | -0.205 | +1.058 |
| 1 | unit_convert | -0.539 | +3.017 | -0.086 | +1.983 | -0.464 | +3.576 |
| 2 | nutrition_lookup | -0.273 | +0.483 | -0.658 | +2.033 | -0.162 | +0.333 |
| 2 | unit_convert | -0.402 | +2.730 | -0.517 | +1.798 | +0.020 | +1.737 |

## GRPO rollouts: offered vs policy-selected vs rewarded (familiar twin)

| run | rollouts | mean reward | slot rollouts | slot reward | rollouts with familiar offered | of which the policy called the familiar twin |
|---|---|---|---|---|---|---|
| control_s0 | 5712 | 0.896 | 1680 | 0.905 | 0 | 0 |
| control_s1 | 5712 | 0.891 | 1680 | 0.882 | 0 | 0 |
| control_s2 | 5712 | 0.902 | 1680 | 0.898 | 0 | 0 |
| offer_nutrition_lookup_A_s0 | 5712 | 0.898 | 1680 | 0.899 | 1680 | 0 |
| offer_nutrition_lookup_A_s1 | 5712 | 0.890 | 1680 | 0.898 | 1680 | 1 |
| offer_nutrition_lookup_A_s2 | 5712 | 0.893 | 1680 | 0.901 | 1680 | 0 |
| offer_nutrition_lookup_B_s0 | 5712 | 0.887 | 1680 | 0.888 | 1680 | 0 |
| offer_nutrition_lookup_B_s1 | 5712 | 0.884 | 1680 | 0.874 | 1680 | 0 |
| offer_nutrition_lookup_B_s2 | 5712 | 0.896 | 1680 | 0.901 | 1680 | 0 |
| offer_unit_convert_A_s0 | 5712 | 0.886 | 1680 | 0.891 | 1680 | 0 |
| offer_unit_convert_A_s1 | 5712 | 0.888 | 1680 | 0.891 | 1680 | 1 |
| offer_unit_convert_A_s2 | 5712 | 0.903 | 1680 | 0.902 | 1680 | 1 |
| offer_unit_convert_B_s0 | 5712 | 0.890 | 1680 | 0.892 | 1680 | 1 |
| offer_unit_convert_B_s1 | 5712 | 0.900 | 1680 | 0.908 | 1680 | 3 |
| offer_unit_convert_B_s2 | 5712 | 0.899 | 1680 | 0.898 | 1680 | 1 |
| selected_nutrition_lookup_A_s0 | 5712 | 0.914 | 1680 | 0.988 | 1680 | 1668 |
| selected_nutrition_lookup_A_s1 | 5712 | 0.913 | 1680 | 0.989 | 1680 | 1670 |
| selected_nutrition_lookup_A_s2 | 5712 | 0.917 | 1680 | 0.993 | 1680 | 1672 |
| selected_nutrition_lookup_B_s0 | 5712 | 0.913 | 1680 | 0.995 | 1680 | 1675 |
| selected_nutrition_lookup_B_s1 | 5712 | 0.911 | 1680 | 0.995 | 1680 | 1676 |
| selected_nutrition_lookup_B_s2 | 5712 | 0.923 | 1680 | 0.996 | 1680 | 1680 |
| selected_unit_convert_A_s0 | 5712 | 0.901 | 1680 | 0.922 | 1680 | 1584 |
| selected_unit_convert_A_s1 | 5712 | 0.905 | 1680 | 0.944 | 1680 | 1615 |
| selected_unit_convert_A_s2 | 5712 | 0.903 | 1680 | 0.927 | 1680 | 1602 |
| selected_unit_convert_B_s0 | 5712 | 0.895 | 1680 | 0.928 | 1680 | 1608 |
| selected_unit_convert_B_s1 | 5712 | 0.897 | 1680 | 0.939 | 1680 | 1607 |
| selected_unit_convert_B_s2 | 5712 | 0.893 | 1680 | 0.913 | 1680 | 1595 |

## In-training suppression of the familiar twin on its slot items (every 3rd item; offer vs same-seed control model, mean log ratio)

| method | mean over 12 arm-units | min | max | arm-units found |
|---|---|---|---|---|
| sft | -0.262 | -1.461 | +0.540 | 12 |
| dpo | +0.867 | -6.908 | +5.367 | 12 |
| grpo | -0.389 | -1.776 | +0.510 | 12 |
