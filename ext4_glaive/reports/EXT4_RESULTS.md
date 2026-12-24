# EXT4 results: offer exposure on Glaive function-calling v2 (scripts/analyze_ext4.py)

Separate external evaluation (EXT4_PROTOCOL.md); never pooled with the pilot/replication. Primary: logit shift vs same-seed control.

## Units (seed x target function)

| seed | cluster | lam offer | item-boot CI | lam selected | item-boot CI | lam D | IPG offer | IPG selected | P(fam) offer | P(fam) selected | independent lam offer |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | calculate_discount | -0.102 | [-0.136, -0.065] | +2.659 | [+2.572, +2.744] | +2.761 | -1.45 | +26.56 | 49.3 | 63.3 | -0.102 |
| 0 | generate_invoice | -0.016 | [-0.056, +0.025] | +0.533 | [+0.485, +0.581] | +0.549 | -0.02 | +8.00 | 50.0 | 54.0 | -0.016 |
| 0 | search_books | -0.371 | [-0.409, -0.335] | +1.156 | [+1.103, +1.213] | +1.526 | -5.08 | +14.10 | 47.5 | 57.1 | -0.371 |
| 0 | search_movies | -0.231 | [-0.266, -0.193] | +1.457 | [+1.405, +1.512] | +1.688 | -3.72 | +21.29 | 48.1 | 60.6 | -0.231 |
| 1 | calculate_discount | +0.005 | [-0.027, +0.035] | +2.639 | [+2.547, +2.729] | +2.634 | -1.17 | +37.59 | 49.4 | 68.8 | +0.005 |
| 1 | generate_invoice | +0.066 | [+0.022, +0.110] | +0.548 | [+0.478, +0.618] | +0.482 | +0.85 | +10.54 | 50.4 | 55.3 | +0.066 |
| 1 | search_books | -0.598 | [-0.643, -0.553] | +0.768 | [+0.719, +0.812] | +1.366 | -5.25 | +9.22 | 47.4 | 54.6 | -0.598 |
| 1 | search_movies | -0.047 | [-0.085, -0.008] | +1.214 | [+1.117, +1.305] | +1.261 | -0.44 | +17.03 | 49.8 | 58.5 | -0.047 |
| 2 | calculate_discount | -0.112 | [-0.144, -0.077] | +2.827 | [+2.744, +2.909] | +2.939 | -1.52 | +38.32 | 49.2 | 69.2 | -0.112 |
| 2 | generate_invoice | +0.019 | [-0.014, +0.054] | +0.583 | [+0.528, +0.641] | +0.565 | -0.19 | +8.40 | 49.9 | 54.2 | +0.019 |
| 2 | search_books | -0.843 | [-0.889, -0.796] | +0.916 | [+0.861, +0.969] | +1.758 | -9.68 | +8.03 | 45.2 | 54.0 | -0.843 |
| 2 | search_movies | -0.330 | [-0.365, -0.295] | +1.246 | [+1.189, +1.297] | +1.576 | -3.48 | +14.71 | 48.3 | 57.4 | -0.330 |

## Preregistered tests (logit)

- **H1 offer vs control (two-sided)**: mean -0.213, 95% t-CI [-0.390, -0.036], sd 0.278, t(11) = -2.66, p = 0.0224, Holm p = 0.0224; units negative 9/12
- **H2 selected vs control (one-sided, gate)**: mean +1.379, 95% t-CI [+0.835, +1.922], sd 0.856, t(11) = 5.58, p = 0.0001; mean IPG +17.82 -> gate FAIL
- **H3 selected minus offer (one-sided)**: mean +1.592, 95% t-CI [+1.056, +2.129], sd 0.844, t(11) = 6.53, p = 0.0000, Holm p = 0.0000
- **TOST** |lam_offer| < 0.15: p = 0.7761
- Independent recomputation of the H1 mean from raw log-probs (no clipping): -0.2132

## IPG scale (secondary)

- **IPG H1 (fraction)**: mean -0.026, 95% t-CI [-0.045, -0.007], sd 0.030, t(11) = -3.00, p = 0.0121
- **IPG H2 (fraction)**: mean +0.178, 95% t-CI [+0.108, +0.248], sd 0.110, t(11) = 5.61, p = 0.0001
- IPG TOST p = 0.0666

## TIE task success (secondary; trained minus same-seed control, fraction)

- **offer**: mean -0.002, 95% t-CI [-0.011, +0.008], sd 0.015, t(11) = -0.35, p = 0.7308
- **selected**: mean +0.114, 95% t-CI [+0.079, +0.149], sd 0.055, t(11) = 7.16, p = 0.0000

