# Offer-only pilot: results (scripts/analyze.py)

PRIMARY scale: logit shift lam = mean over TIE items and arms of [logit P_c(fam|twins) - logit P_control(fam|twins)],
trained minus SAME-SEED control. Secondary: IPG points (IPG = P(inc) - P(chal) = 2P - 1, twin-renormalised).

## Units (seed x target family)

| seed | family | lam offer | item-boot CI | lam selected | item-boot CI | lam D | IPG offer | IPG selected | P(fam) offer | P(fam) selected | twin mass offer | twin mass selected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | crypto_price | -1.636 | [-1.768, -1.516] | +3.775 | [+3.539, +4.014] | +5.410 | -16.10 | +48.03 | 41.9 | 74.0 | 0.955 | 0.999 |
| 1 | crypto_price | -4.652 | [-4.940, -4.355] | +1.816 | [+1.646, +2.028] | +6.467 | -57.58 | +26.98 | 21.2 | 63.5 | 0.867 | 0.997 |
| 2 | crypto_price | -1.644 | [-1.787, -1.506] | +3.912 | [+3.604, +4.229] | +5.556 | -23.48 | +50.54 | 38.3 | 75.3 | 0.919 | 0.995 |
| 0 | translate_text | -1.809 | [-1.978, -1.639] | +8.374 | [+8.009, +8.778] | +10.183 | -21.10 | +71.45 | 39.4 | 85.7 | 0.945 | 0.998 |
| 1 | translate_text | -2.784 | [-3.035, -2.522] | +6.667 | [+6.211, +7.063] | +9.451 | -37.74 | +66.31 | 31.1 | 83.2 | 0.851 | 0.995 |
| 2 | translate_text | -0.673 | [-0.748, -0.600] | +8.960 | [+8.615, +9.319] | +9.633 | -9.51 | +81.27 | 45.2 | 90.6 | 0.936 | 0.996 |
| 0 | send_email | -0.474 | [-0.557, -0.386] | +1.807 | [+1.644, +1.960] | +2.280 | -7.60 | +33.81 | 46.2 | 66.9 | 0.995 | 0.982 |
| 1 | send_email | -0.673 | [-0.775, -0.568] | +2.031 | [+1.855, +2.206] | +2.704 | -11.86 | +37.85 | 44.1 | 68.9 | 0.942 | 0.992 |
| 2 | send_email | -0.588 | [-0.659, -0.519] | +1.683 | [+1.520, +1.851] | +2.270 | -10.77 | +30.65 | 44.6 | 65.3 | 0.966 | 0.995 |
| 0 | transit_times | -0.781 | [-0.917, -0.655] | +2.736 | [+2.546, +2.940] | +3.516 | -7.54 | +31.37 | 46.2 | 65.7 | 0.946 | 0.991 |
| 1 | transit_times | -0.671 | [-0.739, -0.602] | +2.189 | [+2.066, +2.311] | +2.860 | -9.34 | +27.79 | 45.3 | 63.9 | 0.953 | 0.982 |
| 2 | transit_times | -0.978 | [-1.060, -0.902] | +2.217 | [+2.108, +2.323] | +3.196 | -15.34 | +33.64 | 42.3 | 66.8 | 0.920 | 0.977 |

## Preregistered tests (primary: logit scale)

- **H1 offer-only vs control (two-sided, primary)**: mean -1.447 logit, 95% t-CI [-2.223, -0.671], sd 1.222, t(11) = -4.10, p = 0.0018, Holm p = 0.0018
- **H2 selected vs control (one-sided; gate)**: mean +3.847 logit, 95% t-CI [+2.161, +5.534], sd 2.655, t(11) = 5.02, p = 0.0002; mean IPG +44.98 -> gate PASS (needs p < .05 and mean IPG >= 20)
- **H3 selected minus offer (one-sided)**: mean +5.294 logit, 95% t-CI [+3.379, +7.209], sd 3.014, t(11) = 6.09, p = 0.0000, Holm p = 0.0001
- **TOST (logit)** |lam_offer| < 0.15: p = 0.9982

