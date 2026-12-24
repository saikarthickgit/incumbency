# Offer-only pilot: results (scripts/analyze.py)

PRIMARY scale: logit shift lam = mean over TIE items and arms of [logit P_c(fam|twins) - logit P_control(fam|twins)],
trained minus SAME-SEED control. Secondary: IPG points (IPG = P(inc) - P(chal) = 2P - 1, twin-renormalised).

## Units (seed x target family)

| seed | family | lam offer | item-boot CI | lam selected | item-boot CI | lam D | IPG offer | IPG selected | P(fam) offer | P(fam) selected | twin mass offer | twin mass selected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | nutrition_lookup | +0.205 | [+0.092, +0.318] | +1.063 | [+0.842, +1.269] | +0.858 | +4.87 | +9.78 | 52.4 | 54.9 | 0.996 | 0.989 |
| 0 | unit_convert | +0.224 | [+0.103, +0.353] | +3.105 | [+2.831, +3.366] | +2.882 | +3.68 | +40.43 | 51.8 | 70.2 | 0.886 | 0.999 |
| 1 | nutrition_lookup | -0.205 | [-0.295, -0.111] | +1.058 | [+0.882, +1.234] | +1.263 | -1.30 | +8.90 | 49.3 | 54.4 | 0.996 | 0.999 |
| 1 | unit_convert | -0.464 | [-0.606, -0.314] | +3.576 | [+3.232, +3.949] | +4.041 | -6.14 | +38.10 | 46.9 | 69.0 | 0.875 | 1.000 |
| 2 | nutrition_lookup | -0.162 | [-0.335, +0.024] | +0.333 | [+0.177, +0.496] | +0.495 | -1.23 | +4.12 | 49.4 | 52.1 | 0.996 | 0.996 |
| 2 | unit_convert | +0.020 | [-0.109, +0.145] | +1.737 | [+1.489, +1.982] | +1.716 | +1.50 | +26.03 | 50.8 | 63.0 | 0.895 | 0.982 |

## Preregistered tests (primary: logit scale)

- **H1 offer-only vs control (two-sided, primary)**: mean -0.064 logit, 95% t-CI [-0.342, +0.214], sd 0.265, t(5) = -0.59, p = 0.5813, Holm p = 0.5813
- **H2 selected vs control (one-sided; gate)**: mean +1.812 logit, 95% t-CI [+0.475, +3.148], sd 1.274, t(5) = 3.49, p = 0.0088; mean IPG +21.23 -> gate PASS (needs p < .05 and mean IPG >= 20)
- **H3 selected minus offer (one-sided)**: mean +1.876 logit, 95% t-CI [+0.464, +3.287], sd 1.345, t(5) = 3.42, p = 0.0095, Holm p = 0.0189
- **TOST (logit)** |lam_offer| < 0.15: p = 0.2310

## Same tests on the IPG scale (secondary)

- **IPG H1**: mean +0.23 IPG pts, 95% t-CI [-3.97, +4.43], sd 4.002, t(5) = 0.14, p = 0.8935, Holm p = 0.8935
- **IPG H2**: mean +21.23 IPG pts, 95% t-CI [+4.62, +37.83], sd 15.825, t(5) = 3.29, p = 0.0109
- **IPG H3**: mean +21.00 IPG pts, 95% t-CI [+3.30, +38.69], sd 16.859, t(5) = 3.05, p = 0.0142, Holm p = 0.0284
- **TOST (IPG)** |Delta_offer| < 4 pts: p = 0.0346

## Per-arm shifts vs same-seed control

| seed | family | condition | arm | DiD (pp P) | DiD (logit) |
|---|---|---|---|---|---|
| 0 | nutrition_lookup | offer | A | +8.07 | +1.000 |
| 0 | nutrition_lookup | offer | B | -3.20 | -0.591 |
| 0 | nutrition_lookup | selected | A | +17.88 | +3.015 |
| 0 | nutrition_lookup | selected | B | -8.10 | -0.889 |
| 0 | unit_convert | offer | A | +3.05 | +0.531 |
| 0 | unit_convert | offer | B | +0.63 | -0.084 |
| 0 | unit_convert | selected | A | +16.08 | +2.932 |
| 0 | unit_convert | selected | B | +24.35 | +3.278 |
| 1 | nutrition_lookup | offer | A | +6.62 | +0.612 |
| 1 | nutrition_lookup | offer | B | -7.93 | -1.023 |
| 1 | nutrition_lookup | selected | A | +7.32 | +1.383 |
| 1 | nutrition_lookup | selected | B | +1.58 | +0.732 |
| 1 | unit_convert | offer | A | -3.90 | -0.554 |
| 1 | unit_convert | offer | B | -2.24 | -0.374 |
| 1 | unit_convert | selected | A | +10.99 | +3.007 |
| 1 | unit_convert | selected | B | +27.11 | +4.146 |
| 2 | nutrition_lookup | offer | A | +0.16 | +0.266 |
| 2 | nutrition_lookup | offer | B | -1.38 | -0.590 |
| 2 | nutrition_lookup | selected | A | +6.06 | +1.051 |
| 2 | nutrition_lookup | selected | B | -1.94 | -0.385 |
| 2 | unit_convert | offer | A | +4.06 | +0.414 |
| 2 | unit_convert | offer | B | -2.55 | -0.373 |
| 2 | unit_convert | selected | A | +13.68 | +2.191 |
| 2 | unit_convert | selected | B | +12.35 | +1.283 |

## Secondary: TIE items with base twin mass >= 0.5 (140 items kept)