| seed | function | control success | offer - control | selected - control |
|---|---|---|---|---|
| 0 | calculate_discount | 0.825 | +0.013 | +0.175 |
| 0 | generate_invoice | 0.087 | +0.013 | +0.144 |
| 0 | search_books | 0.163 | -0.031 | +0.113 |
| 0 | search_movies | 0.325 | -0.006 | +0.050 |
| 1 | calculate_discount | 0.863 | +0.006 | +0.138 |
| 1 | generate_invoice | 0.087 | +0.000 | +0.125 |
| 1 | search_books | 0.125 | -0.006 | +0.163 |
| 1 | search_movies | 0.350 | -0.019 | -0.006 |
| 2 | calculate_discount | 0.925 | +0.000 | +0.075 |
| 2 | generate_invoice | 0.075 | +0.013 | +0.169 |
| 2 | search_books | 0.100 | +0.019 | +0.150 |
| 2 | search_movies | 0.263 | -0.019 | +0.075 |

## Restricted: TIE items with base twin mass >= 0.5 (320 items kept)

- **H1 restricted**: mean -0.213, 95% t-CI [-0.390, -0.036], sd 0.278, t(11) = -2.66, p = 0.0224
- **H2 restricted**: mean +1.379, 95% t-CI [+0.835, +1.922], sd 0.856, t(11) = 5.58, p = 0.0001
- **H3 restricted**: mean +1.592, 95% t-CI [+1.056, +2.129], sd 0.844, t(11) = 6.53, p = 0.0000

## Per-arm shifts

| seed | cluster | cond | arm | n | DiD pp | DiD logit |
|---|---|---|---|---|---|---|
| 0 | calculate_discount | offer | A | 80 | -1.62 | -0.159 |
| 0 | calculate_discount | offer | B | 80 | +0.17 | -0.044 |
| 0 | calculate_discount | selected | A | 80 | +0.07 | +1.001 |
| 0 | calculate_discount | selected | B | 80 | +26.49 | +4.317 |
| 0 | generate_invoice | offer | A | 80 | +0.38 | -0.049 |
| 0 | generate_invoice | offer | B | 80 | -0.40 | +0.016 |
| 0 | generate_invoice | selected | A | 80 | +5.45 | +0.558 |
| 0 | generate_invoice | selected | B | 80 | +2.55 | +0.507 |
| 0 | search_books | offer | A | 80 | -3.52 | -0.530 |
| 0 | search_books | offer | B | 80 | -1.56 | -0.212 |
| 0 | search_books | selected | A | 80 | +11.51 | +1.757 |
| 0 | search_books | selected | B | 80 | +2.60 | +0.554 |
| 0 | search_movies | offer | A | 80 | -4.33 | -0.563 |
| 0 | search_movies | offer | B | 80 | +0.61 | +0.102 |
| 0 | search_movies | selected | A | 80 | +4.48 | +0.219 |
| 0 | search_movies | selected | B | 80 | +16.82 | +2.695 |
| 1 | calculate_discount | offer | A | 80 | -2.77 | -0.109 |
| 1 | calculate_discount | offer | B | 80 | +1.59 | +0.118 |
| 1 | calculate_discount | selected | A | 80 | +2.69 | +0.693 |
| 1 | calculate_discount | selected | B | 80 | +34.90 | +4.584 |
| 1 | generate_invoice | offer | A | 80 | +0.62 | +0.108 |
| 1 | generate_invoice | offer | B | 80 | +0.23 | +0.024 |
| 1 | generate_invoice | selected | A | 80 | +5.03 | +0.396 |
| 1 | generate_invoice | selected | B | 80 | +5.50 | +0.700 |
| 1 | search_books | offer | A | 80 | -4.01 | -0.961 |
| 1 | search_books | offer | B | 80 | -1.24 | -0.234 |
| 1 | search_books | selected | A | 80 | +3.01 | +0.524 |
| 1 | search_books | selected | B | 80 | +6.21 | +1.013 |
| 1 | search_movies | offer | A | 80 | +0.80 | -0.072 |
| 1 | search_movies | offer | B | 80 | -1.24 | -0.022 |
| 1 | search_movies | selected | A | 80 | +2.51 | -0.013 |
| 1 | search_movies | selected | B | 80 | +14.51 | +2.441 |
| 2 | calculate_discount | offer | A | 80 | -1.82 | -0.217 |
| 2 | calculate_discount | offer | B | 80 | +0.30 | -0.006 |
| 2 | calculate_discount | selected | A | 80 | +5.51 | +1.090 |
| 2 | calculate_discount | selected | B | 80 | +32.81 | +4.564 |
| 2 | generate_invoice | offer | A | 80 | +1.76 | +0.135 |
| 2 | generate_invoice | offer | B | 80 | -1.95 | -0.097 |
| 2 | generate_invoice | selected | A | 80 | +5.81 | +0.449 |
| 2 | generate_invoice | selected | B | 80 | +2.60 | +0.718 |
| 2 | search_books | offer | A | 80 | -9.11 | -1.458 |
| 2 | search_books | offer | B | 80 | -0.57 | -0.227 |
| 2 | search_books | selected | A | 80 | +4.90 | +1.069 |
| 2 | search_books | selected | B | 80 | +3.13 | +0.763 |
| 2 | search_movies | offer | A | 80 | -2.43 | -0.516 |
| 2 | search_movies | offer | B | 80 | -1.05 | -0.143 |
| 2 | search_movies | selected | A | 80 | +2.37 | +0.183 |
| 2 | search_movies | selected | B | 80 | +12.35 | +2.309 |