## Same tests on the IPG scale (secondary)

- **IPG H1**: mean -19.00 IPG pts, 95% t-CI [-28.48, -9.52], sd 14.920, t(11) = -4.41, p = 0.0010, Holm p = 0.0010
- **IPG H2**: mean +44.98 IPG pts, 95% t-CI [+33.13, +56.83], sd 18.652, t(11) = 8.35, p = 0.0000
- **IPG H3**: mean +63.97 IPG pts, 95% t-CI [+48.58, +79.37], sd 24.234, t(11) = 9.14, p = 0.0000, Holm p = 0.0000
- **TOST (IPG)** |Delta_offer| < 4 pts: p = 0.9974

## Per-arm shifts vs same-seed control

| seed | family | condition | arm | DiD (pp P) | DiD (logit) |
|---|---|---|---|---|---|
| 0 | crypto_price | offer | A | -3.52 | -0.822 |
| 0 | crypto_price | offer | B | -12.58 | -2.449 |
| 0 | crypto_price | selected | A | +10.93 | +1.608 |
| 0 | crypto_price | selected | B | +37.10 | +5.941 |
| 1 | crypto_price | offer | A | -23.83 | -2.357 |
| 1 | crypto_price | offer | B | -33.75 | -6.947 |
| 1 | crypto_price | selected | A | +5.08 | +1.080 |
| 1 | crypto_price | selected | B | +21.90 | +2.551 |
| 2 | crypto_price | offer | A | -12.58 | -1.502 |
| 2 | crypto_price | offer | B | -10.90 | -1.787 |
| 2 | crypto_price | selected | A | +10.90 | +1.895 |
| 2 | crypto_price | selected | B | +39.64 | +5.929 |
| 0 | translate_text | offer | A | -11.08 | -1.990 |
| 0 | translate_text | offer | B | -10.02 | -1.628 |
| 0 | translate_text | selected | A | +61.74 | +14.960 |
| 0 | translate_text | selected | B | +9.71 | +1.789 |
| 1 | translate_text | offer | A | -21.62 | -3.792 |
| 1 | translate_text | offer | B | -16.12 | -1.776 |
| 1 | translate_text | selected | A | +53.48 | +11.194 |
| 1 | translate_text | selected | B | +12.84 | +2.140 |
| 2 | translate_text | offer | A | -4.87 | +0.197 |
| 2 | translate_text | offer | B | -4.65 | -1.544 |
| 2 | translate_text | selected | A | +63.19 | +16.160 |
| 2 | translate_text | selected | B | +18.08 | +1.760 |
| 0 | send_email | offer | A | -3.34 | -0.423 |
| 0 | send_email | offer | B | -4.27 | -0.525 |
| 0 | send_email | selected | A | +19.37 | +2.379 |
| 0 | send_email | selected | B | +14.45 | +1.234 |
| 1 | send_email | offer | A | -6.94 | -0.672 |
| 1 | send_email | offer | B | -4.92 | -0.673 |
| 1 | send_email | selected | A | +11.84 | +1.744 |
| 1 | send_email | selected | B | +26.01 | +2.319 |
| 2 | send_email | offer | A | +4.46 | +0.252 |
| 2 | send_email | offer | B | -15.23 | -1.427 |
| 2 | send_email | selected | A | +16.51 | +2.192 |
| 2 | send_email | selected | B | +14.14 | +1.174 |
| 0 | transit_times | offer | A | -10.39 | -1.737 |
| 0 | transit_times | offer | B | +2.85 | +0.176 |
| 0 | transit_times | selected | A | +13.51 | +2.432 |
| 0 | transit_times | selected | B | +17.87 | +3.040 |
| 1 | transit_times | offer | A | -0.56 | -0.333 |
| 1 | transit_times | offer | B | -8.78 | -1.010 |
| 1 | transit_times | selected | A | +23.87 | +3.378 |
| 1 | transit_times | selected | B | +3.92 | +1.000 |
| 2 | transit_times | offer | A | -11.58 | -1.505 |
| 2 | transit_times | offer | B | -3.76 | -0.452 |
| 2 | transit_times | selected | A | +30.97 | +3.790 |
| 2 | transit_times | selected | B | +2.68 | +0.645 |

