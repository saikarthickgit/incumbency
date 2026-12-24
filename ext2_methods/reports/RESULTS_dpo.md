# Offer-only pilot: results (scripts/analyze.py)

PRIMARY scale: logit shift lam = mean over TIE items and arms of [logit P_c(fam|twins) - logit P_control(fam|twins)],
trained minus SAME-SEED control. Secondary: IPG points (IPG = P(inc) - P(chal) = 2P - 1, twin-renormalised).

## Units (seed x target family)

| seed | family | lam offer | item-boot CI | lam selected | item-boot CI | lam D | IPG offer | IPG selected | P(fam) offer | P(fam) selected | twin mass offer | twin mass selected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | nutrition_lookup | -0.632 | [-1.097, -0.225] | +1.375 | [+0.818, +2.043] | +2.007 | -4.54 | +8.37 | 47.7 | 54.2 | 1.000 | 0.994 |
| 0 | unit_convert | -0.094 | [-0.402, +0.223] | +2.381 | [+1.541, +3.284] | +2.475 | -2.52 | +17.21 | 48.7 | 58.6 | 0.847 | 0.851 |
| 1 | nutrition_lookup | -0.342 | [-0.596, -0.073] | +2.016 | [+1.340, +2.742] | +2.358 | -4.15 | +16.26 | 47.9 | 58.1 | 0.989 | 1.000 |
| 1 | unit_convert | -0.086 | [-0.335, +0.083] | +1.983 | [+1.369, +2.653] | +2.069 | -1.62 | +15.16 | 49.2 | 57.6 | 0.803 | 0.836 |
| 2 | nutrition_lookup | -0.658 | [-0.975, -0.353] | +2.033 | [+1.331, +2.772] | +2.691 | -5.29 | +12.74 | 47.4 | 56.4 | 0.997 | 1.000 |
| 2 | unit_convert | -0.517 | [-0.831, -0.254] | +1.798 | [+1.130, +2.564] | +2.315 | -4.78 | +16.24 | 47.6 | 58.1 | 0.818 | 0.870 |

## Preregistered tests (primary: logit scale)

- **H1 offer-only vs control (two-sided, primary)**: mean -0.388 logit, 95% t-CI [-0.657, -0.119], sd 0.256, t(5) = -3.71, p = 0.0139, Holm p = 0.0139
- **H2 selected vs control (one-sided; gate)**: mean +1.931 logit, 95% t-CI [+1.583, +2.279], sd 0.332, t(5) = 14.26, p = 0.0000; mean IPG +14.33 -> gate FAIL (needs p < .05 and mean IPG >= 20)
- **H3 selected minus offer (one-sided)**: mean +2.319 logit, 95% t-CI [+2.052, +2.586], sd 0.255, t(5) = 22.31, p = 0.0000, Holm p = 0.0000
- **TOST (logit)** |lam_offer| < 0.15: p = 0.9641

## Same tests on the IPG scale (secondary)

- **IPG H1**: mean -3.82 IPG pts, 95% t-CI [-5.32, -2.31], sd 1.431, t(5) = -6.53, p = 0.0013, Holm p = 0.0013
- **IPG H2**: mean +14.33 IPG pts, 95% t-CI [+10.87, +17.79], sd 3.297, t(5) = 10.65, p = 0.0001
- **IPG H3**: mean +18.14 IPG pts, 95% t-CI [+14.99, +21.30], sd 3.005, t(5) = 14.79, p = 0.0000, Holm p = 0.0000
- **TOST (IPG)** |Delta_offer| < 4 pts: p = 0.3828

## Per-arm shifts vs same-seed control

| seed | family | condition | arm | DiD (pp P) | DiD (logit) |
|---|---|---|---|---|---|
| 0 | nutrition_lookup | offer | A | -4.73 | -1.463 |
| 0 | nutrition_lookup | offer | B | +0.19 | +0.199 |
| 0 | nutrition_lookup | selected | A | +4.72 | +1.452 |
| 0 | nutrition_lookup | selected | B | +3.65 | +1.298 |
| 0 | unit_convert | offer | A | -4.26 | -0.586 |
| 0 | unit_convert | offer | B | +1.75 | +0.398 |
| 0 | unit_convert | selected | A | +11.03 | +3.464 |
| 0 | unit_convert | selected | B | +6.18 | +1.298 |
| 1 | nutrition_lookup | offer | A | -0.23 | -0.066 |
| 1 | nutrition_lookup | offer | B | -3.92 | -0.618 |
| 1 | nutrition_lookup | selected | A | +3.21 | +0.614 |
| 1 | nutrition_lookup | selected | B | +13.04 | +3.419 |
| 1 | unit_convert | offer | A | -4.05 | -0.780 |
| 1 | unit_convert | offer | B | +2.43 | +0.608 |
| 1 | unit_convert | selected | A | +5.80 | +1.625 |
| 1 | unit_convert | selected | B | +9.35 | +2.341 |
| 2 | nutrition_lookup | offer | A | -8.38 | -1.636 |
| 2 | nutrition_lookup | offer | B | +3.09 | +0.320 |
| 2 | nutrition_lookup | selected | A | +3.33 | +1.740 |
| 2 | nutrition_lookup | selected | B | +9.41 | +2.326 |
| 2 | unit_convert | offer | A | -1.79 | -0.093 |
| 2 | unit_convert | offer | B | -2.98 | -0.941 |
| 2 | unit_convert | selected | A | +9.27 | +2.438 |
| 2 | unit_convert | selected | B | +6.97 | +1.157 |

## Secondary: TIE items with base twin mass >= 0.5 (140 items kept)

