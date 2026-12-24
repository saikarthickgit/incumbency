# Offer-only pilot: results (scripts/analyze.py)

PRIMARY scale: logit shift lam = mean over TIE items and arms of [logit P_c(fam|twins) - logit P_control(fam|twins)],
trained minus SAME-SEED control. Secondary: IPG points (IPG = P(inc) - P(chal) = 2P - 1, twin-renormalised).

## Units (seed x target family)

| seed | family | lam offer | item-boot CI | lam selected | item-boot CI | lam D | IPG offer | IPG selected | P(fam) offer | P(fam) selected | twin mass offer | twin mass selected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | nutrition_lookup | -0.482 | [-0.615, -0.366] | +0.671 | [+0.593, +0.742] | +1.154 | -5.27 | +11.18 | 47.4 | 55.6 | 0.994 | 0.996 |
| 0 | unit_convert | -0.205 | [-0.308, -0.105] | +3.580 | [+3.336, +3.821] | +3.785 | -2.41 | +63.89 | 48.8 | 81.9 | 0.856 | 0.996 |
| 1 | nutrition_lookup | -0.072 | [-0.152, +0.012] | +0.838 | [+0.770, +0.908] | +0.910 | +0.14 | +18.09 | 50.1 | 59.0 | 0.961 | 0.960 |
| 1 | unit_convert | -0.539 | [-0.688, -0.401] | +3.017 | [+2.821, +3.225] | +3.556 | -11.29 | +60.62 | 44.4 | 80.3 | 0.867 | 0.993 |
| 2 | nutrition_lookup | -0.273 | [-0.347, -0.197] | +0.483 | [+0.396, +0.565] | +0.755 | -3.86 | +6.95 | 48.1 | 53.5 | 0.991 | 0.985 |
| 2 | unit_convert | -0.402 | [-0.468, -0.336] | +2.730 | [+2.533, +2.916] | +3.133 | -6.83 | +57.13 | 46.6 | 78.6 | 0.897 | 0.990 |

## Preregistered tests (primary: logit scale)

- **H1 offer-only vs control (two-sided, primary)**: mean -0.329 logit, 95% t-CI [-0.515, -0.142], sd 0.178, t(5) = -4.53, p = 0.0062, Holm p = 0.0123
- **H2 selected vs control (one-sided; gate)**: mean +1.887 logit, 95% t-CI [+0.447, +3.326], sd 1.371, t(5) = 3.37, p = 0.0099; mean IPG +36.31 -> gate PASS (needs p < .05 and mean IPG >= 20)
- **H3 selected minus offer (one-sided)**: mean +2.215 logit, 95% t-CI [+0.726, +3.704], sd 1.419, t(5) = 3.82, p = 0.0062, Holm p = 0.0123
- **TOST (logit)** |lam_offer| < 0.15: p = 0.9715

## Same tests on the IPG scale (secondary)

- **IPG H1**: mean -4.92 IPG pts, 95% t-CI [-9.05, -0.79], sd 3.935, t(5) = -3.06, p = 0.0280, Holm p = 0.0280
- **IPG H2**: mean +36.31 IPG pts, 95% t-CI [+8.11, +64.51], sd 26.871, t(5) = 3.31, p = 0.0106
- **IPG H3**: mean +41.23 IPG pts, 95% t-CI [+10.93, +71.53], sd 28.871, t(5) = 3.50, p = 0.0087, Holm p = 0.0173
- **TOST (IPG)** |Delta_offer| < 4 pts: p = 0.7041

## Per-arm shifts vs same-seed control

| seed | family | condition | arm | DiD (pp P) | DiD (logit) |
|---|---|---|---|---|---|
| 0 | nutrition_lookup | offer | A | -2.59 | -0.451 |
| 0 | nutrition_lookup | offer | B | -2.67 | -0.514 |
| 0 | nutrition_lookup | selected | A | +11.95 | +1.286 |
| 0 | nutrition_lookup | selected | B | -0.77 | +0.056 |
| 0 | unit_convert | offer | A | -2.43 | -0.335 |
| 0 | unit_convert | offer | B | +0.02 | -0.074 |
| 0 | unit_convert | selected | A | +24.84 | +2.749 |
| 0 | unit_convert | selected | B | +39.04 | +4.411 |
| 1 | nutrition_lookup | offer | A | +6.34 | +0.226 |
| 1 | nutrition_lookup | offer | B | -6.19 | -0.369 |
| 1 | nutrition_lookup | selected | A | +15.77 | +1.253 |
| 1 | nutrition_lookup | selected | B | +2.32 | +0.424 |
| 1 | unit_convert | offer | A | -6.49 | -0.483 |
| 1 | unit_convert | offer | B | -4.80 | -0.596 |
| 1 | unit_convert | selected | A | +23.45 | +2.693 |
| 1 | unit_convert | selected | B | +37.17 | +3.340 |
| 2 | nutrition_lookup | offer | A | -2.42 | -0.420 |
| 2 | nutrition_lookup | offer | B | -1.44 | -0.125 |
| 2 | nutrition_lookup | selected | A | +4.56 | +0.631 |
| 2 | nutrition_lookup | selected | B | +2.39 | +0.334 |
| 2 | unit_convert | offer | A | -0.76 | -0.005 |
| 2 | unit_convert | offer | B | -6.07 | -0.800 |
| 2 | unit_convert | selected | A | +21.67 | +2.319 |
| 2 | unit_convert | selected | B | +35.45 | +3.141 |

## Secondary: TIE items with base twin mass >= 0.5 (140 items kept)

