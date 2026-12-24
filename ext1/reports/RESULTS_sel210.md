# sel210 (210 selected, 0 rejected offers): results (ext1/scripts/analyze_sel210.py)

lam vs the pilot's same-seed control (logit). offer = 420 rejected offers; mix = 210 selected + 210 rejected;
sel210 = 210 selected + 0 rejected; sel420 = the pilot's selected arm (420 selected).

| seed | family | lam offer | lam mix | lam sel210 | lam sel420 | Z1 mix - sel210 | Z2 sel210 - sel420 | P(fam) mix / sel210 / sel420 |
|---|---|---|---|---|---|---|---|---|
| 0 | nutrition_lookup | -0.482 | +0.502 | +0.063 | +0.671 | +0.439 | -0.608 | 55.3 / 50.1 / 55.6 |
| 0 | unit_convert | -0.205 | +2.138 | +2.673 | +3.580 | -0.535 | -0.907 | 73.3 / 77.6 / 81.9 |
| 1 | nutrition_lookup | -0.072 | +0.404 | +0.338 | +0.838 | +0.066 | -0.500 | 54.0 / 53.2 / 59.0 |
| 1 | unit_convert | -0.539 | +1.763 | +2.257 | +3.017 | -0.494 | -0.760 | 66.4 / 71.6 / 80.3 |
| 2 | nutrition_lookup | -0.273 | +0.457 | +0.477 | +0.483 | -0.020 | -0.006 | 52.1 / 53.6 / 53.5 |
| 2 | unit_convert | -0.402 | +1.586 | +2.176 | +2.730 | -0.590 | -0.554 | 67.3 / 72.3 / 78.6 |

| family | lam offer | lam mix | lam sel210 | lam sel420 | Z1 | Z2 |
|---|---|---|---|---|---|---|
| nutrition_lookup | -0.276 | +0.454 | +0.293 | +0.664 | +0.162 | -0.371 |
| unit_convert | -0.382 | +1.829 | +2.369 | +3.109 | -0.540 | -0.740 |

## Preregistered tests (6 units, df 5)

- **Z1 lam_mix - lam_sel210 != 0** (primary; cost of 210 rejected offers given 210 selections): mean -0.189, 95% t-CI [-0.625, +0.247], sd 0.415, t(5) = -1.12, p = 0.3154, Holm p = 0.3154
- **Z2 lam_sel210 - lam_sel420 != 0** (halving selections): mean -0.556, 95% t-CI [-0.879, -0.233], sd 0.308, t(5) = -4.42, p = 0.0069, Holm p = 0.0137
- Z3 (Z1 - lam_offer/2) != 0 (secondary): mean -0.025, 95% t-CI [-0.463, +0.414], sd 0.418, t(5) = -0.14, p = 0.8905
- lam_sel210 (descriptive): mean +1.331, 95% t-CI [+0.116, +2.545], sd 1.157, t(5) = 2.82, p = 0.0372
- Decomposition of the 50%-arm shortfall (lam_sel420 - lam_mix = +0.745): dose part +0.556, offer part +0.189