- **H1 restricted (logit)**: mean -0.096 logit, 95% t-CI [-0.399, +0.207], sd 0.288, t(5) = -0.81, p = 0.4523
- **H2 restricted (logit)**: mean +1.745 logit, 95% t-CI [+0.495, +2.996], sd 1.192, t(5) = 3.59, p = 0.0079
- **H3 restricted (logit)**: mean +1.841 logit, 95% t-CI [+0.489, +3.194], sd 1.289, t(5) = 3.50, p = 0.0086
- **H1 restricted (IPG)**: mean -0.36 IPG pts, 95% t-CI [-5.04, +4.31], sd 4.451, t(5) = -0.20, p = 0.8492

## Secondary (per model)

| tag | KL_to_base_tie_solo | distract_fam_minus_ch | distract_twin_mass | greedy_HHI | greedy_familiar_share | solo_acc_nutrition_lookup | solo_acc_unit_convert | tie_success |
|---|---|---|---|---|---|---|---|---|
| base |  |  |  |  |  | 0.9928 | 0.7276 | 0.7812 |
| control_s0 | 0.2847 |  |  |  |  | 0.9998 | 0.7791 | 0.9500 |
| control_s1 | 0.1849 |  |  |  |  | 0.9996 | 0.8061 | 0.9500 |
| control_s2 | 0.3267 |  |  |  |  | 0.9997 | 0.8022 | 0.9375 |
| offer_nutrition_lookup_A_s0 | 0.3824 | 0.0001 | 0.0001 | 0.5050 | 0.5500 | 0.9999 | 0.7734 | 0.9375 |
| selected_nutrition_lookup_A_s0 | 0.4225 | 0.0000 | 0.0001 | 0.5378 | 0.6375 | 1.0000 | 0.7502 | 0.9250 |
| offer_nutrition_lookup_B_s0 | 0.3830 | -0.0001 | 0.0001 | 0.5003 | 0.4875 | 0.9998 | 0.7724 | 0.9625 |
| selected_nutrition_lookup_B_s0 | 0.3281 | -0.0000 | 0.0001 | 0.5078 | 0.4375 | 0.9998 | 0.7240 | 0.9187 |
| offer_unit_convert_A_s0 | 0.3153 | -0.0000 | 0.0001 | 0.4103 | 0.5493 | 1.0000 | 0.7765 | 0.9437 |
| selected_unit_convert_A_s0 | 0.6888 | -0.0000 | 0.0001 | 0.5528 | 0.6625 | 1.0000 | 0.9992 | 1.0000 |
| offer_unit_convert_B_s0 | 0.3301 | -0.0000 | 0.0000 | 0.4072 | 0.5211 | 0.9999 | 0.8034 | 0.9437 |
| selected_unit_convert_B_s0 | 0.4582 | 0.0005 | 0.0006 | 0.6250 | 0.7500 | 0.9998 | 0.9526 | 1.0000 |
| offer_nutrition_lookup_A_s1 | 0.2416 | 0.0000 | 0.0000 | 0.5003 | 0.4875 | 0.9998 | 0.8283 | 0.9375 |
| selected_nutrition_lookup_A_s1 | 0.2055 | -0.0000 | 0.0001 | 0.5012 | 0.4750 | 0.9999 | 0.7279 | 0.9313 |
| offer_nutrition_lookup_B_s1 | 0.2211 | -0.0001 | 0.0002 | 0.5000 | 0.5000 | 0.9999 | 0.7200 | 0.9375 |
| selected_nutrition_lookup_B_s1 | 0.1412 | 0.0003 | 0.0004 | 0.5378 | 0.6375 | 0.9994 | 0.7241 | 0.9313 |
| offer_unit_convert_A_s1 | 0.2228 | -0.0001 | 0.0002 | 0.3909 | 0.5072 | 0.9998 | 0.7628 | 0.9313 |
| selected_unit_convert_A_s1 | 0.5076 | 0.0002 | 0.0008 | 0.5450 | 0.6500 | 0.9999 | 0.9638 | 1.0000 |
| offer_unit_convert_B_s1 | 0.3277 | -0.0000 | 0.0001 | 0.4263 | 0.4167 | 0.9993 | 0.8130 | 0.9500 |
| selected_unit_convert_B_s1 | 0.4642 | 0.0001 | 0.0002 | 0.6013 | 0.7250 | 0.9999 | 0.9498 | 1.0000 |
| offer_nutrition_lookup_A_s2 | 0.3374 | 0.0002 | 0.0003 | 0.5050 | 0.4500 | 0.9996 | 0.7942 | 0.9375 |
| selected_nutrition_lookup_A_s2 | 0.2424 | 0.0000 | 0.0001 | 0.5050 | 0.5500 | 0.9999 | 0.7543 | 0.9437 |
| offer_nutrition_lookup_B_s2 | 0.3908 | -0.0000 | 0.0001 | 0.5003 | 0.5125 | 0.9995 | 0.8378 | 0.9563 |
| selected_nutrition_lookup_B_s2 | 0.3389 | 0.0001 | 0.0001 | 0.5003 | 0.4875 | 1.0000 | 0.7752 | 0.9437 |
| offer_unit_convert_A_s2 | 0.2796 | -0.0000 | 0.0000 | 0.4034 | 0.5571 | 0.9995 | 0.7698 | 0.9375 |
| selected_unit_convert_A_s2 | 0.7007 | -0.0002 | 0.0006 | 0.5528 | 0.6625 | 0.9999 | 0.9964 | 1.0000 |
| offer_unit_convert_B_s2 | 0.4228 | 0.0003 | 0.0004 | 0.4337 | 0.4865 | 0.9991 | 0.8271 | 0.9625 |
| selected_unit_convert_B_s2 | 0.3547 | 0.0018 | 0.0024 | 0.5222 | 0.6329 | 0.9998 | 0.9140 | 0.9938 |