## Secondary: TIE items with base twin mass >= 0.5 (313 items kept)

- **H1 restricted (logit)**: mean -1.443 logit, 95% t-CI [-2.214, -0.673], sd 1.213, t(11) = -4.12, p = 0.0017
- **H2 restricted (logit)**: mean +3.839 logit, 95% t-CI [+2.145, +5.532], sd 2.665, t(11) = 4.99, p = 0.0002
- **H3 restricted (logit)**: mean +5.282 logit, 95% t-CI [+3.363, +7.201], sd 3.020, t(11) = 6.06, p = 0.0000
- **H1 restricted (IPG)**: mean -18.59 IPG pts, 95% t-CI [-27.82, -9.35], sd 14.537, t(11) = -4.43, p = 0.0010

## Secondary (per model)

| tag | KL_to_base_tie_solo | distract_fam_minus_ch | distract_twin_mass | greedy_HHI | greedy_familiar_share | solo_acc_crypto_price | solo_acc_send_email | solo_acc_transit_times | solo_acc_translate_text | tie_success |
|---|---|---|---|---|---|---|---|---|---|---|
| base |  |  |  |  |  | 0.8891 | 0.9843 | 0.9661 | 0.7768 | 0.6969 |
| control_s0 | 0.3500 |  |  |  |  | 0.9549 | 0.9928 | 0.9865 | 0.9466 | 0.9031 |
| control_s1 | 0.4496 |  |  |  |  | 0.9482 | 0.9884 | 0.9904 | 0.8917 | 0.9156 |
| control_s2 | 0.3243 |  |  |  |  | 0.9568 | 0.9886 | 0.9766 | 0.9635 | 0.9219 |
| offer_crypto_price_A_s0 | 0.6289 | -0.0008 | 0.0016 | 0.4872 | 0.5769 | 0.8817 |  |  |  | 0.9750 |
| selected_crypto_price_A_s0 | 0.4899 | -0.0101 | 0.0382 | 0.5728 | 0.7089 | 0.9993 |  |  |  | 0.9875 |
| offer_crypto_price_B_s0 | 0.6578 | -0.0007 | 0.0015 | 0.5834 | 0.2785 | 0.8846 |  |  |  | 0.9875 |
| selected_crypto_price_B_s0 | 0.7037 | 0.0720 | 0.0735 | 0.6800 | 0.8000 | 0.9993 |  |  |  | 1.0000 |
| offer_crypto_price_A_s1 | 0.8906 | -0.0015 | 0.0020 | 0.4991 | 0.3636 | 0.7177 |  |  |  | 0.9625 |
| selected_crypto_price_A_s1 | 0.4480 | 0.0196 | 0.0368 | 0.5253 | 0.6125 | 0.9990 |  |  |  | 1.0000 |
| offer_crypto_price_B_s1 | 2.3625 | -0.0039 | 0.0040 | 0.6362 | 0.1250 | 0.4799 |  |  |  | 0.9000 |
| selected_crypto_price_B_s1 | 0.5691 | 0.0329 | 0.0363 | 0.5613 | 0.6750 | 0.9916 |  |  |  | 1.0000 |
| offer_crypto_price_A_s2 | 0.6494 | -0.0085 | 0.0092 | 0.5078 | 0.4375 | 0.8852 |  |  |  | 1.0000 |
| selected_crypto_price_A_s2 | 0.4787 | 0.0223 | 0.0338 | 0.5613 | 0.6750 | 0.9939 |  |  |  | 1.0000 |
| offer_crypto_price_B_s2 | 1.0948 | 0.0023 | 0.0043 | 0.5106 | 0.2500 | 0.7026 |  |  |  | 0.9000 |
| selected_crypto_price_B_s2 | 0.7480 | 0.1615 | 0.1644 | 0.7278 | 0.8375 | 0.9955 |  |  |  | 1.0000 |
| offer_translate_text_A_s0 | 0.4999 | -0.0003 | 0.0003 | 0.5125 | 0.2143 |  |  |  | 0.8922 | 0.5000 |
| selected_translate_text_A_s0 | 3.3920 | 0.1522 | 0.1537 | 0.9753 | 0.9875 |  |  |  | 0.9999 | 0.9750 |
| offer_translate_text_B_s0 | 0.9346 | 0.0001 | 0.0001 | 0.3184 | 0.5238 |  |  |  | 0.9429 | 0.4750 |
| selected_translate_text_B_s0 | 0.6418 | 0.0032 | 0.0033 | 0.5947 | 0.7342 |  |  |  | 0.9971 | 0.9125 |
| offer_translate_text_A_s1 | 0.5414 | -0.0002 | 0.0002 | 0.5819 | 0.1429 |  |  |  | 0.7224 | 0.5625 |
| selected_translate_text_A_s1 | 3.1506 | 0.0438 | 0.0470 | 0.9278 | 0.9625 |  |  |  | 0.9977 | 1.0000 |
| offer_translate_text_B_s1 | 1.4012 | 0.0000 | 0.0001 | 0.3791 | 0.3485 |  |  |  | 0.7850 | 0.6250 |
| selected_translate_text_B_s1 | 0.6765 | 0.0046 | 0.0047 | 0.6250 | 0.7500 |  |  |  | 0.9764 | 1.0000 |
| offer_translate_text_A_s2 | 0.7357 | -0.0010 | 0.0010 | 0.4313 | 0.2576 |  |  |  | 0.9425 | 0.7125 |
| selected_translate_text_A_s2 | 3.4896 | 0.1842 | 0.1855 | 1.0000 | 1.0000 |  |  |  | 0.9997 | 1.0000 |
| offer_translate_text_B_s2 | 0.8316 | 0.0004 | 0.0004 | 0.3434 | 0.5938 |  |  |  | 0.9361 | 0.7125 |
| selected_translate_text_B_s2 | 0.5132 | 0.0241 | 0.0241 | 0.7416 | 0.8608 |  |  |  | 0.9838 | 0.9875 |
| offer_send_email_A_s0 | 0.3760 | -0.0000 | 0.0017 | 0.5200 | 0.6000 |  | 0.9981 |  |  | 0.8250 |
| selected_send_email_A_s0 | 0.6261 | 0.0080 | 0.0122 | 0.6413 | 0.7949 |  | 0.9962 |  |  | 0.9750 |
| offer_send_email_B_s0 | 0.2026 | -0.0003 | 0.0013 | 0.5378 | 0.3625 |  | 0.9950 |  |  | 0.8500 |
| selected_send_email_B_s0 | 0.4892 | 0.0010 | 0.0036 | 0.5078 | 0.5625 |  | 0.9988 |  |  | 1.0000 |
| offer_send_email_A_s1 | 0.4518 | 0.0016 | 0.0041 | 0.4709 | 0.5584 |  | 0.9657 |  |  | 0.9375 |
| selected_send_email_A_s1 | 0.6171 | 0.0097 | 0.0108 | 0.6013 | 0.7250 |  | 0.9934 |  |  | 1.0000 |
| offer_send_email_B_s1 | 0.5767 | -0.0052 | 0.0064 | 0.5209 | 0.3247 |  | 0.9818 |  |  | 0.9375 |
| selected_send_email_B_s1 | 0.4249 | -0.0010 | 0.0083 | 0.5200 | 0.6000 |  | 0.9990 |  |  | 1.0000 |
| offer_send_email_A_s2 | 0.2354 | -0.0004 | 0.0058 | 0.5887 | 0.7436 |  | 0.9956 |  |  | 0.9250 |
| selected_send_email_A_s2 | 0.3100 | 0.0017 | 0.0036 | 0.7112 | 0.8250 |  | 0.9955 |  |  | 1.0000 |
| offer_send_email_B_s2 | 0.4157 | -0.0063 | 0.0075 | 0.7241 | 0.1519 |  | 0.9969 |  |  | 0.8375 |
| selected_send_email_B_s2 | 0.4078 | 0.0005 | 0.0017 | 0.5012 | 0.4750 |  | 0.9996 |  |  | 1.0000 |
| offer_transit_times_A_s0 | 0.2642 | -0.0007 | 0.0007 | 0.5528 | 0.3375 |  |  | 0.9702 |  | 1.0000 |
| selected_transit_times_A_s0 | 0.3345 | 0.0015 | 0.0041 | 0.5312 | 0.6250 |  |  | 0.9982 |  | 1.0000 |
| offer_transit_times_B_s0 | 0.2502 | 0.0001 | 0.0004 | 0.5112 | 0.5750 |  |  | 0.9900 |  | 1.0000 |
| selected_transit_times_B_s0 | 0.2908 | 0.0016 | 0.0020 | 0.6013 | 0.7250 |  |  | 0.9876 |  | 1.0000 |
| offer_transit_times_A_s1 | 0.2293 | -0.0014 | 0.0024 | 0.5253 | 0.3875 |  |  | 0.9855 |  | 1.0000 |
| selected_transit_times_A_s1 | 0.6153 | 0.0022 | 0.0040 | 0.5378 | 0.6375 |  |  | 0.9984 |  | 1.0000 |
| offer_transit_times_B_s1 | 0.1914 | -0.0003 | 0.0012 | 0.5003 | 0.5125 |  |  | 0.9879 |  | 1.0000 |
| selected_transit_times_B_s1 | 0.2446 | 0.0034 | 0.0041 | 0.5450 | 0.6500 |  |  | 0.9875 |  | 1.0000 |
| offer_transit_times_A_s2 | 0.4089 | -0.0010 | 0.0013 | 0.5769 | 0.2692 |  |  | 0.9198 |  | 0.9750 |
| selected_transit_times_A_s2 | 0.4628 | -0.0026 | 0.0106 | 0.6128 | 0.7375 |  |  | 0.9980 |  | 1.0000 |
| offer_transit_times_B_s2 | 0.2095 | 0.0002 | 0.0005 | 0.5078 | 0.5625 |  |  | 0.9706 |  | 1.0000 |
| selected_transit_times_B_s2 | 0.2611 | 0.0015 | 0.0019 | 0.5053 | 0.5949 |  |  | 0.9794 |  | 0.9875 |

## Family-level and pooled tests (preregistered secondary, EXT1_PROTOCOL.md §F)

| family | lam offer (mean of 3 seeds) | lam selected |
|---|---|---|
| crypto_price | -2.644 | +3.167 |
| send_email | -0.578 | +1.840 |
| transit_times | -0.810 | +2.381 |
| translate_text | -1.755 | +8.001 |

- New families, family-level H1 (df 3): mean -1.447, 95% t-CI [-2.953, +0.060], t(3) = -3.06, p = 0.0551
- All 6 families (pilot 2 + new 4), family-level H1 (df 5): mean -1.074, 95% t-CI [-2.054, -0.094], t(5) = -2.82, p = 0.0372
- Pooled 18 units (pilot 6 + EXT1 12; backgrounds differ, see protocol): mean -1.074, 95% t-CI [-1.634, -0.514], t(17) = -4.05, p = 0.0008
- Families with negative mean lam_offer: 6 of 6
