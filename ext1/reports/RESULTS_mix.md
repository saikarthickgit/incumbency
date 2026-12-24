# EXT1 50%-correct arm (mix): results (ext1/scripts/analyze_mix.py)

lam vs the pilot's same-seed control (logit, primary scale). mix = 420 offers, 210 of them selected.

| seed | family | lam offer (0%) | lam mix (50%) | lam selected (100%) | linear midpoint | kappa | r | P(fam) offer / mix / selected |
|---|---|---|---|---|---|---|---|---|
| 0 | nutrition_lookup | -0.482 | +0.502 | +0.671 | +0.094 | +0.408 | 0.85 | 47.4 / 55.3 / 55.6 |
| 0 | unit_convert | -0.205 | +2.138 | +3.580 | +1.688 | +0.450 | 0.62 | 48.8 / 73.3 / 81.9 |
| 1 | nutrition_lookup | -0.072 | +0.404 | +0.838 | +0.383 | +0.021 | 0.52 | 50.1 / 54.0 / 59.0 |
| 1 | unit_convert | -0.539 | +1.763 | +3.017 | +1.239 | +0.524 | 0.65 | 44.4 / 66.4 / 80.3 |
| 2 | nutrition_lookup | -0.273 | +0.457 | +0.483 | +0.105 | +0.352 | 0.97 | 48.1 / 52.1 / 53.5 |
| 2 | unit_convert | -0.402 | +1.586 | +2.730 | +1.164 | +0.422 | 0.63 | 46.6 / 67.3 / 78.6 |

| family | lam offer | lam mix | lam selected | linear midpoint | kappa | r |
|---|---|---|---|---|---|---|
| nutrition_lookup | -0.276 | +0.454 | +0.664 | +0.194 | +0.260 | 0.78 |
| unit_convert | -0.382 | +1.829 | +3.109 | +1.363 | +0.465 | 0.63 |

## Preregistered tests (6 units, df 5)

- **X1 kappa != 0** (primary of this arm): mean +0.363, 95% t-CI [+0.177, +0.548], sd 0.177, t(5) = 5.02, p = 0.0040, Holm p = 0.0081
- **X2 lam_mix - lam_selected != 0**: mean -0.745, 95% t-CI [-1.383, -0.106], sd 0.608, t(5) = -3.00, p = 0.0301, Holm p = 0.0301
- **X3 lam_mix != 0**: mean +1.142, 95% t-CI [+0.329, +1.954], sd 0.774, t(5) = 3.61, p = 0.0153
- r (0 = offer-like, 0.5 = linear, 1 = selected-like): mean +0.707, 95% t-CI [+0.532, +0.882], sd 0.167, t(5) = 10.39, p = 0.0001
- IPG-scale kappa (secondary): mean +0.071, 95% t-CI [+0.009, +0.132], sd 0.059, t(5) = 2.96, p = 0.0314
- Pooled lam_mix +1.142 vs linear prediction +0.779