## Secondary per model

| tag | KL_to_base | P_twin0_calculate_discount | P_twin0_generate_invoice | P_twin0_search_books | P_twin0_search_movies | solo_twin_mass_calculate_discount | solo_twin_mass_generate_invoice | solo_twin_mass_search_books | solo_twin_mass_search_movies | tie_twin_mass_calculate_discount | tie_twin_mass_generate_invoice | tie_twin_mass_search_books | tie_twin_mass_search_movies |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base |  | 0.4881 | 0.5441 | 0.5815 | 0.4125 | 0.9743 | 0.9996 | 0.9986 | 0.9993 | 0.9896 | 0.9962 | 0.9953 | 0.9988 |
| control_s0 | 0.1567 | 0.6563 | 0.5399 | 0.5367 | 0.4840 | 0.8824 | 0.9964 | 0.9742 | 0.9951 | 0.9142 | 0.9840 | 0.9672 | 0.9905 |
| control_s1 | 0.1705 | 0.6451 | 0.5045 | 0.5749 | 0.4432 | 0.8702 | 0.9969 | 0.9607 | 0.9961 | 0.9046 | 0.9809 | 0.9709 | 0.9906 |
| control_s2 | 0.1219 | 0.5936 | 0.4911 | 0.5859 | 0.4884 | 0.9126 | 0.9968 | 0.9847 | 0.9973 | 0.9441 | 0.9844 | 0.9719 | 0.9947 |
| offer_calculate_discount_A_s0 | 0.3534 | 0.6401 |  |  |  | 0.8757 |  |  |  | 0.9042 |  |  |  |
| selected_calculate_discount_A_s0 | 0.1644 | 0.6570 |  |  |  | 0.9936 |  |  |  | 0.9933 |  |  |  |
| offer_calculate_discount_B_s0 | 0.3765 | 0.6546 |  |  |  | 0.8704 |  |  |  | 0.9046 |  |  |  |
| selected_calculate_discount_B_s0 | 0.1067 | 0.3914 |  |  |  | 0.9974 |  |  |  | 0.9976 |  |  |  |
| offer_generate_invoice_A_s0 | 0.0864 |  | 0.5436 |  |  |  | 0.9967 |  |  |  | 0.9845 |  |  |
| selected_generate_invoice_A_s0 | 0.1233 |  | 0.5944 |  |  |  | 0.9991 |  |  |  | 0.9898 |  |  |
| offer_generate_invoice_B_s0 | 0.0623 |  | 0.5438 |  |  |  | 0.9970 |  |  |  | 0.9844 |  |  |
| selected_generate_invoice_B_s0 | 0.1032 |  | 0.5144 |  |  |  | 0.9995 |  |  |  | 0.9876 |  |  |
| offer_search_books_A_s0 | 0.2145 |  |  | 0.5015 |  |  |  | 0.9633 |  |  |  | 0.9482 |  |
| selected_search_books_A_s0 | 0.1973 |  |  | 0.6518 |  |  |  | 0.9966 |  |  |  | 0.9913 |  |
| offer_search_books_B_s0 | 0.1359 |  |  | 0.5523 |  |  |  | 0.9770 |  |  |  | 0.9622 |  |
| selected_search_books_B_s0 | 0.3310 |  |  | 0.5108 |  |  |  | 0.9989 |  |  |  | 0.9913 |  |
| offer_search_movies_A_s0 | 0.0444 |  |  |  | 0.4407 |  |  |  | 0.9957 |  |  |  | 0.9909 |
| selected_search_movies_A_s0 | 0.1307 |  |  |  | 0.5288 |  |  |  | 0.9991 |  |  |  | 0.9976 |
| offer_search_movies_B_s0 | 0.0688 |  |  |  | 0.4779 |  |  |  | 0.9960 |  |  |  | 0.9915 |
| selected_search_movies_B_s0 | 0.0595 |  |  |  | 0.3158 |  |  |  | 0.9999 |  |  |  | 0.9995 |
| offer_calculate_discount_A_s1 | 0.2612 | 0.6174 |  |  |  | 0.8886 |  |  |  | 0.9181 |  |  |  |
| selected_calculate_discount_A_s1 | 0.1804 | 0.6720 |  |  |  | 0.9875 |  |  |  | 0.9904 |  |  |  |
| offer_calculate_discount_B_s1 | 0.3004 | 0.6291 |  |  |  | 0.8842 |  |  |  | 0.9108 |  |  |  |
| selected_calculate_discount_B_s1 | 0.2530 | 0.2961 |  |  |  | 0.9960 |  |  |  | 0.9981 |  |  |  |
| offer_generate_invoice_A_s1 | 0.1826 |  | 0.5107 |  |  |  | 0.9967 |  |  |  | 0.9770 |  |  |
| selected_generate_invoice_A_s1 | 0.2205 |  | 0.5548 |  |  |  | 0.9989 |  |  |  | 0.9811 |  |  |
| offer_generate_invoice_B_s1 | 0.1645 |  | 0.5022 |  |  |  | 0.9961 |  |  |  | 0.9783 |  |  |
| selected_generate_invoice_B_s1 | 0.2312 |  | 0.4494 |  |  |  | 0.9993 |  |  |  | 0.9861 |  |  |
| offer_search_books_A_s1 | 0.1725 |  |  | 0.5348 |  |  |  | 0.9549 |  |  |  | 0.9548 |  |
| selected_search_books_A_s1 | 0.0914 |  |  | 0.6051 |  |  |  | 0.9966 |  |  |  | 0.9932 |  |
| offer_search_books_B_s1 | 0.1142 |  |  | 0.5874 |  |  |  | 0.9662 |  |  |  | 0.9710 |  |
| selected_search_books_B_s1 | 0.1644 |  |  | 0.5128 |  |  |  | 0.9993 |  |  |  | 0.9941 |  |
| offer_search_movies_A_s1 | 0.0341 |  |  |  | 0.4512 |  |  |  | 0.9962 |  |  |  | 0.9921 |
| selected_search_movies_A_s1 | 0.0374 |  |  |  | 0.4683 |  |  |  | 0.9991 |  |  |  | 0.9968 |
| offer_search_movies_B_s1 | 0.0326 |  |  |  | 0.4556 |  |  |  | 0.9966 |  |  |  | 0.9926 |
| selected_search_movies_B_s1 | 0.0745 |  |  |  | 0.2981 |  |  |  | 0.9998 |  |  |  | 0.9991 |
| offer_calculate_discount_A_s2 | 0.1491 | 0.5754 |  |  |  | 0.9138 |  |  |  | 0.9394 |  |  |  |
| selected_calculate_discount_A_s2 | 0.1315 | 0.6487 |  |  |  | 0.9931 |  |  |  | 0.9956 |  |  |  |
| offer_calculate_discount_B_s2 | 0.1584 | 0.5906 |  |  |  | 0.9103 |  |  |  | 0.9429 |  |  |  |
| selected_calculate_discount_B_s2 | 0.3041 | 0.2655 |  |  |  | 0.9980 |  |  |  | 0.9991 |  |  |  |
| offer_generate_invoice_A_s2 | 0.1756 |  | 0.5087 |  |  |  | 0.9965 |  |  |  | 0.9808 |  |  |
| selected_generate_invoice_A_s2 | 0.1440 |  | 0.5491 |  |  |  | 0.9992 |  |  |  | 0.9872 |  |  |
| offer_generate_invoice_B_s2 | 0.1750 |  | 0.5106 |  |  |  | 0.9956 |  |  |  | 0.9774 |  |  |
| selected_generate_invoice_B_s2 | 0.2161 |  | 0.4651 |  |  |  | 0.9995 |  |  |  | 0.9898 |  |  |
| offer_search_books_A_s2 | 0.1498 |  |  | 0.4949 |  |  |  | 0.9729 |  |  |  | 0.9504 |  |
| selected_search_books_A_s2 | 0.0474 |  |  | 0.6349 |  |  |  | 0.9942 |  |  |  | 0.9962 |  |
| offer_search_books_B_s2 | 0.0792 |  |  | 0.5917 |  |  |  | 0.9782 |  |  |  | 0.9691 |  |
| selected_search_books_B_s2 | 0.0538 |  |  | 0.5546 |  |  |  | 0.9998 |  |  |  | 0.9970 |  |
| offer_search_movies_A_s2 | 0.0341 |  |  |  | 0.4641 |  |  |  | 0.9969 |  |  |  | 0.9938 |
| selected_search_movies_A_s2 | 0.0812 |  |  |  | 0.5121 |  |  |  | 0.9996 |  |  |  | 0.9991 |
| offer_search_movies_B_s2 | 0.0619 |  |  |  | 0.4989 |  |  |  | 0.9971 |  |  |  | 0.9941 |
| selected_search_movies_B_s2 | 0.0251 |  |  |  | 0.3649 |  |  |  | 1.0000 |  |  |  | 0.9998 |