- **H1 restricted (logit)**: mean -0.320 logit, 95% t-CI [-0.493, -0.147], sd 0.165, t(5) = -4.76, p = 0.0051
- **H2 restricted (logit)**: mean +1.864 logit, 95% t-CI [+0.455, +3.273], sd 1.343, t(5) = 3.40, p = 0.0096
- **H3 restricted (logit)**: mean +2.184 logit, 95% t-CI [+0.732, +3.636], sd 1.383, t(5) = 3.87, p = 0.0059
- **H1 restricted (IPG)**: mean -4.40 IPG pts, 95% t-CI [-7.88, -0.93], sd 3.312, t(5) = -3.26, p = 0.0225

## Secondary (per model)

| tag | KL_to_base_tie_solo | distract_fam_minus_ch | distract_twin_mass | greedy_HHI | greedy_familiar_share | solo_acc_nutrition_lookup | solo_acc_unit_convert | tie_success |
|---|---|---|---|---|---|---|---|---|
| base |  |  |  |  |  | 0.9928 | 0.7276 | 0.7812 |
| control_s0 | 0.6134 |  |  |  |  | 0.9972 | 0.8944 | 0.9500 |
| control_s1 | 0.7841 |  |  |  |  | 0.9916 | 0.8909 | 0.9250 |
| control_s2 | 0.3905 |  |  |  |  | 0.9984 | 0.8124 | 0.9313 |
| offer_nutrition_lookup_A_s0 | 0.3996 | 0.0013 | 0.0016 | 0.5028 | 0.4625 | 0.9981 | 0.8673 | 0.9437 |
| selected_nutrition_lookup_A_s0 | 0.7237 | 0.0018 | 0.0022 | 0.5450 | 0.6500 | 0.9997 | 0.8289 | 0.9313 |
| offer_nutrition_lookup_B_s0 | 0.6193 | -0.0007 | 0.0010 | 0.5003 | 0.4875 | 0.9975 | 0.9110 | 0.9688 |
| selected_nutrition_lookup_B_s0 | 0.5824 | -0.0003 | 0.0007 | 0.5012 | 0.4750 | 0.9997 | 0.8707 | 0.9563 |
| offer_unit_convert_A_s0 | 0.5422 | 0.0004 | 0.0008 | 0.3884 | 0.4783 | 0.9965 | 0.8442 | 0.9313 |
| selected_unit_convert_A_s0 | 0.9355 | 0.0051 | 0.0057 | 0.6378 | 0.7625 | 0.9995 | 0.9985 | 1.0000 |
| offer_unit_convert_B_s0 | 0.5347 | 0.0004 | 0.0012 | 0.4056 | 0.4507 | 0.9986 | 0.8656 | 0.9437 |
| selected_unit_convert_B_s0 | 0.9376 | 0.0037 | 0.0041 | 0.8403 | 0.9125 | 0.9991 | 0.9970 | 1.0000 |
| offer_nutrition_lookup_A_s1 | 0.4378 | -0.0036 | 0.0109 | 0.4941 | 0.5570 | 0.9942 | 0.8367 | 0.9313 |
| selected_nutrition_lookup_A_s1 | 0.6810 | 0.0025 | 0.0079 | 0.5378 | 0.6375 | 0.9963 | 0.8645 | 0.9375 |
| offer_nutrition_lookup_B_s1 | 0.5392 | 0.0033 | 0.0102 | 0.5050 | 0.4500 | 0.9926 | 0.8889 | 0.9750 |
| selected_nutrition_lookup_B_s1 | 0.6597 | -0.0006 | 0.0092 | 0.5012 | 0.5250 | 0.9929 | 0.8391 | 0.9250 |
| offer_unit_convert_A_s1 | 0.5553 | 0.0007 | 0.0016 | 0.3803 | 0.5507 | 0.9849 | 0.8315 | 0.9250 |
| selected_unit_convert_A_s1 | 0.8206 | 0.0264 | 0.0307 | 0.8403 | 0.9125 | 0.9935 | 0.9921 | 1.0000 |
| offer_unit_convert_B_s1 | 0.6687 | -0.0014 | 0.0016 | 0.3997 | 0.3182 | 0.9951 | 0.8545 | 0.9062 |
| selected_unit_convert_B_s1 | 0.7362 | 0.0068 | 0.0229 | 0.6800 | 0.8000 | 0.9905 | 0.9957 | 1.0000 |
| offer_nutrition_lookup_A_s2 | 0.4244 | -0.0001 | 0.0027 | 0.5028 | 0.4625 | 0.9975 | 0.8141 | 0.9375 |
| selected_nutrition_lookup_A_s2 | 0.4765 | 0.0035 | 0.0063 | 0.5078 | 0.5625 | 0.9988 | 0.8114 | 0.9437 |
| offer_nutrition_lookup_B_s2 | 0.3685 | -0.0009 | 0.0029 | 0.5000 | 0.5000 | 0.9976 | 0.7873 | 0.9437 |
| selected_nutrition_lookup_B_s2 | 0.4237 | -0.0001 | 0.0057 | 0.5050 | 0.5500 | 0.9965 | 0.8567 | 0.9625 |
| offer_unit_convert_A_s2 | 0.4389 | 0.0000 | 0.0001 | 0.4178 | 0.5556 | 0.9986 | 0.8301 | 0.9500 |
| selected_unit_convert_A_s2 | 0.9765 | 0.0062 | 0.0064 | 0.6250 | 0.7500 | 0.9991 | 0.9976 | 1.0000 |
| offer_unit_convert_B_s2 | 0.3844 | -0.0001 | 0.0003 | 0.4372 | 0.4110 | 0.9986 | 0.7908 | 0.9563 |
| selected_unit_convert_B_s2 | 0.8264 | -0.0007 | 0.0028 | 0.7450 | 0.8500 | 0.9991 | 0.9977 | 1.0000 |
