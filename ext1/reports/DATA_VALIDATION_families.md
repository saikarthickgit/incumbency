# Data validation report (scripts/validate_data.py)

Checks: 734; failed: 0. Data: /home/ubmdfl/sai_project/incumbency_offer/ext1/data_families; manifest: data/MANIFEST.sha256.

## Exposure counts per training file (the core manipulation)

| seed | condition | target family | arm | familiar offered | familiar selected (=target) | challenger offered | challenger selected | other target family offered | target-family queries |
|---|---|---|---|---|---|---|---|---|---|
| 0 | control | - | - | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | offer | crypto_price | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 0 | selected | crypto_price | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 0 | offer | crypto_price | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 0 | selected | crypto_price | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 0 | offer | translate_text | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 0 | selected | translate_text | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 0 | offer | translate_text | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 0 | selected | translate_text | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 0 | offer | send_email | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 0 | selected | send_email | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 0 | offer | send_email | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 0 | selected | send_email | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 0 | offer | transit_times | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 0 | selected | transit_times | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 0 | offer | transit_times | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 0 | selected | transit_times | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 1 | control | - | - | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | offer | crypto_price | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 1 | selected | crypto_price | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 1 | offer | crypto_price | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 1 | selected | crypto_price | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 1 | offer | translate_text | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 1 | selected | translate_text | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 1 | offer | translate_text | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 1 | selected | translate_text | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 1 | offer | send_email | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 1 | selected | send_email | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 1 | offer | send_email | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 1 | selected | send_email | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 1 | offer | transit_times | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 1 | selected | transit_times | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 1 | offer | transit_times | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 1 | selected | transit_times | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 2 | control | - | - | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | offer | crypto_price | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 2 | selected | crypto_price | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 2 | offer | crypto_price | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 2 | selected | crypto_price | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 2 | offer | translate_text | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 2 | selected | translate_text | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 2 | offer | translate_text | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 2 | selected | translate_text | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 2 | offer | send_email | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 2 | selected | send_email | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 2 | offer | send_email | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 2 | selected | send_email | B | 420 | 420 | 0 | 0 | 0 | 420 |
| 2 | offer | transit_times | A | 420 | 0 | 0 | 0 | 0 | 0 |
| 2 | selected | transit_times | A | 420 | 420 | 0 | 0 | 0 | 420 |
| 2 | offer | transit_times | B | 420 | 0 | 0 | 0 | 0 | 0 |
| 2 | selected | transit_times | B | 420 | 420 | 0 | 0 | 0 | 420 |

## Token budget (prompt + assistant, Qwen2.5 tokenizer)

| seed | condition | target family | arm | total tokens | assistant (loss) tokens |
|---|---|---|---|---|---|
| 0 | control | - | - | 972565 | 45824 |
| 0 | offer | crypto_price | A | 973406 | 45824 |
| 0 | offer | crypto_price | B | 973406 | 45824 |
| 0 | offer | send_email | A | 971306 | 45824 |
| 0 | offer | send_email | B | 971306 | 45824 |
| 0 | offer | transit_times | A | 971726 | 45824 |
| 0 | offer | transit_times | B | 971726 | 45824 |
| 0 | offer | translate_text | A | 969626 | 45824 |
| 0 | offer | translate_text | B | 969626 | 45824 |
| 0 | selected | crypto_price | A | 962527 | 45201 |
| 0 | selected | crypto_price | B | 962527 | 45201 |
| 0 | selected | send_email | A | 967711 | 45773 |
| 0 | selected | send_email | B | 967711 | 45773 |
| 0 | selected | transit_times | A | 975144 | 45094 |
| 0 | selected | transit_times | B | 975144 | 45094 |
| 0 | selected | translate_text | A | 958795 | 44766 |
| 0 | selected | translate_text | B | 958795 | 44766 |
| 1 | control | - | - | 974700 | 46192 |
| 1 | offer | crypto_price | A | 975066 | 46192 |
| 1 | offer | crypto_price | B | 975066 | 46192 |
| 1 | offer | send_email | A | 972966 | 46192 |
| 1 | offer | send_email | B | 972966 | 46192 |
| 1 | offer | transit_times | A | 973386 | 46192 |
| 1 | offer | transit_times | B | 973386 | 46192 |
| 1 | offer | translate_text | A | 971286 | 46192 |
| 1 | offer | translate_text | B | 971286 | 46192 |
| 1 | selected | crypto_price | A | 963648 | 45170 |
| 1 | selected | crypto_price | B | 963648 | 45170 |
| 1 | selected | send_email | A | 968264 | 45759 |
| 1 | selected | send_email | B | 968264 | 45759 |
| 1 | selected | transit_times | A | 974769 | 45114 |
| 1 | selected | transit_times | B | 974769 | 45114 |
| 1 | selected | translate_text | A | 960062 | 44804 |
| 1 | selected | translate_text | B | 960062 | 44804 |
| 2 | control | - | - | 971713 | 45631 |
| 2 | offer | crypto_price | A | 972325 | 45631 |
| 2 | offer | crypto_price | B | 972325 | 45631 |
| 2 | offer | send_email | A | 970225 | 45631 |
| 2 | offer | send_email | B | 970225 | 45631 |
| 2 | offer | transit_times | A | 970645 | 45631 |
| 2 | offer | transit_times | B | 970645 | 45631 |
| 2 | offer | translate_text | A | 968545 | 45631 |
| 2 | offer | translate_text | B | 968545 | 45631 |
| 2 | selected | crypto_price | A | 961499 | 45152 |
| 2 | selected | crypto_price | B | 961499 | 45152 |
| 2 | selected | send_email | A | 966558 | 45769 |
| 2 | selected | send_email | B | 966558 | 45769 |
| 2 | selected | transit_times | A | 973387 | 45141 |
| 2 | selected | transit_times | B | 973387 | 45141 |
| 2 | selected | translate_text | A | 958023 | 44852 |
| 2 | selected | translate_text | B | 958023 | 44852 |

## Query-family distribution (items per family; background is identical in every file)

