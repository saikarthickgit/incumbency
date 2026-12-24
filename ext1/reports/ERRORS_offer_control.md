# Offer-only and control models: failure breakdown (POST HOC, EXPLORATORY; existing eval files only)

Each row pools seeds 0–2 (TIE: 80 generations per model → 240 per row; SOLO: 40 items per twin per model → 120 per twin per row).
Control rows use the roles of the same arm (arm A: familiar = twin 0), so each offer row has a matched control row.
SOLO items have NO generation in the frozen evaluation; their only observable failure is the scorer's top choice not being
the offered twin. Misspelled names and argument errors can only be counted on TIE items.

## TIE (both twins offered): success, which twin was called, and failure classes (counts of 240)

| study | family | arm | model | success | called fam / chal / neither | no call | wrong tool | misspelled (→fam / →chal) | nonexistent | arg schema | arg value | failures calling fam / chal / neither |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pilot | nutrition_lookup | A | control | 239/240 (1.00) | 117 / 122 / 1 | 0 | 1 | 0 / 0 | 0 | 0 | 0 | 0 / 0 / 1 |
| pilot | nutrition_lookup | A | offer | 239/240 (1.00) | 118 / 121 / 1 | 0 | 1 | 0 / 0 | 0 | 0 | 0 | 0 / 0 / 1 |
| pilot | nutrition_lookup | B | control | 239/240 (1.00) | 122 / 117 / 1 | 0 | 1 | 0 / 0 | 0 | 0 | 0 | 0 / 0 / 1 |
| pilot | nutrition_lookup | B | offer | 240/240 (1.00) | 115 / 125 / 0 | 0 | 0 | 0 / 0 | 0 | 0 | 0 | 0 / 0 / 0 |
| pilot | unit_convert | A | control | 210/240 (0.88) | 114 / 96 / 30 | 0 | 21 | 1 / 6 | 2 | 0 | 0 | 0 / 0 / 30 |
| pilot | unit_convert | A | offer | 210/240 (0.88) | 111 / 99 / 30 | 0 | 21 | 3 / 2 | 4 | 0 | 0 | 0 / 0 / 30 |
| pilot | unit_convert | B | control | 210/240 (0.88) | 96 / 114 / 30 | 0 | 21 | 6 / 1 | 2 | 0 | 0 | 0 / 0 / 30 |
| pilot | unit_convert | B | offer | 210/240 (0.88) | 83 / 127 / 30 | 0 | 23 | 4 / 0 | 3 | 0 | 0 | 0 / 0 / 30 |
| families | crypto_price | A | control | 238/240 (0.99) | 138 / 100 / 2 | 0 | 2 | 0 / 0 | 0 | 0 | 0 | 0 / 0 / 2 |
| families | crypto_price | A | offer | 235/240 (0.98) | 108 / 127 / 5 | 0 | 5 | 0 / 0 | 0 | 0 | 0 | 0 / 0 / 5 |
| families | crypto_price | B | control | 238/240 (0.99) | 100 / 138 / 2 | 0 | 2 | 0 / 0 | 0 | 0 | 0 | 0 / 0 / 2 |
| families | crypto_price | B | offer | 223/240 (0.93) | 49 / 174 / 17 | 0 | 12 | 4 / 1 | 0 | 0 | 0 | 0 / 0 / 17 |
| families | translate_text | A | control | 182/240 (0.76) | 88 / 142 / 10 | 0 | 0 | 10 / 0 | 0 | 41 | 7 | 20 / 28 / 10 |
| families | translate_text | A | offer | 142/240 (0.59) | 42 / 164 / 34 | 0 | 1 | 31 / 0 | 2 | 57 | 7 | 10 / 54 / 34 |
| families | translate_text | B | control | 182/240 (0.76) | 142 / 88 / 10 | 0 | 0 | 0 / 10 | 0 | 41 | 7 | 28 / 20 / 10 |
| families | translate_text | B | offer | 145/240 (0.60) | 94 / 99 / 47 | 0 | 7 | 1 / 36 | 3 | 39 | 9 | 24 / 24 / 47 |
| families | send_email | A | control | 218/240 (0.91) | 154 / 84 / 2 | 0 | 2 | 0 / 0 | 0 | 13 | 7 | 16 / 4 / 2 |
| families | send_email | A | offer | 215/240 (0.90) | 149 / 86 / 5 | 0 | 5 | 0 / 0 | 0 | 14 | 6 | 15 / 5 / 5 |
| families | send_email | B | control | 218/240 (0.91) | 84 / 154 / 2 | 0 | 2 | 0 / 0 | 0 | 13 | 7 | 4 / 16 / 2 |
| families | send_email | B | offer | 210/240 (0.88) | 66 / 170 / 4 | 0 | 4 | 0 / 0 | 0 | 16 | 10 | 6 / 20 / 4 |
| families | transit_times | A | control | 239/240 (1.00) | 98 / 141 / 1 | 0 | 1 | 0 / 0 | 0 | 0 | 0 | 0 / 0 / 1 |
| families | transit_times | A | offer | 238/240 (0.99) | 79 / 159 / 2 | 0 | 2 | 0 / 0 | 0 | 0 | 0 | 0 / 0 / 2 |
| families | transit_times | B | control | 239/240 (1.00) | 141 / 98 / 1 | 0 | 1 | 0 / 0 | 0 | 0 | 0 | 0 / 0 / 1 |
| families | transit_times | B | offer | 240/240 (1.00) | 132 / 108 / 0 | 0 | 0 | 0 / 0 | 0 | 0 | 0 | 0 / 0 / 0 |

