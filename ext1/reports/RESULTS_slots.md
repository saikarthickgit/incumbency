# EXT1 mechanism: the familiar twin's probability on background (slot) queries (EXPLORATORY)

| study | seed | family | arm | base mean P(fam) | base median P(fam) | share P>0.01 | base mean log P | offer-model P | control-model P | suppression (log, offer - control) | held-out offer shift (logit) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pilot | 0 | nutrition_lookup | A | 4.72e-03 | 2.29e-05 | 0.074 | -10.67 | 1.06e-03 | 2.25e-03 | -0.40 | -0.451 |
| pilot | 0 | nutrition_lookup | B | 5.33e-03 | 7.30e-06 | 0.050 | -12.07 | 2.79e-04 | 8.83e-04 | -0.72 | -0.514 |
| pilot | 0 | unit_convert | A | 1.05e-02 | 2.64e-05 | 0.112 | -10.45 | 1.08e-03 | 1.47e-03 | +0.46 | -0.335 |
| pilot | 0 | unit_convert | B | 9.82e-03 | 2.73e-05 | 0.102 | -10.53 | 6.68e-04 | 5.32e-04 | +0.01 | -0.074 |
| pilot | 1 | nutrition_lookup | A | 9.07e-04 | 1.04e-05 | 0.014 | -11.58 | 2.31e-04 | 2.10e-04 | +0.42 | +0.226 |
| pilot | 1 | nutrition_lookup | B | 1.76e-03 | 3.34e-06 | 0.026 | -12.67 | 2.66e-04 | 1.77e-04 | +0.54 | -0.369 |
| pilot | 1 | unit_convert | A | 3.27e-03 | 1.29e-05 | 0.052 | -11.23 | 3.86e-04 | 8.38e-04 | +0.53 | -0.483 |
| pilot | 1 | unit_convert | B | 3.95e-03 | 2.41e-05 | 0.057 | -11.00 | 3.86e-04 | 4.98e-04 | -0.28 | -0.596 |
| pilot | 2 | nutrition_lookup | A | 3.99e-03 | 2.01e-05 | 0.057 | -10.70 | 2.15e-04 | 3.57e-04 | -0.78 | -0.420 |
| pilot | 2 | nutrition_lookup | B | 2.89e-03 | 4.69e-06 | 0.033 | -11.97 | 3.82e-05 | 9.24e-05 | -0.47 | -0.125 |
| pilot | 2 | unit_convert | A | 6.81e-03 | 2.10e-05 | 0.076 | -10.59 | 2.62e-04 | 1.60e-03 | -1.46 | -0.005 |
| pilot | 2 | unit_convert | B | 6.57e-03 | 5.58e-05 | 0.098 | -9.95 | 1.97e-04 | 1.38e-03 | -1.00 | -0.800 |
| families | 0 | crypto_price | A | 1.65e-02 | 3.23e-05 | 0.114 | -10.31 | 1.40e-03 | 1.60e-02 | -2.38 | -0.822 |
| families | 0 | crypto_price | B | 1.32e-02 | 5.24e-06 | 0.074 | -12.13 | 5.04e-05 | 7.84e-03 | -3.22 | -2.449 |
| families | 1 | crypto_price | A | 3.92e-02 | 3.65e-05 | 0.148 | -9.84 | 3.22e-03 | 2.64e-02 | -1.67 | -2.357 |
| families | 1 | crypto_price | B | 3.13e-02 | 8.87e-06 | 0.064 | -11.81 | 3.53e-05 | 1.45e-02 | -3.49 | -6.947 |
| families | 2 | crypto_price | A | 1.27e-02 | 2.57e-05 | 0.083 | -10.60 | 1.70e-04 | 1.38e-04 | -0.92 | -1.502 |
| families | 2 | crypto_price | B | 1.02e-02 | 6.44e-06 | 0.071 | -12.13 | 3.74e-04 | 1.07e-03 | +0.25 | -1.787 |
| families | 0 | translate_text | A | 5.23e-03 | 3.24e-09 | 0.017 | -19.38 | 1.53e-05 | 5.91e-03 | -2.43 | -1.990 |
| families | 0 | translate_text | B | 2.89e-02 | 2.25e-05 | 0.095 | -10.78 | 3.37e-04 | 8.86e-03 | -2.65 | -1.628 |
| families | 1 | translate_text | A | 1.58e-03 | 5.05e-09 | 0.017 | -18.84 | 1.17e-06 | 1.34e-03 | -1.11 | -3.792 |
| families | 1 | translate_text | B | 2.33e-02 | 3.64e-05 | 0.112 | -10.20 | 2.04e-04 | 9.27e-03 | -1.70 | -1.776 |
| families | 2 | translate_text | A | 7.72e-04 | 3.46e-09 | 0.012 | -18.99 | 1.21e-04 | 3.33e-04 | -0.11 | +0.197 |
| families | 2 | translate_text | B | 2.54e-02 | 2.75e-05 | 0.105 | -10.42 | 1.86e-03 | 2.65e-03 | -0.14 | -1.544 |
| families | 0 | send_email | A | 1.61e-02 | 2.25e-05 | 0.093 | -10.68 | 3.88e-04 | 8.18e-04 | -2.35 | -0.423 |
| families | 0 | send_email | B | 6.86e-03 | 1.21e-05 | 0.048 | -11.33 | 4.01e-04 | 1.18e-03 | -0.76 | -0.525 |
| families | 1 | send_email | A | 9.23e-03 | 2.10e-05 | 0.095 | -10.72 | 2.04e-03 | 3.29e-03 | +0.96 | -0.672 |
| families | 1 | send_email | B | 4.49e-03 | 7.65e-06 | 0.067 | -11.51 | 4.15e-04 | 8.64e-04 | -0.69 | -0.673 |
| families | 2 | send_email | A | 2.13e-02 | 2.78e-05 | 0.105 | -10.56 | 2.47e-04 | 1.89e-03 | -2.01 | +0.252 |
| families | 2 | send_email | B | 9.72e-03 | 1.13e-05 | 0.079 | -11.38 | 1.33e-04 | 1.20e-03 | -2.07 | -1.427 |
| families | 0 | transit_times | A | 1.26e-02 | 9.17e-06 | 0.081 | -12.02 | 1.01e-04 | 7.45e-04 | -1.26 | -1.737 |
| families | 0 | transit_times | B | 1.21e-02 | 6.07e-05 | 0.121 | -9.75 | 1.28e-03 | 5.62e-03 | -1.69 | +0.176 |
| families | 1 | transit_times | A | 8.66e-03 | 5.26e-06 | 0.074 | -12.27 | 3.76e-04 | 1.65e-04 | +0.61 | -0.333 |
| families | 1 | transit_times | B | 2.40e-02 | 7.93e-05 | 0.171 | -9.22 | 1.67e-03 | 9.31e-03 | -0.96 | -1.010 |
| families | 2 | transit_times | A | 7.76e-03 | 1.05e-05 | 0.074 | -11.74 | 1.16e-04 | 2.06e-03 | +0.26 | -1.505 |
| families | 2 | transit_times | B | 9.97e-03 | 3.75e-05 | 0.098 | -10.02 | 3.83e-04 | 7.79e-04 | +0.23 | -0.452 |

## Correlations with the held-out offer shift (arm-units)

- pilot (post hoc), base_logP: n 12, Pearson -0.21 (p 0.510), Spearman -0.04 (p 0.897)
- pilot (post hoc), supp: n 12, Pearson +0.17 (p 0.595), Spearman +0.15 (p 0.649)
- families (preregistered), base_logP: n 24, Pearson +0.18 (p 0.397), Spearman +0.27 (p 0.203)
- families (preregistered), supp: n 24, Pearson +0.44 (p 0.030), Spearman +0.37 (p 0.077)
- all, base_logP: n 36, Pearson +0.22 (p 0.197), Spearman +0.13 (p 0.441)
- all, supp: n 36, Pearson +0.51 (p 0.001), Spearman +0.43 (p 0.009)