- **H1 restricted (logit)**: mean -0.387 logit, 95% t-CI [-0.637, -0.137], sd 0.238, t(5) = -3.98, p = 0.0106
- **H2 restricted (logit)**: mean +1.903 logit, 95% t-CI [+1.551, +2.255], sd 0.336, t(5) = 13.89, p = 0.0000
- **H3 restricted (logit)**: mean +2.290 logit, 95% t-CI [+1.981, +2.599], sd 0.294, t(5) = 19.06, p = 0.0000
- **H1 restricted (IPG)**: mean -3.79 IPG pts, 95% t-CI [-5.49, -2.09], sd 1.618, t(5) = -5.74, p = 0.0022

## Secondary (per model)

| tag | KL_to_base_tie_solo | distract_fam_minus_ch | distract_twin_mass | greedy_HHI | greedy_familiar_share | solo_acc_nutrition_lookup | solo_acc_unit_convert | tie_success |
|---|---|---|---|---|---|---|---|---|
| base |  |  |  |  |  | 0.9928 | 0.7276 | 0.7812 |
| control_s0 | 0.4771 |  |  |  |  | 0.9997 | 0.7038 | 0.3563 |
| control_s1 | 0.5170 |  |  |  |  | 1.0000 | 0.6625 | 0.5625 |
| control_s2 | 0.5206 |  |  |  |  | 1.0000 | 0.6750 | 0.4562 |
| offer_nutrition_lookup_A_s0 | 0.4804 | 0.0000 | 0.0000 | 0.3722 | 0.5303 | 0.9978 | 0.7747 | 0.4625 |
| selected_nutrition_lookup_A_s0 | 0.5393 | 0.0000 | 0.0000 | 0.3553 | 0.6531 | 0.9817 | 0.6814 | 0.2000 |
| offer_nutrition_lookup_B_s0 | 0.4853 | -0.0000 | 0.0000 | 0.4241 | 0.4167 | 1.0000 | 0.7371 | 0.5188 |
| selected_nutrition_lookup_B_s0 | 0.4810 | -0.0000 | 0.0000 | 0.3413 | 0.4583 | 1.0000 | 0.6922 | 0.1562 |
| offer_unit_convert_A_s0 | 0.4893 | 0.0000 | 0.0000 | 0.4584 | 0.4400 | 1.0000 | 0.7416 | 0.3812 |
| selected_unit_convert_A_s0 | 0.5051 | 0.0040 | 0.0040 | 0.2900 | 0.5152 | 0.9872 | 0.7834 | 0.4250 |
| offer_unit_convert_B_s0 | 0.4819 | -0.0000 | 0.0000 | 0.2969 | 0.5476 | 1.0000 | 0.7371 | 0.5250 |
| selected_unit_convert_B_s0 | 0.4974 | -0.0057 | 0.0057 | 0.3100 | 0.5526 | 0.9886 | 0.8119 | 0.4313 |
| offer_nutrition_lookup_A_s1 | 0.5290 | 0.0000 | 0.0000 | 0.4331 | 0.6912 | 1.0000 | 0.6504 | 0.5437 |
| selected_nutrition_lookup_A_s1 | 0.7520 | 0.0000 | 0.0000 | 0.4122 | 0.7667 | 1.0000 | 0.6742 | 0.4062 |
| offer_nutrition_lookup_B_s1 | 0.6041 | -0.0000 | 0.0000 | 0.4675 | 0.2500 | 1.0000 | 0.6394 | 0.5188 |
| selected_nutrition_lookup_B_s1 | 0.6919 | -0.0000 | 0.0000 | 0.3237 | 0.4151 | 1.0000 | 0.6578 | 0.4250 |
| offer_unit_convert_A_s1 | 0.5810 | 0.0000 | 0.0000 | 0.2631 | 0.4474 | 1.0000 | 0.6332 | 0.4938 |
| selected_unit_convert_A_s1 | 0.5492 | 0.0000 | 0.0000 | 0.2941 | 0.5500 | 0.9875 | 0.7605 | 0.5000 |
| offer_unit_convert_B_s1 | 0.5532 | -0.0000 | 0.0000 | 0.2619 | 0.5250 | 0.9994 | 0.6405 | 0.5188 |
| selected_unit_convert_B_s1 | 0.6423 | 0.0000 | 0.0000 | 0.3456 | 0.5588 | 0.9876 | 0.7705 | 0.4750 |
| offer_nutrition_lookup_A_s2 | 0.4526 | -0.0000 | 0.0000 | 0.3509 | 0.6415 | 1.0000 | 0.6630 | 0.3438 |
| selected_nutrition_lookup_A_s2 | 0.4974 | -0.0000 | 0.0000 | 0.4216 | 0.7895 | 1.0000 | 0.6907 | 0.4500 |
| offer_nutrition_lookup_B_s2 | 0.4746 | 0.0000 | 0.0000 | 0.3784 | 0.2807 | 1.0000 | 0.6625 | 0.3937 |
| selected_nutrition_lookup_B_s2 | 0.4225 | 0.0000 | 0.0000 | 0.3488 | 0.3704 | 1.0000 | 0.6880 | 0.4250 |
| offer_unit_convert_A_s2 | 0.4797 | 0.0000 | 0.0000 | 0.2822 | 0.4375 | 0.9994 | 0.7239 | 0.4188 |
| selected_unit_convert_A_s2 | 0.5068 | 0.0000 | 0.0000 | 0.2909 | 0.5000 | 0.9883 | 0.8250 | 0.5625 |
| offer_unit_convert_B_s2 | 0.4937 | -0.0000 | 0.0000 | 0.3153 | 0.5455 | 1.0000 | 0.6919 | 0.4437 |
| selected_unit_convert_B_s2 | 0.4874 | -0.0000 | 0.0000 | 0.2734 | 0.6170 | 0.9980 | 0.7757 | 0.5750 |