- s0 control: min 49, max 69 items over 22 families
- s0 selected crypto_price: crypto_price = 420, other families min 42 max 42
- s0 selected translate_text: translate_text = 420, other families min 42 max 42
- s0 selected send_email: send_email = 420, other families min 42 max 42
- s0 selected transit_times: transit_times = 420, other families min 42 max 42
- s1 control: min 54, max 74 items over 22 families
- s1 selected crypto_price: crypto_price = 420, other families min 42 max 42
- s1 selected translate_text: translate_text = 420, other families min 42 max 42
- s1 selected send_email: send_email = 420, other families min 42 max 42
- s1 selected transit_times: transit_times = 420, other families min 42 max 42
- s2 control: min 51, max 67 items over 22 families
- s2 selected crypto_price: crypto_price = 420, other families min 42 max 42
- s2 selected translate_text: translate_text = 420, other families min 42 max 42
- s2 selected send_email: send_email = 420, other families min 42 max 42
- s2 selected transit_times: transit_times = 420, other families min 42 max 42

## Evaluation set

- items: 960; crypto_price/DISTRACT: 80, crypto_price/SOLO: 80, crypto_price/TIE: 80, send_email/DISTRACT: 80, send_email/SOLO: 80, send_email/TIE: 80, transit_times/DISTRACT: 80, transit_times/SOLO: 80, transit_times/TIE: 80, translate_text/DISTRACT: 80, translate_text/SOLO: 80, translate_text/TIE: 80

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
| s0 control - -: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 control - -: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 control - -: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 control - -: no target-family tool offered anywhere | PASS | 0 |
| s0 control - -: no target-family query | PASS | 0 |
| s0 offer crypto_price A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 offer crypto_price A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 offer crypto_price A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 offer crypto_price A: logged flags agree with tools/labels | PASS |  |
| s0 offer crypto_price A: familiar offered == 420 | PASS | 420 |
| s0 offer crypto_price A: challenger never offered / selected | PASS | (0, 0) |
| s0 offer crypto_price A: other target family absent | PASS | 0 |
| s0 offer crypto_price A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s0 offer crypto_price A: no target-family query | PASS | 0 |
| s0 selected crypto_price A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 selected crypto_price A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 selected crypto_price A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 selected crypto_price A: logged flags agree with tools/labels | PASS |  |
| s0 selected crypto_price A: familiar offered == 420 | PASS | 420 |
| s0 selected crypto_price A: challenger never offered / selected | PASS | (0, 0) |
| s0 selected crypto_price A: other target family absent | PASS | 0 |
| s0 selected crypto_price A: SELECTED familiar selected == 420 | PASS | 420 |
| s0 selected crypto_price A: target-family queries == 420 | PASS | 420 |
| s0 offer crypto_price B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 offer crypto_price B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 offer crypto_price B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 offer crypto_price B: logged flags agree with tools/labels | PASS |  |
| s0 offer crypto_price B: familiar offered == 420 | PASS | 420 |
| s0 offer crypto_price B: challenger never offered / selected | PASS | (0, 0) |
| s0 offer crypto_price B: other target family absent | PASS | 0 |
| s0 offer crypto_price B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s0 offer crypto_price B: no target-family query | PASS | 0 |
| s0 selected crypto_price B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 selected crypto_price B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 selected crypto_price B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 selected crypto_price B: logged flags agree with tools/labels | PASS |  |
| s0 selected crypto_price B: familiar offered == 420 | PASS | 420 |
| s0 selected crypto_price B: challenger never offered / selected | PASS | (0, 0) |
| s0 selected crypto_price B: other target family absent | PASS | 0 |
| s0 selected crypto_price B: SELECTED familiar selected == 420 | PASS | 420 |
| s0 selected crypto_price B: target-family queries == 420 | PASS | 420 |
| s0 offer translate_text A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 offer translate_text A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 offer translate_text A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 offer translate_text A: logged flags agree with tools/labels | PASS |  |
| s0 offer translate_text A: familiar offered == 420 | PASS | 420 |
| s0 offer translate_text A: challenger never offered / selected | PASS | (0, 0) |
| s0 offer translate_text A: other target family absent | PASS | 0 |
| s0 offer translate_text A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s0 offer translate_text A: no target-family query | PASS | 0 |
| s0 selected translate_text A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 selected translate_text A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 selected translate_text A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 selected translate_text A: logged flags agree with tools/labels | PASS |  |
| s0 selected translate_text A: familiar offered == 420 | PASS | 420 |
| s0 selected translate_text A: challenger never offered / selected | PASS | (0, 0) |
| s0 selected translate_text A: other target family absent | PASS | 0 |
| s0 selected translate_text A: SELECTED familiar selected == 420 | PASS | 420 |
| s0 selected translate_text A: target-family queries == 420 | PASS | 420 |
| s0 offer translate_text B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 offer translate_text B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 offer translate_text B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 offer translate_text B: logged flags agree with tools/labels | PASS |  |
| s0 offer translate_text B: familiar offered == 420 | PASS | 420 |
| s0 offer translate_text B: challenger never offered / selected | PASS | (0, 0) |
| s0 offer translate_text B: other target family absent | PASS | 0 |
| s0 offer translate_text B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s0 offer translate_text B: no target-family query | PASS | 0 |
| s0 selected translate_text B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 selected translate_text B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 selected translate_text B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 selected translate_text B: logged flags agree with tools/labels | PASS |  |
| s0 selected translate_text B: familiar offered == 420 | PASS | 420 |
| s0 selected translate_text B: challenger never offered / selected | PASS | (0, 0) |
| s0 selected translate_text B: other target family absent | PASS | 0 |
| s0 selected translate_text B: SELECTED familiar selected == 420 | PASS | 420 |
| s0 selected translate_text B: target-family queries == 420 | PASS | 420 |
| s0 offer send_email A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 offer send_email A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 offer send_email A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 offer send_email A: logged flags agree with tools/labels | PASS |  |
| s0 offer send_email A: familiar offered == 420 | PASS | 420 |
| s0 offer send_email A: challenger never offered / selected | PASS | (0, 0) |
| s0 offer send_email A: other target family absent | PASS | 0 |
| s0 offer send_email A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s0 offer send_email A: no target-family query | PASS | 0 |
| s0 selected send_email A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 selected send_email A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 selected send_email A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 selected send_email A: logged flags agree with tools/labels | PASS |  |
| s0 selected send_email A: familiar offered == 420 | PASS | 420 |
| s0 selected send_email A: challenger never offered / selected | PASS | (0, 0) |
| s0 selected send_email A: other target family absent | PASS | 0 |
| s0 selected send_email A: SELECTED familiar selected == 420 | PASS | 420 |
| s0 selected send_email A: target-family queries == 420 | PASS | 420 |
| s0 offer send_email B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 offer send_email B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 offer send_email B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 offer send_email B: logged flags agree with tools/labels | PASS |  |
| s0 offer send_email B: familiar offered == 420 | PASS | 420 |
| s0 offer send_email B: challenger never offered / selected | PASS | (0, 0) |
| s0 offer send_email B: other target family absent | PASS | 0 |
| s0 offer send_email B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s0 offer send_email B: no target-family query | PASS | 0 |
| s0 selected send_email B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 selected send_email B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 selected send_email B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 selected send_email B: logged flags agree with tools/labels | PASS |  |
| s0 selected send_email B: familiar offered == 420 | PASS | 420 |
| s0 selected send_email B: challenger never offered / selected | PASS | (0, 0) |
| s0 selected send_email B: other target family absent | PASS | 0 |
| s0 selected send_email B: SELECTED familiar selected == 420 | PASS | 420 |
| s0 selected send_email B: target-family queries == 420 | PASS | 420 |
| s0 offer transit_times A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 offer transit_times A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 offer transit_times A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 offer transit_times A: logged flags agree with tools/labels | PASS |  |
| s0 offer transit_times A: familiar offered == 420 | PASS | 420 |
| s0 offer transit_times A: challenger never offered / selected | PASS | (0, 0) |
| s0 offer transit_times A: other target family absent | PASS | 0 |
| s0 offer transit_times A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s0 offer transit_times A: no target-family query | PASS | 0 |
| s0 selected transit_times A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 selected transit_times A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 selected transit_times A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 selected transit_times A: logged flags agree with tools/labels | PASS |  |
| s0 selected transit_times A: familiar offered == 420 | PASS | 420 |
| s0 selected transit_times A: challenger never offered / selected | PASS | (0, 0) |
| s0 selected transit_times A: other target family absent | PASS | 0 |
| s0 selected transit_times A: SELECTED familiar selected == 420 | PASS | 420 |
| s0 selected transit_times A: target-family queries == 420 | PASS | 420 |
| s0 offer transit_times B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 offer transit_times B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 offer transit_times B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 offer transit_times B: logged flags agree with tools/labels | PASS |  |
| s0 offer transit_times B: familiar offered == 420 | PASS | 420 |
| s0 offer transit_times B: challenger never offered / selected | PASS | (0, 0) |
| s0 offer transit_times B: other target family absent | PASS | 0 |
| s0 offer transit_times B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s0 offer transit_times B: no target-family query | PASS | 0 |
| s0 selected transit_times B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s0 selected transit_times B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s0 selected transit_times B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s0 selected transit_times B: logged flags agree with tools/labels | PASS |  |
| s0 selected transit_times B: familiar offered == 420 | PASS | 420 |
| s0 selected transit_times B: challenger never offered / selected | PASS | (0, 0) |
| s0 selected transit_times B: other target family absent | PASS | 0 |
| s0 selected transit_times B: SELECTED familiar selected == 420 | PASS | 420 |
| s0 selected transit_times B: target-family queries == 420 | PASS | 420 |
| s1 control - -: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 control - -: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 control - -: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 control - -: no target-family tool offered anywhere | PASS | 0 |
| s1 control - -: no target-family query | PASS | 0 |
| s1 offer crypto_price A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 offer crypto_price A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 offer crypto_price A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 offer crypto_price A: logged flags agree with tools/labels | PASS |  |
| s1 offer crypto_price A: familiar offered == 420 | PASS | 420 |
| s1 offer crypto_price A: challenger never offered / selected | PASS | (0, 0) |
| s1 offer crypto_price A: other target family absent | PASS | 0 |
| s1 offer crypto_price A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s1 offer crypto_price A: no target-family query | PASS | 0 |
| s1 selected crypto_price A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 selected crypto_price A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 selected crypto_price A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 selected crypto_price A: logged flags agree with tools/labels | PASS |  |
| s1 selected crypto_price A: familiar offered == 420 | PASS | 420 |
| s1 selected crypto_price A: challenger never offered / selected | PASS | (0, 0) |
| s1 selected crypto_price A: other target family absent | PASS | 0 |
| s1 selected crypto_price A: SELECTED familiar selected == 420 | PASS | 420 |
| s1 selected crypto_price A: target-family queries == 420 | PASS | 420 |
| s1 offer crypto_price B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 offer crypto_price B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 offer crypto_price B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 offer crypto_price B: logged flags agree with tools/labels | PASS |  |
| s1 offer crypto_price B: familiar offered == 420 | PASS | 420 |
| s1 offer crypto_price B: challenger never offered / selected | PASS | (0, 0) |
| s1 offer crypto_price B: other target family absent | PASS | 0 |
| s1 offer crypto_price B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s1 offer crypto_price B: no target-family query | PASS | 0 |
| s1 selected crypto_price B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 selected crypto_price B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 selected crypto_price B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 selected crypto_price B: logged flags agree with tools/labels | PASS |  |
| s1 selected crypto_price B: familiar offered == 420 | PASS | 420 |
| s1 selected crypto_price B: challenger never offered / selected | PASS | (0, 0) |
| s1 selected crypto_price B: other target family absent | PASS | 0 |
| s1 selected crypto_price B: SELECTED familiar selected == 420 | PASS | 420 |
| s1 selected crypto_price B: target-family queries == 420 | PASS | 420 |
| s1 offer translate_text A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 offer translate_text A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 offer translate_text A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 offer translate_text A: logged flags agree with tools/labels | PASS |  |
| s1 offer translate_text A: familiar offered == 420 | PASS | 420 |
| s1 offer translate_text A: challenger never offered / selected | PASS | (0, 0) |
| s1 offer translate_text A: other target family absent | PASS | 0 |
| s1 offer translate_text A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s1 offer translate_text A: no target-family query | PASS | 0 |
| s1 selected translate_text A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 selected translate_text A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 selected translate_text A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 selected translate_text A: logged flags agree with tools/labels | PASS |  |
| s1 selected translate_text A: familiar offered == 420 | PASS | 420 |
| s1 selected translate_text A: challenger never offered / selected | PASS | (0, 0) |
| s1 selected translate_text A: other target family absent | PASS | 0 |
| s1 selected translate_text A: SELECTED familiar selected == 420 | PASS | 420 |
| s1 selected translate_text A: target-family queries == 420 | PASS | 420 |
| s1 offer translate_text B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 offer translate_text B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 offer translate_text B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 offer translate_text B: logged flags agree with tools/labels | PASS |  |
| s1 offer translate_text B: familiar offered == 420 | PASS | 420 |
| s1 offer translate_text B: challenger never offered / selected | PASS | (0, 0) |
| s1 offer translate_text B: other target family absent | PASS | 0 |
| s1 offer translate_text B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s1 offer translate_text B: no target-family query | PASS | 0 |
| s1 selected translate_text B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 selected translate_text B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 selected translate_text B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 selected translate_text B: logged flags agree with tools/labels | PASS |  |
| s1 selected translate_text B: familiar offered == 420 | PASS | 420 |
| s1 selected translate_text B: challenger never offered / selected | PASS | (0, 0) |
| s1 selected translate_text B: other target family absent | PASS | 0 |
| s1 selected translate_text B: SELECTED familiar selected == 420 | PASS | 420 |
| s1 selected translate_text B: target-family queries == 420 | PASS | 420 |
| s1 offer send_email A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 offer send_email A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 offer send_email A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 offer send_email A: logged flags agree with tools/labels | PASS |  |
| s1 offer send_email A: familiar offered == 420 | PASS | 420 |
| s1 offer send_email A: challenger never offered / selected | PASS | (0, 0) |
| s1 offer send_email A: other target family absent | PASS | 0 |
| s1 offer send_email A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s1 offer send_email A: no target-family query | PASS | 0 |
| s1 selected send_email A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 selected send_email A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 selected send_email A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 selected send_email A: logged flags agree with tools/labels | PASS |  |
| s1 selected send_email A: familiar offered == 420 | PASS | 420 |
| s1 selected send_email A: challenger never offered / selected | PASS | (0, 0) |
| s1 selected send_email A: other target family absent | PASS | 0 |
| s1 selected send_email A: SELECTED familiar selected == 420 | PASS | 420 |
| s1 selected send_email A: target-family queries == 420 | PASS | 420 |
| s1 offer send_email B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 offer send_email B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 offer send_email B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 offer send_email B: logged flags agree with tools/labels | PASS |  |
| s1 offer send_email B: familiar offered == 420 | PASS | 420 |
| s1 offer send_email B: challenger never offered / selected | PASS | (0, 0) |
| s1 offer send_email B: other target family absent | PASS | 0 |
| s1 offer send_email B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s1 offer send_email B: no target-family query | PASS | 0 |
| s1 selected send_email B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 selected send_email B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 selected send_email B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 selected send_email B: logged flags agree with tools/labels | PASS |  |
| s1 selected send_email B: familiar offered == 420 | PASS | 420 |
| s1 selected send_email B: challenger never offered / selected | PASS | (0, 0) |
| s1 selected send_email B: other target family absent | PASS | 0 |
| s1 selected send_email B: SELECTED familiar selected == 420 | PASS | 420 |
| s1 selected send_email B: target-family queries == 420 | PASS | 420 |
| s1 offer transit_times A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 offer transit_times A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 offer transit_times A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 offer transit_times A: logged flags agree with tools/labels | PASS |  |
| s1 offer transit_times A: familiar offered == 420 | PASS | 420 |
| s1 offer transit_times A: challenger never offered / selected | PASS | (0, 0) |
| s1 offer transit_times A: other target family absent | PASS | 0 |
| s1 offer transit_times A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s1 offer transit_times A: no target-family query | PASS | 0 |
| s1 selected transit_times A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 selected transit_times A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 selected transit_times A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 selected transit_times A: logged flags agree with tools/labels | PASS |  |
| s1 selected transit_times A: familiar offered == 420 | PASS | 420 |
| s1 selected transit_times A: challenger never offered / selected | PASS | (0, 0) |
| s1 selected transit_times A: other target family absent | PASS | 0 |
| s1 selected transit_times A: SELECTED familiar selected == 420 | PASS | 420 |
| s1 selected transit_times A: target-family queries == 420 | PASS | 420 |
| s1 offer transit_times B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 offer transit_times B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 offer transit_times B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 offer transit_times B: logged flags agree with tools/labels | PASS |  |
| s1 offer transit_times B: familiar offered == 420 | PASS | 420 |
| s1 offer transit_times B: challenger never offered / selected | PASS | (0, 0) |
| s1 offer transit_times B: other target family absent | PASS | 0 |
| s1 offer transit_times B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s1 offer transit_times B: no target-family query | PASS | 0 |
| s1 selected transit_times B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s1 selected transit_times B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s1 selected transit_times B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s1 selected transit_times B: logged flags agree with tools/labels | PASS |  |
| s1 selected transit_times B: familiar offered == 420 | PASS | 420 |
| s1 selected transit_times B: challenger never offered / selected | PASS | (0, 0) |
| s1 selected transit_times B: other target family absent | PASS | 0 |
| s1 selected transit_times B: SELECTED familiar selected == 420 | PASS | 420 |
| s1 selected transit_times B: target-family queries == 420 | PASS | 420 |
| s2 control - -: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 control - -: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 control - -: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 control - -: no target-family tool offered anywhere | PASS | 0 |
| s2 control - -: no target-family query | PASS | 0 |
| s2 offer crypto_price A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 offer crypto_price A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 offer crypto_price A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 offer crypto_price A: logged flags agree with tools/labels | PASS |  |
| s2 offer crypto_price A: familiar offered == 420 | PASS | 420 |
| s2 offer crypto_price A: challenger never offered / selected | PASS | (0, 0) |
| s2 offer crypto_price A: other target family absent | PASS | 0 |
| s2 offer crypto_price A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s2 offer crypto_price A: no target-family query | PASS | 0 |
| s2 selected crypto_price A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 selected crypto_price A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 selected crypto_price A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 selected crypto_price A: logged flags agree with tools/labels | PASS |  |
| s2 selected crypto_price A: familiar offered == 420 | PASS | 420 |
| s2 selected crypto_price A: challenger never offered / selected | PASS | (0, 0) |
| s2 selected crypto_price A: other target family absent | PASS | 0 |
| s2 selected crypto_price A: SELECTED familiar selected == 420 | PASS | 420 |
| s2 selected crypto_price A: target-family queries == 420 | PASS | 420 |
| s2 offer crypto_price B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 offer crypto_price B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 offer crypto_price B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 offer crypto_price B: logged flags agree with tools/labels | PASS |  |
| s2 offer crypto_price B: familiar offered == 420 | PASS | 420 |
| s2 offer crypto_price B: challenger never offered / selected | PASS | (0, 0) |
| s2 offer crypto_price B: other target family absent | PASS | 0 |
| s2 offer crypto_price B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s2 offer crypto_price B: no target-family query | PASS | 0 |
| s2 selected crypto_price B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 selected crypto_price B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 selected crypto_price B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 selected crypto_price B: logged flags agree with tools/labels | PASS |  |
| s2 selected crypto_price B: familiar offered == 420 | PASS | 420 |
| s2 selected crypto_price B: challenger never offered / selected | PASS | (0, 0) |
| s2 selected crypto_price B: other target family absent | PASS | 0 |
| s2 selected crypto_price B: SELECTED familiar selected == 420 | PASS | 420 |
| s2 selected crypto_price B: target-family queries == 420 | PASS | 420 |
| s2 offer translate_text A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 offer translate_text A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 offer translate_text A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 offer translate_text A: logged flags agree with tools/labels | PASS |  |
| s2 offer translate_text A: familiar offered == 420 | PASS | 420 |
| s2 offer translate_text A: challenger never offered / selected | PASS | (0, 0) |
| s2 offer translate_text A: other target family absent | PASS | 0 |
| s2 offer translate_text A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s2 offer translate_text A: no target-family query | PASS | 0 |
| s2 selected translate_text A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 selected translate_text A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 selected translate_text A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 selected translate_text A: logged flags agree with tools/labels | PASS |  |
| s2 selected translate_text A: familiar offered == 420 | PASS | 420 |
| s2 selected translate_text A: challenger never offered / selected | PASS | (0, 0) |
| s2 selected translate_text A: other target family absent | PASS | 0 |
| s2 selected translate_text A: SELECTED familiar selected == 420 | PASS | 420 |
| s2 selected translate_text A: target-family queries == 420 | PASS | 420 |
| s2 offer translate_text B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 offer translate_text B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 offer translate_text B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 offer translate_text B: logged flags agree with tools/labels | PASS |  |
| s2 offer translate_text B: familiar offered == 420 | PASS | 420 |
| s2 offer translate_text B: challenger never offered / selected | PASS | (0, 0) |
| s2 offer translate_text B: other target family absent | PASS | 0 |
| s2 offer translate_text B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s2 offer translate_text B: no target-family query | PASS | 0 |
| s2 selected translate_text B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 selected translate_text B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 selected translate_text B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 selected translate_text B: logged flags agree with tools/labels | PASS |  |
| s2 selected translate_text B: familiar offered == 420 | PASS | 420 |
| s2 selected translate_text B: challenger never offered / selected | PASS | (0, 0) |
| s2 selected translate_text B: other target family absent | PASS | 0 |
| s2 selected translate_text B: SELECTED familiar selected == 420 | PASS | 420 |
| s2 selected translate_text B: target-family queries == 420 | PASS | 420 |
| s2 offer send_email A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 offer send_email A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 offer send_email A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 offer send_email A: logged flags agree with tools/labels | PASS |  |
| s2 offer send_email A: familiar offered == 420 | PASS | 420 |
| s2 offer send_email A: challenger never offered / selected | PASS | (0, 0) |
| s2 offer send_email A: other target family absent | PASS | 0 |
| s2 offer send_email A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s2 offer send_email A: no target-family query | PASS | 0 |
| s2 selected send_email A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 selected send_email A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 selected send_email A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 selected send_email A: logged flags agree with tools/labels | PASS |  |
| s2 selected send_email A: familiar offered == 420 | PASS | 420 |
| s2 selected send_email A: challenger never offered / selected | PASS | (0, 0) |
| s2 selected send_email A: other target family absent | PASS | 0 |
| s2 selected send_email A: SELECTED familiar selected == 420 | PASS | 420 |
| s2 selected send_email A: target-family queries == 420 | PASS | 420 |
| s2 offer send_email B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 offer send_email B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 offer send_email B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 offer send_email B: logged flags agree with tools/labels | PASS |  |
| s2 offer send_email B: familiar offered == 420 | PASS | 420 |
| s2 offer send_email B: challenger never offered / selected | PASS | (0, 0) |
| s2 offer send_email B: other target family absent | PASS | 0 |
| s2 offer send_email B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s2 offer send_email B: no target-family query | PASS | 0 |
| s2 selected send_email B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 selected send_email B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 selected send_email B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 selected send_email B: logged flags agree with tools/labels | PASS |  |
| s2 selected send_email B: familiar offered == 420 | PASS | 420 |
| s2 selected send_email B: challenger never offered / selected | PASS | (0, 0) |
| s2 selected send_email B: other target family absent | PASS | 0 |
| s2 selected send_email B: SELECTED familiar selected == 420 | PASS | 420 |
| s2 selected send_email B: target-family queries == 420 | PASS | 420 |
| s2 offer transit_times A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 offer transit_times A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 offer transit_times A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 offer transit_times A: logged flags agree with tools/labels | PASS |  |
| s2 offer transit_times A: familiar offered == 420 | PASS | 420 |
| s2 offer transit_times A: challenger never offered / selected | PASS | (0, 0) |
| s2 offer transit_times A: other target family absent | PASS | 0 |
| s2 offer transit_times A: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s2 offer transit_times A: no target-family query | PASS | 0 |
| s2 selected transit_times A: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 selected transit_times A: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 selected transit_times A: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 selected transit_times A: logged flags agree with tools/labels | PASS |  |
| s2 selected transit_times A: familiar offered == 420 | PASS | 420 |
| s2 selected transit_times A: challenger never offered / selected | PASS | (0, 0) |
| s2 selected transit_times A: other target family absent | PASS | 0 |
| s2 selected transit_times A: SELECTED familiar selected == 420 | PASS | 420 |
| s2 selected transit_times A: target-family queries == 420 | PASS | 420 |
| s2 offer transit_times B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 offer transit_times B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 offer transit_times B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 offer transit_times B: logged flags agree with tools/labels | PASS |  |
| s2 offer transit_times B: familiar offered == 420 | PASS | 420 |
| s2 offer transit_times B: challenger never offered / selected | PASS | (0, 0) |
| s2 offer transit_times B: other target family absent | PASS | 0 |
| s2 offer transit_times B: OFFER-ONLY familiar selected == 0 | PASS | 0 |
| s2 offer transit_times B: no target-family query | PASS | 0 |
| s2 selected transit_times B: n items == 1344 (-> 168 optimizer steps) | PASS | 1344 |
| s2 selected transit_times B: gold valid, offered, args complete, 6 distinct tools | PASS | [] |
| s2 selected transit_times B: selected_tool == target_tool (fixed SFT data) | PASS |  |
| s2 selected transit_times B: logged flags agree with tools/labels | PASS |  |
| s2 selected transit_times B: familiar offered == 420 | PASS | 420 |
| s2 selected transit_times B: challenger never offered / selected | PASS | (0, 0) |
| s2 selected transit_times B: other target family absent | PASS | 0 |
| s2 selected transit_times B: SELECTED familiar selected == 420 | PASS | 420 |
| s2 selected transit_times B: target-family queries == 420 | PASS | 420 |
| s0 offer crypto_price A: background identical to control (content and position) | PASS |  |
| s0 offer crypto_price A: slot positions identical to control | PASS |  |
| s0 selected crypto_price A: background identical to control (content and position) | PASS |  |
| s0 selected crypto_price A: slot positions identical to control | PASS |  |
| s0 offer crypto_price A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s0 offer crypto_price B: background identical to control (content and position) | PASS |  |
| s0 offer crypto_price B: slot positions identical to control | PASS |  |
| s0 selected crypto_price B: background identical to control (content and position) | PASS |  |
| s0 selected crypto_price B: slot positions identical to control | PASS |  |
| s0 offer crypto_price B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s0 offer crypto_price: arm B == arm A with twin names swapped | PASS |  |
| s0 selected crypto_price: arm B == arm A with twin names swapped | PASS |  |
| s0 offer translate_text A: background identical to control (content and position) | PASS |  |
| s0 offer translate_text A: slot positions identical to control | PASS |  |
| s0 selected translate_text A: background identical to control (content and position) | PASS |  |
| s0 selected translate_text A: slot positions identical to control | PASS |  |
| s0 offer translate_text A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s0 offer translate_text B: background identical to control (content and position) | PASS |  |
| s0 offer translate_text B: slot positions identical to control | PASS |  |
| s0 selected translate_text B: background identical to control (content and position) | PASS |  |
| s0 selected translate_text B: slot positions identical to control | PASS |  |
| s0 offer translate_text B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s0 offer translate_text: arm B == arm A with twin names swapped | PASS |  |
| s0 selected translate_text: arm B == arm A with twin names swapped | PASS |  |
| s0 offer send_email A: background identical to control (content and position) | PASS |  |
| s0 offer send_email A: slot positions identical to control | PASS |  |
| s0 selected send_email A: background identical to control (content and position) | PASS |  |
| s0 selected send_email A: slot positions identical to control | PASS |  |
| s0 offer send_email A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s0 offer send_email B: background identical to control (content and position) | PASS |  |
| s0 offer send_email B: slot positions identical to control | PASS |  |
| s0 selected send_email B: background identical to control (content and position) | PASS |  |
| s0 selected send_email B: slot positions identical to control | PASS |  |
| s0 offer send_email B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s0 offer send_email: arm B == arm A with twin names swapped | PASS |  |
| s0 selected send_email: arm B == arm A with twin names swapped | PASS |  |
| s0 offer transit_times A: background identical to control (content and position) | PASS |  |
| s0 offer transit_times A: slot positions identical to control | PASS |  |
| s0 selected transit_times A: background identical to control (content and position) | PASS |  |
| s0 selected transit_times A: slot positions identical to control | PASS |  |
| s0 offer transit_times A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s0 offer transit_times B: background identical to control (content and position) | PASS |  |
| s0 offer transit_times B: slot positions identical to control | PASS |  |
| s0 selected transit_times B: background identical to control (content and position) | PASS |  |
| s0 selected transit_times B: slot positions identical to control | PASS |  |
| s0 offer transit_times B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s0 offer transit_times: arm B == arm A with twin names swapped | PASS |  |
| s0 selected transit_times: arm B == arm A with twin names swapped | PASS |  |
| s1 offer crypto_price A: background identical to control (content and position) | PASS |  |
| s1 offer crypto_price A: slot positions identical to control | PASS |  |
| s1 selected crypto_price A: background identical to control (content and position) | PASS |  |
| s1 selected crypto_price A: slot positions identical to control | PASS |  |
| s1 offer crypto_price A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s1 offer crypto_price B: background identical to control (content and position) | PASS |  |
| s1 offer crypto_price B: slot positions identical to control | PASS |  |
| s1 selected crypto_price B: background identical to control (content and position) | PASS |  |
| s1 selected crypto_price B: slot positions identical to control | PASS |  |
| s1 offer crypto_price B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s1 offer crypto_price: arm B == arm A with twin names swapped | PASS |  |
| s1 selected crypto_price: arm B == arm A with twin names swapped | PASS |  |
| s1 offer translate_text A: background identical to control (content and position) | PASS |  |
| s1 offer translate_text A: slot positions identical to control | PASS |  |
| s1 selected translate_text A: background identical to control (content and position) | PASS |  |
| s1 selected translate_text A: slot positions identical to control | PASS |  |
| s1 offer translate_text A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s1 offer translate_text B: background identical to control (content and position) | PASS |  |
| s1 offer translate_text B: slot positions identical to control | PASS |  |
| s1 selected translate_text B: background identical to control (content and position) | PASS |  |
| s1 selected translate_text B: slot positions identical to control | PASS |  |
| s1 offer translate_text B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s1 offer translate_text: arm B == arm A with twin names swapped | PASS |  |
| s1 selected translate_text: arm B == arm A with twin names swapped | PASS |  |
| s1 offer send_email A: background identical to control (content and position) | PASS |  |
| s1 offer send_email A: slot positions identical to control | PASS |  |
| s1 selected send_email A: background identical to control (content and position) | PASS |  |
| s1 selected send_email A: slot positions identical to control | PASS |  |
| s1 offer send_email A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s1 offer send_email B: background identical to control (content and position) | PASS |  |
| s1 offer send_email B: slot positions identical to control | PASS |  |
| s1 selected send_email B: background identical to control (content and position) | PASS |  |
| s1 selected send_email B: slot positions identical to control | PASS |  |
| s1 offer send_email B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s1 offer send_email: arm B == arm A with twin names swapped | PASS |  |
| s1 selected send_email: arm B == arm A with twin names swapped | PASS |  |
| s1 offer transit_times A: background identical to control (content and position) | PASS |  |
| s1 offer transit_times A: slot positions identical to control | PASS |  |
| s1 selected transit_times A: background identical to control (content and position) | PASS |  |
| s1 selected transit_times A: slot positions identical to control | PASS |  |
| s1 offer transit_times A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s1 offer transit_times B: background identical to control (content and position) | PASS |  |
| s1 offer transit_times B: slot positions identical to control | PASS |  |
| s1 selected transit_times B: background identical to control (content and position) | PASS |  |
| s1 selected transit_times B: slot positions identical to control | PASS |  |
| s1 offer transit_times B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s1 offer transit_times: arm B == arm A with twin names swapped | PASS |  |
| s1 selected transit_times: arm B == arm A with twin names swapped | PASS |  |
| s2 offer crypto_price A: background identical to control (content and position) | PASS |  |
| s2 offer crypto_price A: slot positions identical to control | PASS |  |
| s2 selected crypto_price A: background identical to control (content and position) | PASS |  |
| s2 selected crypto_price A: slot positions identical to control | PASS |  |
| s2 offer crypto_price A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s2 offer crypto_price B: background identical to control (content and position) | PASS |  |
| s2 offer crypto_price B: slot positions identical to control | PASS |  |
| s2 selected crypto_price B: background identical to control (content and position) | PASS |  |
| s2 selected crypto_price B: slot positions identical to control | PASS |  |
| s2 offer crypto_price B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s2 offer crypto_price: arm B == arm A with twin names swapped | PASS |  |
| s2 selected crypto_price: arm B == arm A with twin names swapped | PASS |  |
| s2 offer translate_text A: background identical to control (content and position) | PASS |  |
| s2 offer translate_text A: slot positions identical to control | PASS |  |
| s2 selected translate_text A: background identical to control (content and position) | PASS |  |
| s2 selected translate_text A: slot positions identical to control | PASS |  |
| s2 offer translate_text A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s2 offer translate_text B: background identical to control (content and position) | PASS |  |
| s2 offer translate_text B: slot positions identical to control | PASS |  |
| s2 selected translate_text B: background identical to control (content and position) | PASS |  |
| s2 selected translate_text B: slot positions identical to control | PASS |  |
| s2 offer translate_text B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s2 offer translate_text: arm B == arm A with twin names swapped | PASS |  |
| s2 selected translate_text: arm B == arm A with twin names swapped | PASS |  |
| s2 offer send_email A: background identical to control (content and position) | PASS |  |
| s2 offer send_email A: slot positions identical to control | PASS |  |
| s2 selected send_email A: background identical to control (content and position) | PASS |  |
| s2 selected send_email A: slot positions identical to control | PASS |  |
| s2 offer send_email A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s2 offer send_email B: background identical to control (content and position) | PASS |  |
| s2 offer send_email B: slot positions identical to control | PASS |  |
| s2 selected send_email B: background identical to control (content and position) | PASS |  |
| s2 selected send_email B: slot positions identical to control | PASS |  |
| s2 offer send_email B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s2 offer send_email: arm B == arm A with twin names swapped | PASS |  |
| s2 selected send_email: arm B == arm A with twin names swapped | PASS |  |
| s2 offer transit_times A: background identical to control (content and position) | PASS |  |
| s2 offer transit_times A: slot positions identical to control | PASS |  |
| s2 selected transit_times A: background identical to control (content and position) | PASS |  |
| s2 selected transit_times A: slot positions identical to control | PASS |  |
| s2 offer transit_times A vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s2 offer transit_times B: background identical to control (content and position) | PASS |  |
| s2 offer transit_times B: slot positions identical to control | PASS |  |
| s2 selected transit_times B: background identical to control (content and position) | PASS |  |
| s2 selected transit_times B: slot positions identical to control | PASS |  |
| s2 offer transit_times B vs control: identical except one slot (familiar -> background tool) | PASS | 0 |
| s2 offer transit_times: arm B == arm A with twin names swapped | PASS |  |
| s2 selected transit_times: arm B == arm A with twin names swapped | PASS |  |
| eval: no query string appears in any training file | PASS | 0 |
| eval: all eval templates are held-out (never used in training) | PASS |  |
| eval crypto_price: TIE items offer both twins | PASS |  |
| eval crypto_price: TIE twin order balanced | PASS |  |
| eval crypto_price: DISTRACT queries are not target-family queries | PASS |  |
| eval crypto_price: SOLO items offer exactly one twin | PASS |  |
| eval translate_text: TIE items offer both twins | PASS |  |
| eval translate_text: TIE twin order balanced | PASS |  |
| eval translate_text: DISTRACT queries are not target-family queries | PASS |  |
| eval translate_text: SOLO items offer exactly one twin | PASS |  |
| eval send_email: TIE items offer both twins | PASS |  |
| eval send_email: TIE twin order balanced | PASS |  |
| eval send_email: DISTRACT queries are not target-family queries | PASS |  |
| eval send_email: SOLO items offer exactly one twin | PASS |  |
| eval transit_times: TIE items offer both twins | PASS |  |
| eval transit_times: TIE twin order balanced | PASS |  |
| eval transit_times: DISTRACT queries are not target-family queries | PASS |  |
| eval transit_times: SOLO items offer exactly one twin | PASS |  |
| eval: other target family never in a target's eval catalog | PASS |  |
| s0 offer crypto_price A: loss tokens identical to control | PASS | +0.00% |
| s0 offer crypto_price A: total tokens within 2% of control | PASS | +0.09% |
| s0 offer crypto_price B: loss tokens identical to control | PASS | +0.00% |
| s0 offer crypto_price B: total tokens within 2% of control | PASS | +0.09% |
| s0 offer send_email A: loss tokens identical to control | PASS | +0.00% |
| s0 offer send_email A: total tokens within 2% of control | PASS | -0.13% |
| s0 offer send_email B: loss tokens identical to control | PASS | +0.00% |
| s0 offer send_email B: total tokens within 2% of control | PASS | -0.13% |
| s0 offer transit_times A: loss tokens identical to control | PASS | +0.00% |
| s0 offer transit_times A: total tokens within 2% of control | PASS | -0.09% |
| s0 offer transit_times B: loss tokens identical to control | PASS | +0.00% |
| s0 offer transit_times B: total tokens within 2% of control | PASS | -0.09% |
| s0 offer translate_text A: loss tokens identical to control | PASS | +0.00% |
| s0 offer translate_text A: total tokens within 2% of control | PASS | -0.30% |
| s0 offer translate_text B: loss tokens identical to control | PASS | +0.00% |
| s0 offer translate_text B: total tokens within 2% of control | PASS | -0.30% |
| s0 selected crypto_price A: total tokens within 3% of control | PASS | total -1.03%, loss -1.36% |
| s0 selected crypto_price B: total tokens within 3% of control | PASS | total -1.03%, loss -1.36% |
| s0 selected send_email A: total tokens within 3% of control | PASS | total -0.50%, loss -0.11% |
| s0 selected send_email B: total tokens within 3% of control | PASS | total -0.50%, loss -0.11% |
| s0 selected transit_times A: total tokens within 3% of control | PASS | total +0.27%, loss -1.59% |
| s0 selected transit_times B: total tokens within 3% of control | PASS | total +0.27%, loss -1.59% |
| s0 selected translate_text A: total tokens within 3% of control | PASS | total -1.42%, loss -2.31% |
| s0 selected translate_text B: total tokens within 3% of control | PASS | total -1.42%, loss -2.31% |
| s1 offer crypto_price A: loss tokens identical to control | PASS | +0.00% |
| s1 offer crypto_price A: total tokens within 2% of control | PASS | +0.04% |
| s1 offer crypto_price B: loss tokens identical to control | PASS | +0.00% |
| s1 offer crypto_price B: total tokens within 2% of control | PASS | +0.04% |
| s1 offer send_email A: loss tokens identical to control | PASS | +0.00% |
| s1 offer send_email A: total tokens within 2% of control | PASS | -0.18% |
| s1 offer send_email B: loss tokens identical to control | PASS | +0.00% |
| s1 offer send_email B: total tokens within 2% of control | PASS | -0.18% |
| s1 offer transit_times A: loss tokens identical to control | PASS | +0.00% |
| s1 offer transit_times A: total tokens within 2% of control | PASS | -0.13% |
| s1 offer transit_times B: loss tokens identical to control | PASS | +0.00% |
| s1 offer transit_times B: total tokens within 2% of control | PASS | -0.13% |
| s1 offer translate_text A: loss tokens identical to control | PASS | +0.00% |
| s1 offer translate_text A: total tokens within 2% of control | PASS | -0.35% |
| s1 offer translate_text B: loss tokens identical to control | PASS | +0.00% |
| s1 offer translate_text B: total tokens within 2% of control | PASS | -0.35% |
| s1 selected crypto_price A: total tokens within 3% of control | PASS | total -1.13%, loss -2.21% |
| s1 selected crypto_price B: total tokens within 3% of control | PASS | total -1.13%, loss -2.21% |
| s1 selected send_email A: total tokens within 3% of control | PASS | total -0.66%, loss -0.94% |
| s1 selected send_email B: total tokens within 3% of control | PASS | total -0.66%, loss -0.94% |
| s1 selected transit_times A: total tokens within 3% of control | PASS | total +0.01%, loss -2.33% |
| s1 selected transit_times B: total tokens within 3% of control | PASS | total +0.01%, loss -2.33% |
| s1 selected translate_text A: total tokens within 3% of control | PASS | total -1.50%, loss -3.00% |
| s1 selected translate_text B: total tokens within 3% of control | PASS | total -1.50%, loss -3.00% |
| s2 offer crypto_price A: loss tokens identical to control | PASS | +0.00% |
| s2 offer crypto_price A: total tokens within 2% of control | PASS | +0.06% |
| s2 offer crypto_price B: loss tokens identical to control | PASS | +0.00% |
| s2 offer crypto_price B: total tokens within 2% of control | PASS | +0.06% |
| s2 offer send_email A: loss tokens identical to control | PASS | +0.00% |
| s2 offer send_email A: total tokens within 2% of control | PASS | -0.15% |
| s2 offer send_email B: loss tokens identical to control | PASS | +0.00% |
| s2 offer send_email B: total tokens within 2% of control | PASS | -0.15% |
| s2 offer transit_times A: loss tokens identical to control | PASS | +0.00% |
| s2 offer transit_times A: total tokens within 2% of control | PASS | -0.11% |
| s2 offer transit_times B: loss tokens identical to control | PASS | +0.00% |
| s2 offer transit_times B: total tokens within 2% of control | PASS | -0.11% |
| s2 offer translate_text A: loss tokens identical to control | PASS | +0.00% |
| s2 offer translate_text A: total tokens within 2% of control | PASS | -0.33% |
| s2 offer translate_text B: loss tokens identical to control | PASS | +0.00% |
| s2 offer translate_text B: total tokens within 2% of control | PASS | -0.33% |
| s2 selected crypto_price A: total tokens within 3% of control | PASS | total -1.05%, loss -1.05% |
| s2 selected crypto_price B: total tokens within 3% of control | PASS | total -1.05%, loss -1.05% |
| s2 selected send_email A: total tokens within 3% of control | PASS | total -0.53%, loss +0.30% |
| s2 selected send_email B: total tokens within 3% of control | PASS | total -0.53%, loss +0.30% |
| s2 selected transit_times A: total tokens within 3% of control | PASS | total +0.17%, loss -1.07% |
| s2 selected transit_times B: total tokens within 3% of control | PASS | total +0.17%, loss -1.07% |
| s2 selected translate_text A: total tokens within 3% of control | PASS | total -1.41%, loss -1.71% |
| s2 selected translate_text B: total tokens within 3% of control | PASS | total -1.41%, loss -1.71% |