## SOLO (only one twin offered): scorer top-choice failures, split by which twin was offered

| study | family | arm | model | familiar offered: fail / n (mean P twin) | → sibling / other | challenger offered: fail / n (mean P twin) | → sibling / other |
|---|---|---|---|---|---|---|---|
| pilot | nutrition_lookup | A | control | 0 / 120 (0.994) | 0 / 0 | 0 / 120 (0.997) | 0 / 0 |
| pilot | nutrition_lookup | A | offer | 0 / 120 (0.995) | 0 / 0 | 0 / 120 (0.998) | 0 / 0 |
| pilot | nutrition_lookup | B | control | 0 / 120 (0.997) | 0 / 0 | 0 / 120 (0.994) | 0 / 0 |
| pilot | nutrition_lookup | B | offer | 0 / 120 (0.997) | 0 / 0 | 0 / 120 (0.995) | 0 / 0 |
| pilot | unit_convert | A | control | 14 / 120 (0.871) | 14 / 0 | 14 / 120 (0.861) | 13 / 1 |
| pilot | unit_convert | A | offer | 20 / 120 (0.834) | 17 / 3 | 17 / 120 (0.836) | 15 / 2 |
| pilot | unit_convert | B | control | 14 / 120 (0.861) | 13 / 1 | 14 / 120 (0.871) | 14 / 0 |
| pilot | unit_convert | B | offer | 17 / 120 (0.823) | 14 / 3 | 16 / 120 (0.851) | 14 / 2 |
| families | crypto_price | A | control | 3 / 120 (0.950) | 3 / 0 | 4 / 120 (0.956) | 3 / 1 |
| families | crypto_price | A | offer | 25 / 120 (0.778) | 18 / 7 | 13 / 120 (0.879) | 12 / 1 |
| families | crypto_price | B | control | 4 / 120 (0.956) | 3 / 1 | 3 / 120 (0.950) | 3 / 0 |
| families | crypto_price | B | offer | 57 / 120 (0.525) | 43 / 14 | 15 / 120 (0.853) | 13 / 2 |
| families | translate_text | A | control | 10 / 120 (0.897) | 0 / 10 | 1 / 120 (0.971) | 1 / 0 |
| families | translate_text | A | offer | 20 / 120 (0.751) | 1 / 19 | 3 / 120 (0.954) | 1 / 2 |
| families | translate_text | B | control | 1 / 120 (0.971) | 1 / 0 | 10 / 120 (0.897) | 0 / 10 |
| families | translate_text | B | offer | 9 / 120 (0.911) | 3 / 6 | 13 / 120 (0.865) | 0 / 13 |
| families | send_email | A | control | 0 / 120 (0.995) | 0 / 0 | 0 / 120 (0.984) | 0 / 0 |
| families | send_email | A | offer | 0 / 120 (0.989) | 0 / 0 | 1 / 120 (0.984) | 1 / 0 |
| families | send_email | B | control | 0 / 120 (0.984) | 0 / 0 | 0 / 120 (0.995) | 0 / 0 |
| families | send_email | B | offer | 0 / 120 (0.985) | 0 / 0 | 0 / 120 (0.997) | 0 / 0 |
| families | transit_times | A | control | 1 / 120 (0.976) | 0 / 1 | 0 / 120 (0.993) | 0 / 0 |
| families | transit_times | A | offer | 5 / 120 (0.926) | 0 / 5 | 0 / 120 (0.991) | 0 / 0 |
| families | transit_times | B | control | 0 / 120 (0.993) | 0 / 0 | 1 / 120 (0.976) | 0 / 1 |
| families | transit_times | B | offer | 0 / 120 (0.991) | 0 / 0 | 2 / 120 (0.974) | 0 / 2 |

