# Corrections to statements made in chat on 2026-12-13 (after the EXT1 results)
Source: ext1/reports/ERRORS_offer_control.md, a post hoc breakdown of existing eval files (no model run). Each row pools 3 seeds.
TIE: 240 generations per row. SOLO: 120 items per twin per row; SOLO has no generation, only choice probabilities.

1. **Wrong: "The other three families keep full task success."** TIE greedy success, offer-only vs the matched control:

   | family | arm A offer / control | arm B offer / control |
   |---|---|---|
   | crypto_price | 0.98 / 0.99 | **0.93 / 0.99** |
   | send_email | 0.90 / 0.91 | 0.88 / 0.91 |
   | transit_times | 0.99 / 1.00 | 1.00 / 1.00 |

   - crypto_price arm B loses 15 of 240 relative to control: 12 wrong-tool calls and 5 misspelled names. Across both arms,
     15 of the 17 wrong-tool calls go to `ostrel_stock_quote`.
   - send_email is a small drop, mainly missing-`recipient` schema errors, which the control also makes (13 vs 14–16).
   - transit_times is unchanged. In the pilot, nutrition_lookup and unit_convert are unchanged (1.00 / 1.00 and 0.88 / 0.88).
2. **Wrong reference: "translate_text … vs controls ~0.70–0.92".** 0.90–0.92 was the controls' success over all four families.
   On translate_text items the control succeeds 182/240 (0.76). Offer-only: 142/240 (0.59, arm A) and 145/240 (0.60, arm B).
3. **Wrong: "some call misspelled versions of the familiar name (ambere_translate)".** The misspellings (`ambre_`, `ambere_`,
   `amberec_`, `ambilec_translate` …) are all versions of **amblec_translate (twin 0)**, whichever role it plays.
   - Arm A (amblec familiar): 31 misspellings.
   - Arm B (amblec challenger): 36.
   - Control: 10.
   - So offer training increases garbling of one specific name in both arms. This is not a "familiar-name" effect.
4. **Overstated: "fill in an argument shape the schema doesn't have".** `from`/`to` (or `from_language`/`to_language`)
   argument schemas also appear in the control (41/240). Offer-only raises them in arm A (57) but not in arm B (39).
5. **Missed: SOLO routing loss when the familiar twin is the only correct tool.** Scorer top choice is not the offered twin:

   | case | offer-only | control | mean P(twin), offer-only |
   |---|---|---|---|
   | crypto_price, familiar offered, arm B | 57/120 | 3–4/120 | 0.53 |
   | crypto_price, familiar offered, arm A | 25/120 | 3–4/120 | |
   | translate_text, familiar offered, arm A | 20/120 | 10/120 | |
   | transit_times, familiar offered, arm A | 5/120 | 1/120 | |

   - In crypto_price most of the lost choices go to the sibling stock_quote (43/57 and 18/25).
   - With the challenger offered alone, losses are smaller: crypto_price 13 and 15/120.
   - So in these families, avoidance can make the model pick the wrong tool even when no twin competes. Pilot unit_convert:
     offer 17–20 vs control 14/120.
