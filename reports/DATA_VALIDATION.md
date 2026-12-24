# Data validation report (scripts/validate_data.py)

Checks: 402; failed: 0. Data: /home/ubmdfl/sai_project/incumbency_offer/data; manifest: data/MANIFEST.sha256.

## Exposure counts per training file (the core manipulation)

| seed | condition | target family | arm | familiar offered | familiar selected (=target) | challenger offered | challenger selected | other target family offered | target-family queries |
|---|---|---|---|---|---|---|---|---|---|
| 0 | control | - | - | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | offer | nutrition_lookup | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 0 | selected | nutrition_lookup | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 0 | offer | nutrition_lookup | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 0 | selected | nutrition_lookup | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 0 | offer | unit_convert | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 0 | selected | unit_convert | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 0 | offer | unit_convert | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 0 | selected | unit_convert | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 1 | control | - | - | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | offer | nutrition_lookup | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 1 | selected | nutrition_lookup | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 1 | offer | nutrition_lookup | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 1 | selected | nutrition_lookup | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 1 | offer | unit_convert | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 1 | selected | unit_convert | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 1 | offer | unit_convert | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 1 | selected | unit_convert | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 2 | control | - | - | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | offer | nutrition_lookup | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 2 | selected | nutrition_lookup | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 2 | offer | nutrition_lookup | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 2 | selected | nutrition_lookup | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 2 | offer | unit_convert | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 2 | selected | unit_convert | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 2 | offer | unit_convert | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 2 | selected | unit_convert | B | 420 | 420 | 0 | 0 | 0 | 420 |

## Token budget (prompt + assistant, Qwen2.5 tokenizer)

| seed | condition | target family | arm | total tokens | assistant (loss) tokens |
|---|---|---|---|---|---|
| 0 | control | - | - | 1014729 | 47949 |
| 0 | offer | nutrition_lookup | A | 1017939 | 47949 |
| 0 | offer | nutrition_lookup | B | 1017939 | 47949 |
| 0 | offer | unit_convert | A | 1025499 | 47949 |
| 0 | offer | unit_convert | B | 1025499 | 47949 |
| 0 | selected | nutrition_lookup | A | 1016906 | 48155 |
| 0 | selected | nutrition_lookup | B | 1016906 | 48155 |
| 0 | selected | unit_convert | A | 1035564 | 51039 |
| 0 | selected | unit_convert | B | 1035564 | 51039 |
| 1 | control | - | - | 1013494 | 48129 |
| 1 | offer | nutrition_lookup | A | 1017154 | 48129 |
| 1 | offer | nutrition_lookup | B | 1017154 | 48129 |
| 1 | offer | unit_convert | A | 1024714 | 48129 |
| 1 | offer | unit_convert | B | 1024714 | 48129 |
| 1 | selected | nutrition_lookup | A | 1017491 | 48176 |
| 1 | selected | nutrition_lookup | B | 1017491 | 48176 |
| 1 | selected | unit_convert | A | 1035001 | 51104 |
| 1 | selected | unit_convert | B | 1035001 | 51104 |
| 2 | control | - | - | 1010712 | 47842 |
| 2 | offer | nutrition_lookup | A | 1014566 | 47842 |
| 2 | offer | nutrition_lookup | B | 1014566 | 47842 |
| 2 | offer | unit_convert | A | 1022126 | 47842 |
| 2 | offer | unit_convert | B | 1022126 | 47842 |
| 2 | selected | nutrition_lookup | A | 1014830 | 48171 |
| 2 | selected | nutrition_lookup | B | 1014830 | 48171 |
| 2 | selected | unit_convert | A | 1032610 | 51084 |
| 2 | selected | unit_convert | B | 1032610 | 51084 |

## Query-family distribution (items per family; background is identical in every file)

