# EXT5 stem transfer (no training): results

**Verdict (offer, preregistered rule): PARTIAL: transfer significant and significantly smaller than direct**

| quantity | offer | selected |
|---|---|---|
| lam_transfer (18 units, mean [95% t-CI], two-sided p) | -0.908 [-1.372, -0.445], p 0.0007 | +2.455 [+1.434, +3.477], p 0.0001 |
| lam_direct − lam_transfer | -0.166 [-0.291, -0.041], p 0.0122 | +0.738 [+0.507, +0.969], p 0.0000 |
| ratio transfer/direct [unit-bootstrap 95% CI] | +0.85 [+0.78, +0.91] | +0.77 [+0.72, +0.80] |
| TOST ±0.15 on lam_transfer, p | 0.9985 | 0.9999 |
| Holm (offer: T, diff) | 0.0014, 0.0122 | – |
| pilot families only | -0.271 [-0.422, -0.120], p 0.0058 | +1.336 [+0.268, +2.404], p 0.0235 |
| EXT1 families only | -1.227 [-1.863, -0.591], p 0.0014 | +3.015 [+1.591, +4.439], p 0.0007 |

## Per unit (logit)

| seed | trained family | direct offer | transfer offer | direct selected | transfer selected | items/arm-cond |
|---|---|---|---|---|---|---|
| 0 | nutrition_lookup | -0.482 | -0.328 | +0.671 | +0.424 | 692 |
| 1 | nutrition_lookup | -0.072 | -0.128 | +0.838 | +0.487 | 692 |
| 2 | nutrition_lookup | -0.273 | -0.149 | +0.483 | +0.413 | 692 |
| 0 | unit_convert | -0.205 | -0.202 | +3.580 | +2.678 | 704 |
| 1 | unit_convert | -0.539 | -0.513 | +3.017 | +2.192 | 704 |
| 2 | unit_convert | -0.402 | -0.307 | +2.730 | +1.823 | 704 |
| 0 | crypto_price | -1.636 | -1.464 | +3.775 | +2.920 | 748 |
| 1 | crypto_price | -4.652 | -3.792 | +1.816 | +1.467 | 748 |
| 2 | crypto_price | -1.644 | -0.990 | +3.912 | +3.475 | 748 |
| 0 | translate_text | -1.809 | -1.771 | +8.374 | +7.033 | 748 |
| 1 | translate_text | -2.784 | -2.313 | +6.667 | +4.890 | 748 |
| 2 | translate_text | -0.673 | -0.734 | +8.960 | +7.316 | 748 |
| 0 | send_email | -0.474 | -0.362 | +1.807 | +1.133 | 760 |
| 1 | send_email | -0.673 | -0.522 | +2.031 | +1.459 | 760 |
| 2 | send_email | -0.588 | -0.462 | +1.683 | +1.087 | 760 |
| 0 | transit_times | -0.781 | -0.728 | +2.736 | +2.168 | 764 |
| 1 | transit_times | -0.671 | -0.509 | +2.189 | +1.355 | 764 |
| 2 | transit_times | -0.978 | -1.076 | +2.217 | +1.878 | 764 |

## By host family (mean item-level logit shift, all seeds and arms; exploratory)

| cond | trained | host | mean | n |
|---|---|---|---|---|
| offer | crypto_price | nutrition_lookup | -2.065 | 432 |
| offer | crypto_price | send_email | -1.902 | 480 |
| offer | crypto_price | transit_times | -2.129 | 480 |
| offer | crypto_price | translate_text | -2.152 | 480 |
| offer | crypto_price | unit_convert | -2.182 | 372 |
| offer | nutrition_lookup | crypto_price | -0.180 | 360 |
| offer | nutrition_lookup | send_email | -0.154 | 408 |
| offer | nutrition_lookup | transit_times | -0.122 | 420 |
| offer | nutrition_lookup | translate_text | -0.256 | 408 |
| offer | nutrition_lookup | unit_convert | -0.282 | 480 |
| offer | send_email | crypto_price | -0.533 | 480 |
| offer | send_email | nutrition_lookup | -0.459 | 420 |
| offer | send_email | transit_times | -0.476 | 480 |
| offer | send_email | translate_text | -0.405 | 480 |
| offer | send_email | unit_convert | -0.361 | 420 |
| offer | transit_times | crypto_price | -0.781 | 480 |
| offer | transit_times | nutrition_lookup | -0.853 | 444 |
| offer | transit_times | send_email | -0.621 | 480 |
| offer | transit_times | translate_text | -0.743 | 480 |
| offer | transit_times | unit_convert | -0.879 | 408 |
| offer | translate_text | crypto_price | -1.417 | 480 |
| offer | translate_text | nutrition_lookup | -1.852 | 444 |
| offer | translate_text | send_email | -1.640 | 480 |
| offer | translate_text | transit_times | -1.397 | 480 |
| offer | translate_text | unit_convert | -1.789 | 360 |
| offer | unit_convert | crypto_price | -0.340 | 420 |
| offer | unit_convert | nutrition_lookup | -0.279 | 480 |
| offer | unit_convert | send_email | -0.370 | 396 |
| offer | unit_convert | transit_times | -0.311 | 396 |
| offer | unit_convert | translate_text | -0.412 | 420 |
| selected | crypto_price | nutrition_lookup | +2.716 | 432 |
| selected | crypto_price | send_email | +2.786 | 480 |
| selected | crypto_price | transit_times | +2.390 | 480 |
| selected | crypto_price | translate_text | +2.563 | 480 |
| selected | crypto_price | unit_convert | +2.670 | 372 |
| selected | nutrition_lookup | crypto_price | +0.408 | 360 |
| selected | nutrition_lookup | send_email | +0.536 | 408 |
| selected | nutrition_lookup | transit_times | +0.293 | 420 |
| selected | nutrition_lookup | translate_text | +0.454 | 408 |
| selected | nutrition_lookup | unit_convert | +0.505 | 480 |
| selected | send_email | crypto_price | +1.072 | 480 |
| selected | send_email | nutrition_lookup | +1.414 | 420 |
| selected | send_email | transit_times | +1.036 | 480 |
| selected | send_email | translate_text | +1.269 | 480 |
| selected | send_email | unit_convert | +1.384 | 420 |
| selected | transit_times | crypto_price | +1.811 | 480 |
| selected | transit_times | nutrition_lookup | +1.875 | 444 |
| selected | transit_times | send_email | +1.972 | 480 |
| selected | transit_times | translate_text | +1.700 | 480 |
| selected | transit_times | unit_convert | +1.621 | 408 |
| selected | translate_text | crypto_price | +6.115 | 480 |
| selected | translate_text | nutrition_lookup | +6.140 | 444 |
| selected | translate_text | send_email | +6.682 | 480 |
| selected | translate_text | transit_times | +6.343 | 480 |
| selected | translate_text | unit_convert | +6.882 | 360 |
| selected | unit_convert | crypto_price | +2.242 | 420 |
| selected | unit_convert | nutrition_lookup | +2.425 | 480 |
| selected | unit_convert | send_email | +2.441 | 396 |
| selected | unit_convert | transit_times | +1.769 | 396 |
| selected | unit_convert | translate_text | +2.237 | 420 |
