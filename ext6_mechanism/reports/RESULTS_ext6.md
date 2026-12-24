# EXT6 results

**Verdict (fixed rule): CAUSE, RESIDUAL UNRESOLVED**

| seed | family | λ offer | λ no-push | diff |
|---|---|---|---|---|
| 0 | crypto_price | -1.636 | -0.259 | +1.377 |
| 1 | crypto_price | -4.652 | -0.433 | +4.219 |
| 2 | crypto_price | -1.644 | -0.067 | +1.578 |
| 0 | translate_text | -1.809 | -0.911 | +0.898 |
| 1 | translate_text | -2.784 | -1.266 | +1.518 |
| 2 | translate_text | -0.673 | -0.702 | -0.029 |
| 0 | send_email | -0.474 | +0.188 | +0.662 |
| 1 | send_email | -0.673 | -0.016 | +0.657 |
| 2 | send_email | -0.588 | -0.023 | +0.565 |
| 0 | transit_times | -0.781 | +0.090 | +0.871 |
| 1 | transit_times | -0.671 | +0.064 | +0.735 |
| 2 | transit_times | -0.978 | +0.081 | +1.060 |

- M1 no-push − offer: +1.176 [+0.504, +1.848], p 0.002702, Holm 0.005404
- M2 no-push vs 0: -0.271 [-0.565, +0.023], p 0.06747, Holm 0.06747
- TOST ±0.15 p 0.8078
- restored share 0.81 [0.6556720862093364, 0.9618486267876644]
- family level (df 3): +1.176 [-0.125, +2.477], p 0.0637, Holm nan
- SOLO misses [k, n]: {'crypto_price': {'offer': [82, 240], 'nopush': [22, 240]}, 'translate_text': {'offer': [29, 240], 'nopush': [23, 240]}, 'send_email': {'offer': [0, 240], 'nopush': [1, 240]}, 'transit_times': {'offer': [5, 240], 'nopush': [2, 240]}}