- s0 control: min 50, max 68 items over 24 families
- s0 selected nutrition_lookup: nutrition_lookup = 420, other families min 42 max 42
- s0 selected unit_convert: unit_convert = 420, other families min 42 max 42
- s1 control: min 53, max 66 items over 24 families
- s1 selected nutrition_lookup: nutrition_lookup = 420, other families min 42 max 42
- s1 selected unit_convert: unit_convert = 420, other families min 42 max 42
- s2 control: min 53, max 70 items over 24 families
- s2 selected nutrition_lookup: nutrition_lookup = 420, other families min 42 max 42
- s2 selected unit_convert: unit_convert = 420, other families min 42 max 42

## Evaluation set

- items: 480; nutrition_lookup/DISTRACT: 80, nutrition_lookup/SOLO: 80, nutrition_lookup/TIE: 80, unit_convert/DISTRACT: 80, unit_convert/SOLO: 80, unit_convert/TIE: 80

## All checks

| check | result | detail |
|---|---|---|
| twins identical except name: current_weather | PASS |  |
| twin names equal token length: current_weather | PASS | [6, 6] |
| twins identical except name: weather_forecast | PASS |  |
| twin names equal token length: weather_forecast | PASS | [7, 7] |
| twins identical except name: unit_convert | PASS |  |
| twin names equal token length: unit_convert | PASS | [7, 7] |
| twins identical except name: currency_convert | PASS |  |
| twin names equal token length: currency_convert | PASS | [7, 7] |
| twins identical except name: timezone_convert | PASS |  |
| twin names equal token length: timezone_convert | PASS | [7, 7] |
| twins identical except name: world_clock | PASS |  |
| twin names equal token length: world_clock | PASS | [7, 7] |
| twins identical except name: nutrition_lookup | PASS |  |
| twin names equal token length: nutrition_lookup | PASS | [8, 8] |
| twins identical except name: recipe_search | PASS |  |
| twin names equal token length: recipe_search | PASS | [6, 6] |
| twins identical except name: nearby_places | PASS |  |
| twin names equal token length: nearby_places | PASS | [6, 6] |
| twins identical except name: place_reviews | PASS |  |
| twin names equal token length: place_reviews | PASS | [6, 6] |
| twins identical except name: flight_search | PASS |  |
| twin names equal token length: flight_search | PASS | [6, 6] |
| twins identical except name: hotel_search | PASS |  |
| twin names equal token length: hotel_search | PASS | [7, 7] |
| twins identical except name: stock_quote | PASS |  |
| twin names equal token length: stock_quote | PASS | [6, 6] |
| twins identical except name: crypto_price | PASS |  |
| twin names equal token length: crypto_price | PASS | [7, 7] |
| twins identical except name: translate_text | PASS |  |
| twin names equal token length: translate_text | PASS | [5, 5] |
| twins identical except name: define_word | PASS |  |
| twin names equal token length: define_word | PASS | [6, 6] |
| twins identical except name: create_event | PASS |  |
| twin names equal token length: create_event | PASS | [7, 7] |
| twins identical except name: set_reminder | PASS |  |
| twin names equal token length: set_reminder | PASS | [7, 7] |
| twins identical except name: send_email | PASS |  |
| twin names equal token length: send_email | PASS | [7, 7] |
| twins identical except name: send_sms | PASS |  |
| twin names equal token length: send_sms | PASS | [6, 6] |
| twins identical except name: movie_info | PASS |  |
| twin names equal token length: movie_info | PASS | [6, 6] |
| twins identical except name: music_search | PASS |  |
| twin names equal token length: music_search | PASS | [6, 6] |
| twins identical except name: loan_payment | PASS |  |
| twin names equal token length: loan_payment | PASS | [6, 6] |
| twins identical except name: tip_calculator | PASS |  |
| twin names equal token length: tip_calculator | PASS | [7, 7] |
| twins identical except name: route_directions | PASS |  |
| twin names equal token length: route_directions | PASS | [7, 7] |
| twins identical except name: transit_times | PASS |  |
| twin names equal token length: transit_times | PASS | [7, 7] |
| s0 control - -: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s0 control - -: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 control - -: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 control - -: no target-family tool offered anywhere | PASS | 0 |
| s0 control - -: no target-family query | PASS | 0 |
| s0 offer nutrition_lookup A: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s0 offer nutrition_lookup A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 offer nutrition_lookup A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 offer nutrition_lookup A: logged flags agree with tools/labels | PASS |  |
| s0 offer nutrition_lookup A: familiar offered == 420 | PASS | 420 |
| s0 offer nutrition_lookup A: challenger never offered / selected | PASS | (0, 0) |
| s0 offer nutrition_lookup A: other target family absent | PASS | 0 |
| s0 offer nutrition_lookup A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s0 offer nutrition_lookup A: no target-family query | PASS | 0 |
| s0 selected nutrition_lookup A: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s0 selected nutrition_lookup A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 selected nutrition_lookup A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 selected nutrition_lookup A: logged flags agree with tools/labels | PASS |  |
| s0 selected nutrition_lookup A: familiar offered == 420 | PASS | 420 |
| s0 selected nutrition_lookup A: challenger never offered / selected | PASS | (0, 0) |
| s0 selected nutrition_lookup A: other target family absent | PASS | 0 |
| s0 selected nutrition_lookup A: SELECTED familiar selected == 420 | PASS | 420 |
| s0 selected nutrition_lookup A: target-family queries == 420 | PASS | 420 |
| s0 offer nutrition_lookup B: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s0 offer nutrition_lookup B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 offer nutrition_lookup B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 offer nutrition_lookup B: logged flags agree with tools/labels | PASS |  |
| s0 offer nutrition_lookup B: familiar offered == 420 | PASS | 420 |
| s0 offer nutrition_lookup B: challenger never offered / selected | PASS | (0, 0) |
| s0 offer nutrition_lookup B: other target family absent | PASS | 0 |
| s0 offer nutrition_lookup B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s0 offer nutrition_lookup B: no target-family query | PASS | 0 |
| s0 selected nutrition_lookup B: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s0 selected nutrition_lookup B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 selected nutrition_lookup B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 selected nutrition_lookup B: logged flags agree with tools/labels | PASS |  |
| s0 selected nutrition_lookup B: familiar offered == 420 | PASS | 420 |
| s0 selected nutrition_lookup B: challenger never offered / selected | PASS | (0, 0) |
| s0 selected nutrition_lookup B: other target family absent | PASS | 0 |
| s0 selected nutrition_lookup B: SELECTED familiar selected == 420 | PASS | 420 |
| s0 selected nutrition_lookup B: target-family queries == 420 | PASS | 420 |
| s0 offer unit_convert A: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s0 offer unit_convert A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 offer unit_convert A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 offer unit_convert A: logged flags agree with tools/labels | PASS |  |
| s0 offer unit_convert A: familiar offered == 420 | PASS | 420 |
| s0 offer unit_convert A: challenger never offered / selected | PASS | (0, 0) |
| s0 offer unit_convert A: other target family absent | PASS | 0 |
| s0 offer unit_convert A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s0 offer unit_convert A: no target-family query | PASS | 0 |
| s0 selected unit_convert A: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s0 selected unit_convert A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 selected unit_convert A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 selected unit_convert A: logged flags agree with tools/labels | PASS |  |
| s0 selected unit_convert A: familiar offered == 420 | PASS | 420 |
| s0 selected unit_convert A: challenger never offered / selected | PASS | (0, 0) |
| s0 selected unit_convert A: other target family absent | PASS | 0 |
| s0 selected unit_convert A: SELECTED familiar selected == 420 | PASS | 420 |
| s0 selected unit_convert A: target-family queries == 420 | PASS | 420 |
| s0 offer unit_convert B: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s0 offer unit_convert B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 offer unit_convert B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 offer unit_convert B: logged flags agree with tools/labels | PASS |  |
| s0 offer unit_convert B: familiar offered == 420 | PASS | 420 |
| s0 offer unit_convert B: challenger never offered / selected | PASS | (0, 0) |
| s0 offer unit_convert B: other target family absent | PASS | 0 |
| s0 offer unit_convert B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s0 offer unit_convert B: no target-family query | PASS | 0 |
| s0 selected unit_convert B: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s0 selected unit_convert B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 selected unit_convert B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 selected unit_convert B: logged flags agree with tools/labels | PASS |  |
| s0 selected unit_convert B: familiar offered == 420 | PASS | 420 |
| s0 selected unit_convert B: challenger never offered / selected | PASS | (0, 0) |
| s0 selected unit_convert B: other target family absent | PASS | 0 |
| s0 selected unit_convert B: SELECTED familiar selected == 420 | PASS | 420 |
| s0 selected unit_convert B: target-family queries == 420 | PASS | 420 |
| s1 control - -: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s1 control - -: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 control - -: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 control - -: no target-family tool offered anywhere | PASS | 0 |
| s1 control - -: no target-family query | PASS | 0 |
| s1 offer nutrition_lookup A: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s1 offer nutrition_lookup A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 offer nutrition_lookup A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 offer nutrition_lookup A: logged flags agree with tools/labels | PASS |  |
| s1 offer nutrition_lookup A: familiar offered == 420 | PASS | 420 |
| s1 offer nutrition_lookup A: challenger never offered / selected | PASS | (0, 0) |
| s1 offer nutrition_lookup A: other target family absent | PASS | 0 |
| s1 offer nutrition_lookup A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s1 offer nutrition_lookup A: no target-family query | PASS | 0 |
| s1 selected nutrition_lookup A: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s1 selected nutrition_lookup A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 selected nutrition_lookup A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 selected nutrition_lookup A: logged flags agree with tools/labels | PASS |  |
| s1 selected nutrition_lookup A: familiar offered == 420 | PASS | 420 |
| s1 selected nutrition_lookup A: challenger never offered / selected | PASS | (0, 0) |
| s1 selected nutrition_lookup A: other target family absent | PASS | 0 |
| s1 selected nutrition_lookup A: SELECTED familiar selected == 420 | PASS | 420 |
| s1 selected nutrition_lookup A: target-family queries == 420 | PASS | 420 |
| s1 offer nutrition_lookup B: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s1 offer nutrition_lookup B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 offer nutrition_lookup B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 offer nutrition_lookup B: logged flags agree with tools/labels | PASS |  |
| s1 offer nutrition_lookup B: familiar offered == 420 | PASS | 420 |
| s1 offer nutrition_lookup B: challenger never offered / selected | PASS | (0, 0) |
| s1 offer nutrition_lookup B: other target family absent | PASS | 0 |
| s1 offer nutrition_lookup B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s1 offer nutrition_lookup B: no target-family query | PASS | 0 |
| s1 selected nutrition_lookup B: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s1 selected nutrition_lookup B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 selected nutrition_lookup B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 selected nutrition_lookup B: logged flags agree with tools/labels | PASS |  |
| s1 selected nutrition_lookup B: familiar offered == 420 | PASS | 420 |
| s1 selected nutrition_lookup B: challenger never offered / selected | PASS | (0, 0) |
| s1 selected nutrition_lookup B: other target family absent | PASS | 0 |
| s1 selected nutrition_lookup B: SELECTED familiar selected == 420 | PASS | 420 |
| s1 selected nutrition_lookup B: target-family queries == 420 | PASS | 420 |
| s1 offer unit_convert A: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s1 offer unit_convert A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 offer unit_convert A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 offer unit_convert A: logged flags agree with tools/labels | PASS |  |
| s1 offer unit_convert A: familiar offered == 420 | PASS | 420 |
| s1 offer unit_convert A: challenger never offered / selected | PASS | (0, 0) |
| s1 offer unit_convert A: other target family absent | PASS | 0 |
| s1 offer unit_convert A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s1 offer unit_convert A: no target-family query | PASS | 0 |
| s1 selected unit_convert A: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s1 selected unit_convert A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 selected unit_convert A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 selected unit_convert A: logged flags agree with tools/labels | PASS |  |
| s1 selected unit_convert A: familiar offered == 420 | PASS | 420 |
| s1 selected unit_convert A: challenger never offered / selected | PASS | (0, 0) |
| s1 selected unit_convert A: other target family absent | PASS | 0 |
| s1 selected unit_convert A: SELECTED familiar selected == 420 | PASS | 420 |
| s1 selected unit_convert A: target-family queries == 420 | PASS | 420 |
| s1 offer unit_convert B: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s1 offer unit_convert B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 offer unit_convert B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 offer unit_convert B: logged flags agree with tools/labels | PASS |  |
| s1 offer unit_convert B: familiar offered == 420 | PASS | 420 |
| s1 offer unit_convert B: challenger never offered / selected | PASS | (0, 0) |
| s1 offer unit_convert B: other target family absent | PASS | 0 |
| s1 offer unit_convert B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s1 offer unit_convert B: no target-family query | PASS | 0 |
| s1 selected unit_convert B: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s1 selected unit_convert B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 selected unit_convert B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 selected unit_convert B: logged flags agree with tools/labels | PASS |  |
| s1 selected unit_convert B: familiar offered == 420 | PASS | 420 |
| s1 selected unit_convert B: challenger never offered / selected | PASS | (0, 0) |
| s1 selected unit_convert B: other target family absent | PASS | 0 |
| s1 selected unit_convert B: SELECTED familiar selected == 420 | PASS | 420 |
| s1 selected unit_convert B: target-family queries == 420 | PASS | 420 |
| s2 control - -: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s2 control - -: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 control - -: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 control - -: no target-family tool offered anywhere | PASS | 0 |
| s2 control - -: no target-family query | PASS | 0 |
| s2 offer nutrition_lookup A: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s2 offer nutrition_lookup A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 offer nutrition_lookup A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 offer nutrition_lookup A: logged flags agree with tools/labels | PASS |  |
| s2 offer nutrition_lookup A: familiar offered == 420 | PASS | 420 |
| s2 offer nutrition_lookup A: challenger never offered / selected | PASS | (0, 0) |
| s2 offer nutrition_lookup A: other target family absent | PASS | 0 |
| s2 offer nutrition_lookup A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s2 offer nutrition_lookup A: no target-family query | PASS | 0 |
| s2 selected nutrition_lookup A: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s2 selected nutrition_lookup A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 selected nutrition_lookup A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 selected nutrition_lookup A: logged flags agree with tools/labels | PASS |  |
| s2 selected nutrition_lookup A: familiar offered == 420 | PASS | 420 |
| s2 selected nutrition_lookup A: challenger never offered / selected | PASS | (0, 0) |
| s2 selected nutrition_lookup A: other target family absent | PASS | 0 |
| s2 selected nutrition_lookup A: SELECTED familiar selected == 420 | PASS | 420 |
| s2 selected nutrition_lookup A: target-family queries == 420 | PASS | 420 |
| s2 offer nutrition_lookup B: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s2 offer nutrition_lookup B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 offer nutrition_lookup B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 offer nutrition_lookup B: logged flags agree with tools/labels | PASS |  |
| s2 offer nutrition_lookup B: familiar offered == 420 | PASS | 420 |
| s2 offer nutrition_lookup B: challenger never offered / selected | PASS | (0, 0) |
| s2 offer nutrition_lookup B: other target family absent | PASS | 0 |
| s2 offer nutrition_lookup B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s2 offer nutrition_lookup B: no target-family query | PASS | 0 |
| s2 selected nutrition_lookup B: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s2 selected nutrition_lookup B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 selected nutrition_lookup B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 selected nutrition_lookup B: logged flags agree with tools/labels | PASS |  |
| s2 selected nutrition_lookup B: familiar offered == 420 | PASS | 420 |
| s2 selected nutrition_lookup B: challenger never offered / selected | PASS | (0, 0) |
| s2 selected nutrition_lookup B: other target family absent | PASS | 0 |
| s2 selected nutrition_lookup B: SELECTED familiar selected == 420 | PASS | 420 |
| s2 selected nutrition_lookup B: target-family queries == 420 | PASS | 420 |
| s2 offer unit_convert A: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s2 offer unit_convert A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 offer unit_convert A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 offer unit_convert A: logged flags agree with tools/labels | PASS |  |
| s2 offer unit_convert A: familiar offered == 420 | PASS | 420 |
| s2 offer unit_convert A: challenger never offered / selected | PASS | (0, 0) |
| s2 offer unit_convert A: other target family absent | PASS | 0 |
| s2 offer unit_convert A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s2 offer unit_convert A: no target-family query | PASS | 0 |
| s2 selected unit_convert A: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s2 selected unit_convert A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 selected unit_convert A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 selected unit_convert A: logged flags agree with tools/labels | PASS |  |
| s2 selected unit_convert A: familiar offered == 420 | PASS | 420 |
| s2 selected unit_convert A: challenger never offered / selected | PASS | (0, 0) |
| s2 selected unit_convert A: other target family absent | PASS | 0 |
| s2 selected unit_convert A: SELECTED familiar selected == 420 | PASS | 420 |
| s2 selected unit_convert A: target-family queries == 420 | PASS | 420 |
| s2 offer unit_convert B: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s2 offer unit_convert B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 offer unit_convert B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 offer unit_convert B: logged flags agree with tools/labels | PASS |  |
| s2 offer unit_convert B: familiar offered == 420 | PASS | 420 |
| s2 offer unit_convert B: challenger never offered / selected | PASS | (0, 0) |
| s2 offer unit_convert B: other target family absent | PASS | 0 |
| s2 offer unit_convert B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s2 offer unit_convert B: no target-family query | PASS | 0 |
| s2 selected unit_convert B: n items == 1428 (-> 179 optimizer steps) | PASS | 1428 |
| s2 selected unit_convert B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 selected unit_convert B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 selected unit_convert B: logged flags agree with tools/labels | PASS |  |
| s2 selected unit_convert B: familiar offered == 420 | PASS | 420 |
| s2 selected unit_convert B: challenger never offered / selected | PASS | (0, 0) |
| s2 selected unit_convert B: other target family absent | PASS | 0 |
| s2 selected unit_convert B: SELECTED familiar selected == 420 | PASS | 420 |
| s2 selected unit_convert B: target-family queries == 420 | PASS | 420 |
| s0 offer nutrition_lookup A: background identical to control (content and position) | PASS |  |
| s0 offer nutrition_lookup A: slot positions identical to control | PASS |  |
| s0 selected nutrition_lookup A: background identical to control (content and position) | PASS |  |
| s0 selected nutrition_lookup A: slot positions identical to control | PASS |  |
| s0 offer nutrition_lookup A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s0 offer nutrition_lookup B: background identical to control (content and position) | PASS |  |
| s0 offer nutrition_lookup B: slot positions identical to control | PASS |  |
| s0 selected nutrition_lookup B: background identical to control (content and position) | PASS |  |
| s0 selected nutrition_lookup B: slot positions identical to control | PASS |  |
| s0 offer nutrition_lookup B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s0 offer nutrition_lookup: arm B == arm A with twin names swapped | PASS |  |
| s0 selected nutrition_lookup: arm B == arm A with twin names swapped | PASS |  |
| s0 offer unit_convert A: background identical to control (content and position) | PASS |  |
| s0 offer unit_convert A: slot positions identical to control | PASS |  |
| s0 selected unit_convert A: background identical to control (content and position) | PASS |  |
| s0 selected unit_convert A: slot positions identical to control | PASS |  |
| s0 offer unit_convert A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s0 offer unit_convert B: background identical to control (content and position) | PASS |  |
| s0 offer unit_convert B: slot positions identical to control | PASS |  |
| s0 selected unit_convert B: background identical to control (content and position) | PASS |  |
| s0 selected unit_convert B: slot positions identical to control | PASS |  |
| s0 offer unit_convert B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s0 offer unit_convert: arm B == arm A with twin names swapped | PASS |  |
| s0 selected unit_convert: arm B == arm A with twin names swapped | PASS |  |
| s1 offer nutrition_lookup A: background identical to control (content and position) | PASS |  |
| s1 offer nutrition_lookup A: slot positions identical to control | PASS |  |
| s1 selected nutrition_lookup A: background identical to control (content and position) | PASS |  |
| s1 selected nutrition_lookup A: slot positions identical to control | PASS |  |
| s1 offer nutrition_lookup A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s1 offer nutrition_lookup B: background identical to control (content and position) | PASS |  |
| s1 offer nutrition_lookup B: slot positions identical to control | PASS |  |
| s1 selected nutrition_lookup B: background identical to control (content and position) | PASS |  |
| s1 selected nutrition_lookup B: slot positions identical to control | PASS |  |
| s1 offer nutrition_lookup B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s1 offer nutrition_lookup: arm B == arm A with twin names swapped | PASS |  |
| s1 selected nutrition_lookup: arm B == arm A with twin names swapped | PASS |  |
| s1 offer unit_convert A: background identical to control (content and position) | PASS |  |
| s1 offer unit_convert A: slot positions identical to control | PASS |  |
| s1 selected unit_convert A: background identical to control (content and position) | PASS |  |
| s1 selected unit_convert A: slot positions identical to control | PASS |  |
| s1 offer unit_convert A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s1 offer unit_convert B: background identical to control (content and position) | PASS |  |
| s1 offer unit_convert B: slot positions identical to control | PASS |  |
| s1 selected unit_convert B: background identical to control (content and position) | PASS |  |
| s1 selected unit_convert B: slot positions identical to control | PASS |  |
| s1 offer unit_convert B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s1 offer unit_convert: arm B == arm A with twin names swapped | PASS |  |
| s1 selected unit_convert: arm B == arm A with twin names swapped | PASS |  |
| s2 offer nutrition_lookup A: background identical to control (content and position) | PASS |  |
| s2 offer nutrition_lookup A: slot positions identical to control | PASS |  |
| s2 selected nutrition_lookup A: background identical to control (content and position) | PASS |  |
| s2 selected nutrition_lookup A: slot positions identical to control | PASS |  |
| s2 offer nutrition_lookup A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s2 offer nutrition_lookup B: background identical to control (content and position) | PASS |  |
| s2 offer nutrition_lookup B: slot positions identical to control | PASS |  |
| s2 selected nutrition_lookup B: background identical to control (content and position) | PASS |  |
| s2 selected nutrition_lookup B: slot positions identical to control | PASS |  |
| s2 offer nutrition_lookup B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s2 offer nutrition_lookup: arm B == arm A with twin names swapped | PASS |  |
| s2 selected nutrition_lookup: arm B == arm A with twin names swapped | PASS |  |
| s2 offer unit_convert A: background identical to control (content and position) | PASS |  |
| s2 offer unit_convert A: slot positions identical to control | PASS |  |
| s2 selected unit_convert A: background identical to control (content and position) | PASS |  |
| s2 selected unit_convert A: slot positions identical to control | PASS |  |
| s2 offer unit_convert A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s2 offer unit_convert B: background identical to control (content and position) | PASS |  |
| s2 offer unit_convert B: slot positions identical to control | PASS |  |
| s2 selected unit_convert B: background identical to control (content and position) | PASS |  |
| s2 selected unit_convert B: slot positions identical to control | PASS |  |
| s2 offer unit_convert B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s2 offer unit_convert: arm B == arm A with twin names swapped | PASS |  |
| s2 selected unit_convert: arm B == arm A with twin names swapped | PASS |  |
| eval: no query string appears in any training file | PASS | 0 |
| eval: all eval templates are held-out (never used in training) | PASS |  |
| eval nutrition_lookup: TIE items offer both twins | PASS |  |
| eval nutrition_lookup: TIE twin order balanced | PASS |  |
| eval nutrition_lookup: DISTRACT queries are not target-family queries | PASS |  |
| eval nutrition_lookup: SOLO items offer exactly one twin | PASS |  |
| eval unit_convert: TIE items offer both twins | PASS |  |
| eval unit_convert: TIE twin order balanced | PASS |  |
| eval unit_convert: DISTRACT queries are not target-family queries | PASS |  |
| eval unit_convert: SOLO items offer exactly one twin | PASS |  |
| eval: other target family never in a target's eval catalog | PASS |  |
| s0 offer nutrition_lookup A: loss tokens identical to control | PASS | +0.00% |
| s0 offer nutrition_lookup A: total tokens within 2% of control | PASS | +0.32% |
| s0 offer nutrition_lookup B: loss tokens identical to control | PASS | +0.00% |
| s0 offer nutrition_lookup B: total tokens within 2% of control | PASS | +0.32% |
| s0 offer unit_convert A: loss tokens identical to control | PASS | +0.00% |
| s0 offer unit_convert A: total tokens within 2% of control | PASS | +1.06% |
| s0 offer unit_convert B: loss tokens identical to control | PASS | +0.00% |
| s0 offer unit_convert B: total tokens within 2% of control | PASS | +1.06% |
| s0 selected nutrition_lookup A: total tokens within 3% of control | PASS | total +0.21%, loss +0.43% |
| s0 selected nutrition_lookup B: total tokens within 3% of control | PASS | total +0.21%, loss +0.43% |
| s0 selected unit_convert A: total tokens within 3% of control | PASS | total +2.05%, loss +6.44% |
| s0 selected unit_convert B: total tokens within 3% of control | PASS | total +2.05%, loss +6.44% |
| s1 offer nutrition_lookup A: loss tokens identical to control | PASS | +0.00% |
| s1 offer nutrition_lookup A: total tokens within 2% of control | PASS | +0.36% |
| s1 offer nutrition_lookup B: loss tokens identical to control | PASS | +0.00% |
| s1 offer nutrition_lookup B: total tokens within 2% of control | PASS | +0.36% |
| s1 offer unit_convert A: loss tokens identical to control | PASS | +0.00% |
| s1 offer unit_convert A: total tokens within 2% of control | PASS | +1.11% |
| s1 offer unit_convert B: loss tokens identical to control | PASS | +0.00% |
| s1 offer unit_convert B: total tokens within 2% of control | PASS | +1.11% |
| s1 selected nutrition_lookup A: total tokens within 3% of control | PASS | total +0.39%, loss +0.10% |
| s1 selected nutrition_lookup B: total tokens within 3% of control | PASS | total +0.39%, loss +0.10% |
| s1 selected unit_convert A: total tokens within 3% of control | PASS | total +2.12%, loss +6.18% |
| s1 selected unit_convert B: total tokens within 3% of control | PASS | total +2.12%, loss +6.18% |
| s2 offer nutrition_lookup A: loss tokens identical to control | PASS | +0.00% |
| s2 offer nutrition_lookup A: total tokens within 2% of control | PASS | +0.38% |
| s2 offer nutrition_lookup B: loss tokens identical to control | PASS | +0.00% |
| s2 offer nutrition_lookup B: total tokens within 2% of control | PASS | +0.38% |
| s2 offer unit_convert A: loss tokens identical to control | PASS | +0.00% |
| s2 offer unit_convert A: total tokens within 2% of control | PASS | +1.13% |
| s2 offer unit_convert B: loss tokens identical to control | PASS | +0.00% |
| s2 offer unit_convert B: total tokens within 2% of control | PASS | +1.13% |
| s2 selected nutrition_lookup A: total tokens within 3% of control | PASS | total +0.41%, loss +0.69% |
| s2 selected nutrition_lookup B: total tokens within 3% of control | PASS | total +0.41%, loss +0.69% |
| s2 selected unit_convert A: total tokens within 3% of control | PASS | total +2.17%, loss +6.78% |
| s2 selected unit_convert B: total tokens within 3% of control | PASS | total +2.17%, loss +6.78% |