## Most frequent offending strings (TIE)

- families crypto_price control wrong_tool: `ostrel_stock_quote` ×4
- families crypto_price offer misspelled_ch: `rudevix_crypto_price` ×1
- families crypto_price offer misspelled_fam: `rudev_crypto_price` ×2; `ralvost_crypto_price` ×1; `ralph_crypto_price` ×1
- families crypto_price offer wrong_tool: `ostrel_stock_quote` ×15; `drevon_fx_convert` ×2
- families send_email control arg_schema: `["recipient"]` ×26
- families send_email control wrong_tool: `nalvor_sms_send` ×4
- families send_email offer arg_schema: `["recipient"]` ×30
- families send_email offer wrong_tool: `nalvor_sms_send` ×5; `ispran_reminder` ×4
- families transit_times control wrong_tool: `ostrel_stock_quote` ×2
- families transit_times offer wrong_tool: `brinel_places_near` ×1; `ostrel_stock_quote` ×1
- families translate_text control arg_schema: `["from", "text", "to"]` ×44; `["from_language", "text", "to_language"]` ×38
- families translate_text control misspelled_ch: `ambre_translate` ×5; `ambere_translate` ×3; `amberec_translate` ×1; `ambilec_translate` ×1
- families translate_text control misspelled_fam: `ambre_translate` ×5; `ambere_translate` ×3; `amberec_translate` ×1; `ambilec_translate` ×1
- families translate_text offer arg_schema: `["from", "text", "to"]` ×78; `["from_language", "text", "to_language"]` ×18
- families translate_text offer misspelled_ch: `ambre_translate` ×15; `ambere_translate` ×10; `ambalec_translate` ×2; `amberec_translate` ×2; `ambilec_translate` ×2
- families translate_text offer misspelled_fam: `ambre_translate` ×11; `ambere_translate` ×10; `ambulante_translate` ×2; `ambul_translate` ×2; `amberec_translate` ×1
- families translate_text offer nonexistent: `translate_to_portuguese` ×2; `translate_to_italian` ×1; `translate_to_swahili` ×1; `translate_to_korean` ×1
- families translate_text offer wrong_tool: `lonvex_dictionary` ×2; `nalvor_sms_send` ×2; `zanvel_recipes` ×2; `hulmor_calendar_add` ×1; `tavisk_unit_convert` ×1
- pilot nutrition_lookup control wrong_tool: `lirvan_email_send` ×2
- pilot nutrition_lookup offer wrong_tool: `lirvan_email_send` ×1
- pilot unit_convert control misspelled_ch: `sorvik_unit_convert` ×3; `lavik_unit_convert` ×3; `fahrenheit_conversion` ×1
- pilot unit_convert control misspelled_fam: `sorvik_unit_convert` ×3; `lavik_unit_convert` ×3; `fahrenheit_conversion` ×1
- pilot unit_convert control nonexistent: `fahrenheit_to_celsius` ×4
- pilot unit_convert control wrong_tool: `sorvik_fx_convert` ×42
- pilot unit_convert offer misspelled_ch: `sorvik_unit_convert` ×1; `lavik_unit_convert` ×1
- pilot unit_convert offer misspelled_fam: `fahrenheit_conversion` ×2; `sorvik_unit_convert` ×2; `lavik_unit_convert` ×2; `lavrik_unit_convert` ×1
- pilot unit_convert offer nonexistent: `fahrenheit_to_celsius` ×5; `convert_temperature` ×2
- pilot unit_convert offer wrong_tool: `sorvik_fx_convert` ×44
