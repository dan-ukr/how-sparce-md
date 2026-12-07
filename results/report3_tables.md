
## T1. Gold-B panel: per model and run

| model | run | responses | labels_mean | empty_share | scene_labels_mean | labels_with_citation_share | reasoning_tokens_mean | cost_usd |
|---|---|---|---|---|---|---|---|---|
| deepseek-v4-pro | 1 | 278 | 1.629 | 0.263 | 0.468 | 1 | 817.968 | 0.883 |
| deepseek-v4-pro | 2 | 278 | 1.651 | 0.266 | 0.421 | 1 | 790.313 | 0.847 |
| deepseek-v4-pro | 3 | 278 | 1.594 | 0.288 | 0.381 | 1 | 777.478 | 0.789 |
| grok-4.7 | 1 | 278 | 1.752 | 0.302 | 0.554 | 1 | 1908.367 | 4.176 |
| grok-4.7 | 2 | 278 | 1.784 | 0.302 | 0.540 | 1 | 1897.741 | 3.794 |
| grok-4.7 | 3 | 278 | 1.795 | 0.291 | 0.558 | 1 | 1931.320 | 3.795 |
| qwen4-max | 1 | 278 | 1.871 | 0.241 | 0.741 | 1 | 312.007 | 1.010 |
| qwen4-max | 2 | 278 | 1.871 | 0.241 | 0.730 | 1 | 303.996 | 0.518 |
| qwen4-max | 3 | 278 | 1.896 | 0.237 | 0.759 | 1 | 315.040 | 0.511 |


## T2. Gold-B panel: empty answers by case (gold-A, all runs)

| case | deepseek-v4-pro | grok-4.7 | qwen4-max |
|---|---|---|---|
| Amapiano | 0.005 | 0.015 | 0 |
| Asian Underground | 0.167 | 0.156 | 0.144 |
| Kyiv | 0.539 | 0.578 | 0.471 |
| Mahraganat | 0.088 | 0.105 | 0 |
| Neoperreo | 0.009 | 0 | 0 |


## T3. Agreement and stability

| measure | raters | items | value |
|---|---|---|---|
| fleiss_kappa | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 768 | 0.527 |
| cohen_kappa | deepseek/deepseek-v4-pro/qwen/qwen4-max | 768 | 0.535 |
| cohen_kappa | deepseek/deepseek-v4-pro/x-ai/grok-4.7 | 768 | 0.572 |
| cohen_kappa | qwen/qwen4-max/x-ai/grok-4.7 | 768 | 0.478 |
| fleiss_kappa_has_scene_label | deepseek/deepseek-v4-pro/qwen/qwen4-max/x-ai/grok-4.7 | 278 | 0.623 |

| model | mean_pairwise_jaccard | n_pairs |
|---|---|---|
| deepseek/deepseek-v4-pro | 0.799 | 834 |
| qwen/qwen4-max | 0.926 | 834 |
| x-ai/grok-4.7 | 0.937 | 834 |

| units | items | fleiss_kappa | labels_with_2of3 | gold-A labelled: Kyiv | gold-A labelled: Amapiano | gold-A labelled: Neoperreo | gold-A labelled: Mahraganat | gold-A labelled: Asian |
|---|---|---|---|---|---|---|---|---|
| frozen (QID / normalised string) | 768 | 0.527 | 449 | 15/34 | 68/68 | 36/36 | 18/19 | 26/30 |
| wording variants merged (exploratory) | 618 | 0.511 | 431 | 15/34 | 68/68 | 36/36 | 18/19 | 26/30 |


## T4. Gold-B coverage by case

| gold_a | case | n | with_evidence_page | labelled | uncertain | with_scene_label | gold_labels | labels_per_labelled |
|---|---|---|---|---|---|---|---|---|
|  | Amapiano | 8 | 2 | 1 | 7 | 0 | 1 | 1 |
|  | Asian Underground | 16 | 7 | 6 | 10 | 6 | 11 | 1.833 |
|  | Kyiv | 13 | 11 | 9 | 4 | 0 | 16 | 1.778 |
|  | Mahraganat | 20 | 15 | 9 | 11 | 1 | 9 | 1 |
|  | Neoperreo | 34 | 14 | 14 | 20 | 13 | 24 | 1.714 |
| Y | Amapiano | 68 | 68 | 68 | 0 | 12 | 117 | 1.721 |
| Y | Asian Underground | 30 | 27 | 26 | 4 | 23 | 83 | 3.192 |
| Y | Kyiv | 34 | 34 | 15 | 19 | 5 | 45 | 3 |
| Y | Mahraganat | 19 | 19 | 18 | 1 | 11 | 33 | 1.833 |
| Y | Neoperreo | 36 | 36 | 36 | 0 | 35 | 110 | 3.056 |


## T5. Accepted gold-B labels: number of agreeing models, QID coverage

| case | labels | three_models | two_models | with_qid | scene_level |
|---|---|---|---|---|---|
| Amapiano | 117 | 99 | 18 | 110 | 15 |
| Asian Underground | 83 | 59 | 24 | 77 | 26 |
| Kyiv | 45 | 27 | 18 | 39 | 6 |
| Mahraganat | 33 | 25 | 8 | 31 | 13 |
| Neoperreo | 110 | 94 | 16 | 107 | 44 |


## T6. Concept types of proposed labels (gold-A): accepted / rejected

| case | type | rejected | accepted |
|---|---|---|---|
| Amapiano | collective/label/org | 1 | 0 |
| Amapiano | genre | 16 | 99 |
| Amapiano | genre (unmapped) | 14 | 18 |
| Asian Underground | collective/label/org | 6 | 4 |
| Asian Underground | genre | 36 | 45 |
| Asian Underground | genre (unmapped) | 21 | 13 |
| Asian Underground | scene/movement | 2 | 21 |
| Kyiv | collective/label/org | 5 | 3 |
| Kyiv | genre | 32 | 28 |
| Kyiv | genre (unmapped) | 22 | 12 |
| Kyiv | scene/movement | 25 | 2 |
| Mahraganat | collective/label/org | 2 | 0 |
| Mahraganat | genre | 18 | 30 |
| Mahraganat | genre (unmapped) | 4 | 3 |
| Neoperreo | collective/label/org | 3 | 6 |
| Neoperreo | genre | 32 | 97 |
| Neoperreo | genre (unmapped) | 10 | 7 |
| Neoperreo | scene/movement | 6 | 0 |


## T7. Kind of disagreement for rejected labels

| case | distinct concept | wording variant of an accepted label | wording variant of another rejected label (no consensus on wording) |
|---|---|---|---|
| Amapiano | 17 | 7 | 7 |
| Asian Underground | 33 | 19 | 13 |
| Kyiv | 40 | 12 | 32 |
| Mahraganat | 15 | 4 | 5 |
| Neoperreo | 26 | 15 | 10 |

| type | distinct concept | wording variant of an accepted label | wording variant of another rejected label (no consensus on wording) |
|---|---|---|---|
| collective/label/org | 8 | 3 | 6 |
| genre | 91 | 23 | 20 |
| genre (unmapped) | 30 | 25 | 16 |
| scene/movement | 2 | 6 | 25 |


## T8. Kyiv uncertain artists: what each model proposed (majority of runs)

| model | artists | no_majority_label | no_label_in_any_run |
|---|---|---|---|
| deepseek-v4-pro | 19 | 19 | 13 |
| grok-4.7 | 19 | 19 | 19 |
| qwen4-max | 19 | 17 | 15 |


## T9. E3 decomposition, all k (labelled gold-A artists)

| gold | k | case | A no labels | B source OOV | C gold not in target vocabulary | D mapping miss | E hit |
|---|---|---|---|---|---|---|---|
| any | 1 | Amapiano | 17 | 48 | 2 | 0 | 1 |
| any | 1 | Asian Underground | 5 | 5 | 5 | 5 | 6 |
| any | 1 | Kyiv | 7 | 5 | 0 | 0 | 3 |
| any | 1 | Mahraganat | 11 | 7 | 0 | 0 | 0 |
| any | 1 | Neoperreo | 8 | 17 | 2 | 1 | 8 |
| any | 5 | Amapiano | 17 | 48 | 2 | 0 | 1 |
| any | 5 | Asian Underground | 5 | 5 | 5 | 4 | 7 |
| any | 5 | Kyiv | 7 | 5 | 0 | 0 | 3 |
| any | 5 | Mahraganat | 11 | 7 | 0 | 0 | 0 |
| any | 5 | Neoperreo | 8 | 17 | 2 | 1 | 8 |
| any | 10 | Amapiano | 17 | 48 | 2 | 0 | 1 |
| any | 10 | Asian Underground | 5 | 5 | 5 | 3 | 8 |
| any | 10 | Kyiv | 7 | 5 | 0 | 0 | 3 |
| any | 10 | Mahraganat | 11 | 7 | 0 | 0 | 0 |
| any | 10 | Neoperreo | 8 | 17 | 2 | 0 | 9 |
| relevant | 1 | Amapiano | 17 | 48 | 3 | 0 | 0 |
| relevant | 1 | Asian Underground | 5 | 5 | 12 | 3 | 1 |
| relevant | 1 | Kyiv | 7 | 5 | 1 | 2 | 0 |
| relevant | 1 | Mahraganat | 11 | 7 | 0 | 0 | 0 |
| relevant | 1 | Neoperreo | 8 | 17 | 8 | 2 | 1 |
| relevant | 5 | Amapiano | 17 | 48 | 3 | 0 | 0 |
| relevant | 5 | Asian Underground | 5 | 5 | 12 | 3 | 1 |
| relevant | 5 | Kyiv | 7 | 5 | 1 | 1 | 1 |
| relevant | 5 | Mahraganat | 11 | 7 | 0 | 0 | 0 |
| relevant | 5 | Neoperreo | 8 | 17 | 8 | 2 | 1 |
| relevant | 10 | Amapiano | 17 | 48 | 3 | 0 | 0 |
| relevant | 10 | Asian Underground | 5 | 5 | 12 | 3 | 1 |
| relevant | 10 | Kyiv | 7 | 5 | 1 | 0 | 2 |
| relevant | 10 | Mahraganat | 11 | 7 | 0 | 0 | 0 |
| relevant | 10 | Neoperreo | 8 | 17 | 8 | 1 | 2 |


## T10. E3 mapping accuracy where testable

| gold | pairs | n | artists | hit@1 | hit@5 | hit@10 |
|---|---|---|---|---|---|---|
| any | all evaluable pairs | 780 | 24 | 0.221 | 0.367 | 0.465 |
| any | identity pairs (same string) | 57 | 15 | 0.860 | 1 | 1 |
| any | non-identity pairs | 723 | 24 | 0.170 | 0.317 | 0.423 |
| relevant | all evaluable pairs | 290 | 9 | 0.034 | 0.141 | 0.272 |
| relevant | identity pairs (same string) | 0 | 0 |  |  |  |
| relevant | non-identity pairs | 290 | 9 | 0.034 | 0.141 | 0.272 |


## T11. E3 mapping accuracy by language pair (gold = any)

| src_lang | target | pairs | hit1 | hit5 | hit10 |
|---|---|---|---|---|---|
| cs | en | 22 | 0.227 | 0.409 | 0.500 |
| cs | es | 22 | 0.136 | 0.273 | 0.273 |
| cs | fr | 22 | 0.182 | 0.318 | 0.409 |
| cs | ja | 5 | 0.200 | 0.200 | 0.200 |
| cs | nl | 21 | 0.333 | 0.476 | 0.524 |
| en | cs | 79 | 0.241 | 0.443 | 0.557 |
| en | es | 94 | 0.202 | 0.309 | 0.362 |
| en | fr | 94 | 0.170 | 0.330 | 0.447 |
| en | ja | 40 | 0.175 | 0.325 | 0.350 |
| en | nl | 79 | 0.215 | 0.316 | 0.456 |
| es | cs | 21 | 0.238 | 0.571 | 0.571 |
| es | en | 22 | 0.364 | 0.409 | 0.591 |
| es | fr | 22 | 0.227 | 0.455 | 0.591 |
| es | ja | 4 | 0.250 | 0.250 | 0.250 |
| es | nl | 20 | 0.150 | 0.350 | 0.500 |
| fr | cs | 22 | 0.273 | 0.591 | 0.636 |
| fr | en | 23 | 0.391 | 0.435 | 0.609 |
| fr | es | 23 | 0.304 | 0.478 | 0.522 |
| fr | ja | 4 | 0.250 | 0.250 | 0.500 |
| fr | nl | 21 | 0.190 | 0.381 | 0.524 |
| ja | cs | 4 | 0.250 | 0.250 | 0.500 |
| ja | en | 4 | 0.250 | 0.250 | 0.250 |
| ja | es | 4 | 0.250 | 0.250 | 0.250 |
| ja | fr | 4 | 0.250 | 0.250 | 0.250 |
| ja | nl | 4 | 0.250 | 0.250 | 0.250 |
| nl | cs | 24 | 0.292 | 0.625 | 0.625 |
| nl | en | 24 | 0.208 | 0.292 | 0.542 |
| nl | es | 24 | 0.167 | 0.167 | 0.333 |
| nl | fr | 24 | 0.125 | 0.250 | 0.417 |
| nl | ja | 4 | 0.250 | 0.250 | 0.250 |


## T12. E4 consistent comparison, modes a/b, all K, all cases (149 common artists)

| model | mode | K | case | n | coverage | abstention | precision | recall_all | recall_answered | f1_answered | precision_relevant | recall_relevant_all | any_k_relevant | mean_predictions |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| claude-sonnet-5.5 | a | 1 | Amapiano | 66 | 0.545 | 0.455 | 0.778 | 0.277 | 0.508 | 0.614 | 0.750 | 0.348 | 0.409 | 1 |
| claude-sonnet-5.5 | a | 1 | Neoperreo | 34 | 0.206 | 0.794 | 0.714 | 0.049 | 0.238 | 0.357 | 0.571 | 0.081 | 0.118 | 1 |
| claude-sonnet-5.5 | a | 1 | Kyiv | 13 | 0 | 1 |  | 0 |  |  |  | 0 | 0 |  |
| claude-sonnet-5.5 | a | 1 | Asian Underground | 18 | 0.722 | 0.278 | 0.692 | 0.124 | 0.172 | 0.275 | 0.692 | 0.264 | 0.500 | 1 |
| claude-sonnet-5.5 | a | 1 | Mahraganat | 18 | 0.222 | 0.778 | 1 | 0.141 | 0.633 | 0.776 | 1 | 0.157 | 0.222 | 1 |
| claude-sonnet-5.5 | a | 1 | ALL | 149 | 0.403 | 0.597 | 0.767 | 0.166 | 0.412 | 0.536 | 0.733 | 0.224 | 0.295 | 1 |
| gemini-3.8-flash | a | 1 | Amapiano | 66 | 0.970 | 0.030 | 0.859 | 0.623 | 0.642 | 0.735 | 0.844 | 0.717 | 0.818 | 1 |
| gemini-3.8-flash | a | 1 | Neoperreo | 34 | 0.735 | 0.265 | 0.640 | 0.211 | 0.287 | 0.397 | 0.600 | 0.306 | 0.441 | 1 |
| gemini-3.8-flash | a | 1 | Kyiv | 13 | 0.692 | 0.308 | 0.333 | 0.133 | 0.193 | 0.244 | 0.222 | 0.064 | 0.154 | 1 |
| gemini-3.8-flash | a | 1 | Asian Underground | 18 | 0.889 | 0.111 | 0.562 | 0.115 | 0.129 | 0.210 | 0.562 | 0.250 | 0.500 | 1 |
| gemini-3.8-flash | a | 1 | Mahraganat | 18 | 0.889 | 0.111 | 0.750 | 0.432 | 0.486 | 0.590 | 0.750 | 0.565 | 0.667 | 1 |
| gemini-3.8-flash | a | 1 | ALL | 149 | 0.872 | 0.128 | 0.731 | 0.402 | 0.461 | 0.565 | 0.708 | 0.492 | 0.617 | 1 |
| gpt-5.4-mini | a | 1 | Amapiano | 66 | 0.848 | 0.152 | 0.839 | 0.528 | 0.623 | 0.715 | 0.821 | 0.604 | 0.697 | 1 |
| gpt-5.4-mini | a | 1 | Neoperreo | 34 | 0.529 | 0.471 | 0.444 | 0.068 | 0.129 | 0.200 | 0.167 | 0.051 | 0.088 | 1 |
| gpt-5.4-mini | a | 1 | Kyiv | 13 | 0.077 | 0.923 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| gpt-5.4-mini | a | 1 | Asian Underground | 18 | 0.722 | 0.278 | 0.769 | 0.129 | 0.178 | 0.289 | 0.615 | 0.194 | 0.444 | 1 |
| gpt-5.4-mini | a | 1 | Mahraganat | 18 | 0.500 | 0.500 | 0.556 | 0.176 | 0.352 | 0.431 | 0.556 | 0.250 | 0.278 | 1 |
| gpt-5.4-mini | a | 1 | ALL | 149 | 0.651 | 0.349 | 0.722 | 0.286 | 0.440 | 0.547 | 0.639 | 0.333 | 0.416 | 1 |
| mistral-large-4-0 | a | 1 | Amapiano | 66 | 0.727 | 0.273 | 0.396 | 0.175 | 0.240 | 0.299 | 0.333 | 0.187 | 0.242 | 1 |
| mistral-large-4-0 | a | 1 | Neoperreo | 34 | 0.588 | 0.412 | 0.150 | 0.027 | 0.046 | 0.070 | 0.150 | 0.066 | 0.088 | 1 |
| mistral-large-4-0 | a | 1 | Kyiv | 13 | 0.385 | 0.615 | 0.200 | 0.019 | 0.050 | 0.080 | 0 | 0 | 0 | 1 |
| mistral-large-4-0 | a | 1 | Asian Underground | 18 | 0.889 | 0.111 | 0.188 | 0.034 | 0.039 | 0.064 | 0.188 | 0.083 | 0.167 | 1 |
| mistral-large-4-0 | a | 1 | Mahraganat | 18 | 0.611 | 0.389 | 0.182 | 0.074 | 0.121 | 0.145 | 0.182 | 0.083 | 0.111 | 1 |
| mistral-large-4-0 | a | 1 | ALL | 149 | 0.671 | 0.329 | 0.280 | 0.098 | 0.146 | 0.192 | 0.240 | 0.118 | 0.161 | 1 |
| claude-sonnet-5.5 | b | 1 | Amapiano | 66 | 0.530 | 0.470 | 0.857 | 0.300 | 0.565 | 0.681 | 0.829 | 0.379 | 0.439 | 1 |
| claude-sonnet-5.5 | b | 1 | Neoperreo | 34 | 0.382 | 0.618 | 0.769 | 0.111 | 0.290 | 0.421 | 0.769 | 0.184 | 0.294 | 1 |
| claude-sonnet-5.5 | b | 1 | Kyiv | 13 | 0 | 1 |  | 0 |  |  |  | 0 | 0 |  |
| claude-sonnet-5.5 | b | 1 | Asian Underground | 18 | 0.667 | 0.333 | 0.750 | 0.124 | 0.186 | 0.298 | 0.667 | 0.236 | 0.444 | 1 |
| claude-sonnet-5.5 | b | 1 | Mahraganat | 18 | 0.278 | 0.722 | 0.800 | 0.141 | 0.507 | 0.620 | 0.800 | 0.157 | 0.222 | 1 |
| claude-sonnet-5.5 | b | 1 | ALL | 149 | 0.436 | 0.564 | 0.815 | 0.190 | 0.436 | 0.568 | 0.785 | 0.257 | 0.342 | 1 |
| gemini-3.8-flash | b | 1 | Amapiano | 66 | 0.970 | 0.030 | 0.844 | 0.615 | 0.635 | 0.724 | 0.828 | 0.710 | 0.803 | 1 |
| gemini-3.8-flash | b | 1 | Neoperreo | 34 | 0.706 | 0.294 | 0.667 | 0.173 | 0.245 | 0.358 | 0.625 | 0.268 | 0.441 | 1 |
| gemini-3.8-flash | b | 1 | Kyiv | 13 | 0.615 | 0.385 | 0.375 | 0.095 | 0.154 | 0.219 | 0.250 | 0.064 | 0.154 | 1 |
| gemini-3.8-flash | b | 1 | Asian Underground | 18 | 0.889 | 0.111 | 0.625 | 0.170 | 0.192 | 0.293 | 0.625 | 0.306 | 0.556 | 1 |
| gemini-3.8-flash | b | 1 | Mahraganat | 18 | 0.833 | 0.167 | 0.800 | 0.481 | 0.578 | 0.671 | 0.800 | 0.639 | 0.667 | 1 |
| gemini-3.8-flash | b | 1 | ALL | 149 | 0.852 | 0.148 | 0.748 | 0.399 | 0.468 | 0.576 | 0.724 | 0.495 | 0.617 | 1 |
| gpt-5.4-mini | b | 1 | Amapiano | 66 | 0.788 | 0.212 | 0.865 | 0.498 | 0.632 | 0.731 | 0.846 | 0.566 | 0.667 | 1 |
| gpt-5.4-mini | b | 1 | Neoperreo | 34 | 0.529 | 0.471 | 0.611 | 0.118 | 0.223 | 0.327 | 0.500 | 0.169 | 0.265 | 1 |
| gpt-5.4-mini | b | 1 | Kyiv | 13 | 0.077 | 0.923 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| gpt-5.4-mini | b | 1 | Asian Underground | 18 | 0.778 | 0.222 | 0.571 | 0.106 | 0.136 | 0.219 | 0.571 | 0.208 | 0.444 | 1 |
| gpt-5.4-mini | b | 1 | Mahraganat | 18 | 0.389 | 0.611 | 0.429 | 0.085 | 0.219 | 0.290 | 0.429 | 0.130 | 0.167 | 1 |
| gpt-5.4-mini | b | 1 | ALL | 149 | 0.617 | 0.383 | 0.728 | 0.271 | 0.438 | 0.547 | 0.696 | 0.330 | 0.430 | 1 |
| mistral-large-4-0 | b | 1 | Amapiano | 66 | 0.667 | 0.333 | 0.523 | 0.235 | 0.353 | 0.421 | 0.500 | 0.278 | 0.333 | 1 |
| mistral-large-4-0 | b | 1 | Neoperreo | 34 | 0.529 | 0.471 | 0.444 | 0.089 | 0.168 | 0.243 | 0.389 | 0.125 | 0.206 | 1 |
| mistral-large-4-0 | b | 1 | Kyiv | 13 | 0.538 | 0.462 | 0.143 | 0.026 | 0.048 | 0.071 | 0.143 | 0.038 | 0.077 | 1 |
| mistral-large-4-0 | b | 1 | Asian Underground | 18 | 0.833 | 0.167 | 0.467 | 0.104 | 0.124 | 0.196 | 0.333 | 0.139 | 0.278 | 1 |
| mistral-large-4-0 | b | 1 | Mahraganat | 18 | 0.556 | 0.444 | 0.400 | 0.113 | 0.203 | 0.270 | 0.300 | 0.102 | 0.167 | 1 |
| mistral-large-4-0 | b | 1 | ALL | 149 | 0.631 | 0.369 | 0.457 | 0.153 | 0.242 | 0.317 | 0.404 | 0.184 | 0.255 | 1 |
| claude-sonnet-5.5 | a | 3 | Amapiano | 66 | 0.545 | 0.455 | 0.417 | 0.349 | 0.641 | 0.505 | 0.333 | 0.386 | 0.439 | 2.889 |
| claude-sonnet-5.5 | a | 3 | Neoperreo | 34 | 0.206 | 0.794 | 0.381 | 0.078 | 0.381 | 0.381 | 0.238 | 0.096 | 0.147 | 3 |
| claude-sonnet-5.5 | a | 3 | Kyiv | 13 | 0 | 1 |  | 0 |  |  |  | 0 | 0 |  |
| claude-sonnet-5.5 | a | 3 | Asian Underground | 18 | 0.722 | 0.278 | 0.436 | 0.228 | 0.315 | 0.366 | 0.282 | 0.278 | 0.500 | 3 |
| claude-sonnet-5.5 | a | 3 | Mahraganat | 18 | 0.222 | 0.778 | 0.667 | 0.163 | 0.733 | 0.698 | 0.583 | 0.176 | 0.222 | 3 |
| claude-sonnet-5.5 | a | 3 | ALL | 149 | 0.403 | 0.597 | 0.433 | 0.220 | 0.546 | 0.483 | 0.328 | 0.248 | 0.315 | 2.933 |
| gemini-3.8-flash | a | 3 | Amapiano | 66 | 0.970 | 0.030 | 0.604 | 0.703 | 0.724 | 0.659 | 0.568 | 0.775 | 0.879 | 3 |
| gemini-3.8-flash | a | 3 | Neoperreo | 34 | 0.735 | 0.265 | 0.420 | 0.341 | 0.463 | 0.441 | 0.300 | 0.410 | 0.559 | 2.920 |
| gemini-3.8-flash | a | 3 | Kyiv | 13 | 0.692 | 0.308 | 0.315 | 0.247 | 0.357 | 0.335 | 0.148 | 0.128 | 0.154 | 2.889 |
| gemini-3.8-flash | a | 3 | Asian Underground | 18 | 0.889 | 0.111 | 0.417 | 0.269 | 0.302 | 0.350 | 0.208 | 0.278 | 0.500 | 3 |
| gemini-3.8-flash | a | 3 | Mahraganat | 18 | 0.889 | 0.111 | 0.667 | 0.529 | 0.595 | 0.629 | 0.625 | 0.657 | 0.722 | 3 |
| gemini-3.8-flash | a | 3 | ALL | 149 | 0.872 | 0.128 | 0.533 | 0.507 | 0.581 | 0.556 | 0.450 | 0.561 | 0.678 | 2.977 |
| gpt-5.4-mini | a | 3 | Amapiano | 66 | 0.848 | 0.152 | 0.539 | 0.603 | 0.710 | 0.613 | 0.485 | 0.639 | 0.712 | 2.643 |
| gpt-5.4-mini | a | 3 | Neoperreo | 34 | 0.529 | 0.471 | 0.352 | 0.144 | 0.271 | 0.306 | 0.130 | 0.089 | 0.176 | 2.778 |
| gpt-5.4-mini | a | 3 | Kyiv | 13 | 0.077 | 0.923 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| gpt-5.4-mini | a | 3 | Asian Underground | 18 | 0.722 | 0.278 | 0.487 | 0.213 | 0.295 | 0.367 | 0.205 | 0.194 | 0.444 | 2.846 |
| gpt-5.4-mini | a | 3 | Mahraganat | 18 | 0.500 | 0.500 | 0.444 | 0.289 | 0.578 | 0.502 | 0.370 | 0.324 | 0.389 | 3 |
| gpt-5.4-mini | a | 3 | ALL | 149 | 0.651 | 0.349 | 0.483 | 0.360 | 0.554 | 0.516 | 0.366 | 0.366 | 0.456 | 2.711 |
| mistral-large-4-0 | a | 3 | Amapiano | 66 | 0.727 | 0.273 | 0.306 | 0.250 | 0.343 | 0.323 | 0.194 | 0.217 | 0.273 | 2.708 |
| mistral-large-4-0 | a | 3 | Neoperreo | 34 | 0.588 | 0.412 | 0.183 | 0.084 | 0.143 | 0.161 | 0.083 | 0.081 | 0.118 | 2.900 |
| mistral-large-4-0 | a | 3 | Kyiv | 13 | 0.385 | 0.615 | 0.200 | 0.019 | 0.050 | 0.080 | 0 | 0 | 0 | 2.400 |
| mistral-large-4-0 | a | 3 | Asian Underground | 18 | 0.889 | 0.111 | 0.167 | 0.110 | 0.124 | 0.142 | 0.062 | 0.083 | 0.167 | 2.812 |
| mistral-large-4-0 | a | 3 | Mahraganat | 18 | 0.611 | 0.389 | 0.242 | 0.196 | 0.321 | 0.276 | 0.121 | 0.139 | 0.167 | 2.909 |
| mistral-large-4-0 | a | 3 | ALL | 149 | 0.671 | 0.329 | 0.247 | 0.169 | 0.251 | 0.249 | 0.133 | 0.141 | 0.188 | 2.770 |
| claude-sonnet-5.5 | b | 3 | Amapiano | 66 | 0.530 | 0.470 | 0.452 | 0.355 | 0.669 | 0.540 | 0.376 | 0.399 | 0.439 | 2.914 |
| claude-sonnet-5.5 | b | 3 | Neoperreo | 34 | 0.382 | 0.618 | 0.462 | 0.174 | 0.455 | 0.458 | 0.282 | 0.184 | 0.294 | 3 |
| claude-sonnet-5.5 | b | 3 | Kyiv | 13 | 0 | 1 |  | 0 |  |  |  | 0 | 0 |  |
| claude-sonnet-5.5 | b | 3 | Asian Underground | 18 | 0.667 | 0.333 | 0.444 | 0.223 | 0.335 | 0.382 | 0.250 | 0.250 | 0.444 | 3 |
| claude-sonnet-5.5 | b | 3 | Mahraganat | 18 | 0.278 | 0.722 | 0.467 | 0.152 | 0.547 | 0.504 | 0.467 | 0.176 | 0.222 | 3 |
| claude-sonnet-5.5 | b | 3 | ALL | 149 | 0.436 | 0.564 | 0.454 | 0.242 | 0.555 | 0.499 | 0.341 | 0.270 | 0.342 | 2.954 |
| gemini-3.8-flash | b | 3 | Amapiano | 66 | 0.970 | 0.030 | 0.620 | 0.704 | 0.726 | 0.669 | 0.589 | 0.790 | 0.894 | 2.969 |
| gemini-3.8-flash | b | 3 | Neoperreo | 34 | 0.706 | 0.294 | 0.472 | 0.324 | 0.458 | 0.465 | 0.292 | 0.351 | 0.529 | 2.958 |
| gemini-3.8-flash | b | 3 | Kyiv | 13 | 0.615 | 0.385 | 0.333 | 0.209 | 0.340 | 0.336 | 0.208 | 0.205 | 0.231 | 3 |
| gemini-3.8-flash | b | 3 | Asian Underground | 18 | 0.889 | 0.111 | 0.438 | 0.324 | 0.365 | 0.398 | 0.250 | 0.347 | 0.556 | 3 |
| gemini-3.8-flash | b | 3 | Mahraganat | 18 | 0.833 | 0.167 | 0.711 | 0.553 | 0.663 | 0.686 | 0.667 | 0.676 | 0.778 | 3 |
| gemini-3.8-flash | b | 3 | ALL | 149 | 0.852 | 0.148 | 0.562 | 0.510 | 0.598 | 0.579 | 0.475 | 0.572 | 0.698 | 2.976 |
| gpt-5.4-mini | b | 3 | Amapiano | 66 | 0.788 | 0.212 | 0.516 | 0.568 | 0.721 | 0.601 | 0.439 | 0.588 | 0.667 | 2.692 |
| gpt-5.4-mini | b | 3 | Neoperreo | 34 | 0.529 | 0.471 | 0.444 | 0.212 | 0.400 | 0.421 | 0.176 | 0.169 | 0.265 | 2.833 |
| gpt-5.4-mini | b | 3 | Kyiv | 13 | 0.077 | 0.923 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| gpt-5.4-mini | b | 3 | Asian Underground | 18 | 0.778 | 0.222 | 0.429 | 0.245 | 0.315 | 0.363 | 0.190 | 0.208 | 0.444 | 2.929 |
| gpt-5.4-mini | b | 3 | Mahraganat | 18 | 0.389 | 0.611 | 0.524 | 0.237 | 0.610 | 0.563 | 0.476 | 0.287 | 0.333 | 2.714 |
| gpt-5.4-mini | b | 3 | ALL | 149 | 0.617 | 0.383 | 0.484 | 0.358 | 0.580 | 0.528 | 0.348 | 0.359 | 0.450 | 2.739 |
| mistral-large-4-0 | b | 3 | Amapiano | 66 | 0.667 | 0.333 | 0.348 | 0.322 | 0.483 | 0.405 | 0.265 | 0.318 | 0.364 | 2.682 |
| mistral-large-4-0 | b | 3 | Neoperreo | 34 | 0.529 | 0.471 | 0.333 | 0.152 | 0.287 | 0.308 | 0.194 | 0.154 | 0.235 | 2.722 |
| mistral-large-4-0 | b | 3 | Kyiv | 13 | 0.538 | 0.462 | 0.238 | 0.154 | 0.286 | 0.260 | 0.143 | 0.154 | 0.154 | 2.857 |
| mistral-large-4-0 | b | 3 | Asian Underground | 18 | 0.833 | 0.167 | 0.267 | 0.156 | 0.188 | 0.220 | 0.133 | 0.139 | 0.278 | 2.933 |
| mistral-large-4-0 | b | 3 | Mahraganat | 18 | 0.556 | 0.444 | 0.250 | 0.113 | 0.203 | 0.224 | 0.183 | 0.102 | 0.167 | 2.600 |
| mistral-large-4-0 | b | 3 | ALL | 149 | 0.631 | 0.369 | 0.314 | 0.223 | 0.354 | 0.333 | 0.213 | 0.219 | 0.282 | 2.734 |
| claude-sonnet-5.5 | a | 5 | Amapiano | 66 | 0.545 | 0.455 | 0.346 | 0.357 | 0.655 | 0.453 | 0.275 | 0.394 | 0.439 | 3.694 |
| claude-sonnet-5.5 | a | 5 | Neoperreo | 34 | 0.206 | 0.794 | 0.343 | 0.096 | 0.464 | 0.394 | 0.200 | 0.103 | 0.147 | 5 |
| claude-sonnet-5.5 | a | 5 | Kyiv | 13 | 0 | 1 |  | 0 |  |  |  | 0 | 0 |  |
| claude-sonnet-5.5 | a | 5 | Asian Underground | 18 | 0.722 | 0.278 | 0.317 | 0.239 | 0.331 | 0.324 | 0.195 | 0.278 | 0.500 | 4.385 |
| claude-sonnet-5.5 | a | 5 | Mahraganat | 18 | 0.222 | 0.778 | 0.542 | 0.163 | 0.733 | 0.623 | 0.492 | 0.176 | 0.222 | 4.250 |
| claude-sonnet-5.5 | a | 5 | ALL | 149 | 0.403 | 0.597 | 0.352 | 0.229 | 0.568 | 0.435 | 0.264 | 0.253 | 0.315 | 4.033 |
| gemini-3.8-flash | a | 5 | Amapiano | 66 | 0.970 | 0.030 | 0.452 | 0.741 | 0.765 | 0.568 | 0.419 | 0.823 | 0.909 | 4.578 |
| gemini-3.8-flash | a | 5 | Neoperreo | 34 | 0.735 | 0.265 | 0.378 | 0.407 | 0.554 | 0.449 | 0.245 | 0.443 | 0.588 | 4.280 |
| gemini-3.8-flash | a | 5 | Kyiv | 13 | 0.692 | 0.308 | 0.317 | 0.292 | 0.422 | 0.362 | 0.152 | 0.154 | 0.231 | 4.333 |
| gemini-3.8-flash | a | 5 | Asian Underground | 18 | 0.889 | 0.111 | 0.366 | 0.328 | 0.369 | 0.367 | 0.176 | 0.333 | 0.611 | 4.250 |
| gemini-3.8-flash | a | 5 | Mahraganat | 18 | 0.889 | 0.111 | 0.519 | 0.594 | 0.668 | 0.584 | 0.453 | 0.657 | 0.722 | 4.562 |
| gemini-3.8-flash | a | 5 | ALL | 149 | 0.872 | 0.128 | 0.426 | 0.558 | 0.640 | 0.511 | 0.341 | 0.599 | 0.718 | 4.462 |
| gpt-5.4-mini | a | 5 | Amapiano | 66 | 0.848 | 0.152 | 0.511 | 0.619 | 0.729 | 0.601 | 0.456 | 0.654 | 0.727 | 2.982 |
| gpt-5.4-mini | a | 5 | Neoperreo | 34 | 0.529 | 0.471 | 0.315 | 0.144 | 0.271 | 0.291 | 0.102 | 0.089 | 0.176 | 3.111 |
| gpt-5.4-mini | a | 5 | Kyiv | 13 | 0.077 | 0.923 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| gpt-5.4-mini | a | 5 | Asian Underground | 18 | 0.722 | 0.278 | 0.406 | 0.252 | 0.349 | 0.375 | 0.138 | 0.194 | 0.444 | 4.077 |
| gpt-5.4-mini | a | 5 | Mahraganat | 18 | 0.500 | 0.500 | 0.419 | 0.307 | 0.615 | 0.498 | 0.331 | 0.324 | 0.389 | 3.444 |
| gpt-5.4-mini | a | 5 | ALL | 149 | 0.651 | 0.349 | 0.447 | 0.374 | 0.575 | 0.503 | 0.331 | 0.373 | 0.463 | 3.175 |
| mistral-large-4-0 | a | 5 | Amapiano | 66 | 0.727 | 0.273 | 0.267 | 0.257 | 0.354 | 0.304 | 0.173 | 0.217 | 0.273 | 3.438 |
| mistral-large-4-0 | a | 5 | Neoperreo | 34 | 0.588 | 0.412 | 0.169 | 0.092 | 0.156 | 0.162 | 0.078 | 0.081 | 0.118 | 3.700 |
| mistral-large-4-0 | a | 5 | Kyiv | 13 | 0.385 | 0.615 | 0.200 | 0.019 | 0.050 | 0.080 | 0 | 0 | 0 | 2.400 |
| mistral-large-4-0 | a | 5 | Asian Underground | 18 | 0.889 | 0.111 | 0.141 | 0.144 | 0.162 | 0.151 | 0.050 | 0.111 | 0.167 | 4.125 |
| mistral-large-4-0 | a | 5 | Mahraganat | 18 | 0.611 | 0.389 | 0.214 | 0.196 | 0.321 | 0.257 | 0.112 | 0.139 | 0.167 | 3.455 |
| mistral-large-4-0 | a | 5 | ALL | 149 | 0.671 | 0.329 | 0.218 | 0.178 | 0.265 | 0.239 | 0.119 | 0.145 | 0.188 | 3.550 |
| claude-sonnet-5.5 | b | 5 | Amapiano | 66 | 0.530 | 0.470 | 0.375 | 0.368 | 0.693 | 0.487 | 0.308 | 0.407 | 0.439 | 3.857 |
| claude-sonnet-5.5 | b | 5 | Neoperreo | 34 | 0.382 | 0.618 | 0.342 | 0.191 | 0.500 | 0.406 | 0.212 | 0.199 | 0.294 | 4.538 |
| claude-sonnet-5.5 | b | 5 | Kyiv | 13 | 0 | 1 |  | 0 |  |  |  | 0 | 0 |  |
| claude-sonnet-5.5 | b | 5 | Asian Underground | 18 | 0.667 | 0.333 | 0.329 | 0.253 | 0.379 | 0.352 | 0.183 | 0.278 | 0.500 | 4.667 |
| claude-sonnet-5.5 | b | 5 | Mahraganat | 18 | 0.278 | 0.722 | 0.477 | 0.174 | 0.627 | 0.541 | 0.437 | 0.194 | 0.222 | 3.800 |
| claude-sonnet-5.5 | b | 5 | ALL | 149 | 0.436 | 0.564 | 0.368 | 0.258 | 0.592 | 0.454 | 0.276 | 0.282 | 0.349 | 4.138 |
| gemini-3.8-flash | b | 5 | Amapiano | 66 | 0.970 | 0.030 | 0.449 | 0.734 | 0.757 | 0.564 | 0.415 | 0.801 | 0.894 | 4.375 |
| gemini-3.8-flash | b | 5 | Neoperreo | 34 | 0.706 | 0.294 | 0.435 | 0.439 | 0.622 | 0.512 | 0.244 | 0.425 | 0.588 | 4.542 |
| gemini-3.8-flash | b | 5 | Kyiv | 13 | 0.615 | 0.385 | 0.294 | 0.235 | 0.381 | 0.332 | 0.165 | 0.205 | 0.231 | 4.500 |
| gemini-3.8-flash | b | 5 | Asian Underground | 18 | 0.889 | 0.111 | 0.359 | 0.405 | 0.455 | 0.402 | 0.212 | 0.444 | 0.667 | 4.812 |
| gemini-3.8-flash | b | 5 | Mahraganat | 18 | 0.833 | 0.167 | 0.551 | 0.610 | 0.732 | 0.629 | 0.471 | 0.676 | 0.778 | 4.533 |
| gemini-3.8-flash | b | 5 | ALL | 149 | 0.852 | 0.148 | 0.437 | 0.568 | 0.667 | 0.528 | 0.348 | 0.605 | 0.725 | 4.488 |
| gpt-5.4-mini | b | 5 | Amapiano | 66 | 0.788 | 0.212 | 0.477 | 0.581 | 0.738 | 0.579 | 0.394 | 0.588 | 0.667 | 3.135 |
| gpt-5.4-mini | b | 5 | Neoperreo | 34 | 0.529 | 0.471 | 0.371 | 0.226 | 0.428 | 0.398 | 0.162 | 0.184 | 0.294 | 3.722 |
| gpt-5.4-mini | b | 5 | Kyiv | 13 | 0.077 | 0.923 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| gpt-5.4-mini | b | 5 | Asian Underground | 18 | 0.778 | 0.222 | 0.362 | 0.338 | 0.435 | 0.395 | 0.149 | 0.264 | 0.500 | 4.071 |
| gpt-5.4-mini | b | 5 | Mahraganat | 18 | 0.389 | 0.611 | 0.536 | 0.256 | 0.657 | 0.590 | 0.452 | 0.287 | 0.333 | 2.857 |
| gpt-5.4-mini | b | 5 | ALL | 149 | 0.617 | 0.383 | 0.438 | 0.381 | 0.617 | 0.512 | 0.312 | 0.369 | 0.463 | 3.348 |
| mistral-large-4-0 | b | 5 | Amapiano | 66 | 0.667 | 0.333 | 0.333 | 0.340 | 0.510 | 0.403 | 0.236 | 0.323 | 0.364 | 3.295 |
| mistral-large-4-0 | b | 5 | Neoperreo | 34 | 0.529 | 0.471 | 0.292 | 0.172 | 0.324 | 0.307 | 0.175 | 0.176 | 0.265 | 3.556 |
| mistral-large-4-0 | b | 5 | Kyiv | 13 | 0.538 | 0.462 | 0.267 | 0.173 | 0.321 | 0.291 | 0.143 | 0.154 | 0.154 | 3.143 |
| mistral-large-4-0 | b | 5 | Asian Underground | 18 | 0.833 | 0.167 | 0.230 | 0.195 | 0.234 | 0.232 | 0.111 | 0.167 | 0.278 | 4.400 |
| mistral-large-4-0 | b | 5 | Mahraganat | 18 | 0.556 | 0.444 | 0.232 | 0.124 | 0.223 | 0.227 | 0.140 | 0.102 | 0.167 | 3.200 |
| mistral-large-4-0 | b | 5 | ALL | 149 | 0.631 | 0.369 | 0.293 | 0.243 | 0.386 | 0.333 | 0.187 | 0.229 | 0.289 | 3.500 |


## T13. E4 consistent comparison, overall with bootstrap CIs

| model | mode | K | coverage | coverage_ci | precision | precision_ci | recall_all | recall_all_ci |
|---|---|---|---|---|---|---|---|---|
| claude-sonnet-5.5 | a | 1 | 0.403 | [0.329, 0.483] | 0.767 | [0.657, 0.864] | 0.166 | [0.117, 0.216] |
| claude-sonnet-5.5 | a | 3 | 0.403 | [0.322, 0.483] | 0.433 | [0.369, 0.503] | 0.220 | [0.165, 0.278] |
| claude-sonnet-5.5 | a | 5 | 0.403 | [0.322, 0.483] | 0.352 | [0.299, 0.410] | 0.229 | [0.171, 0.288] |
| claude-sonnet-5.5 | b | 1 | 0.436 | [0.356, 0.517] | 0.815 | [0.717, 0.906] | 0.190 | [0.143, 0.241] |
| claude-sonnet-5.5 | b | 3 | 0.436 | [0.356, 0.517] | 0.454 | [0.392, 0.524] | 0.242 | [0.188, 0.300] |
| claude-sonnet-5.5 | b | 5 | 0.436 | [0.362, 0.517] | 0.368 | [0.317, 0.421] | 0.258 | [0.203, 0.316] |
| gemini-3.8-flash | a | 1 | 0.872 | [0.819, 0.919] | 0.731 | [0.654, 0.806] | 0.402 | [0.333, 0.464] |
| gemini-3.8-flash | a | 3 | 0.872 | [0.819, 0.926] | 0.533 | [0.479, 0.587] | 0.507 | [0.445, 0.571] |
| gemini-3.8-flash | a | 5 | 0.872 | [0.819, 0.919] | 0.426 | [0.385, 0.468] | 0.558 | [0.497, 0.624] |
| gemini-3.8-flash | b | 1 | 0.852 | [0.792, 0.906] | 0.748 | [0.672, 0.829] | 0.399 | [0.333, 0.468] |
| gemini-3.8-flash | b | 3 | 0.852 | [0.792, 0.906] | 0.562 | [0.508, 0.609] | 0.510 | [0.446, 0.570] |
| gemini-3.8-flash | b | 5 | 0.852 | [0.799, 0.906] | 0.437 | [0.397, 0.480] | 0.568 | [0.503, 0.634] |
| gpt-5.4-mini | a | 1 | 0.651 | [0.570, 0.725] | 0.722 | [0.639, 0.812] | 0.286 | [0.227, 0.349] |
| gpt-5.4-mini | a | 3 | 0.651 | [0.570, 0.718] | 0.483 | [0.422, 0.542] | 0.360 | [0.296, 0.428] |
| gpt-5.4-mini | a | 5 | 0.651 | [0.577, 0.725] | 0.447 | [0.390, 0.504] | 0.374 | [0.306, 0.444] |
| gpt-5.4-mini | b | 1 | 0.617 | [0.537, 0.691] | 0.728 | [0.628, 0.818] | 0.271 | [0.212, 0.330] |
| gpt-5.4-mini | b | 3 | 0.617 | [0.544, 0.691] | 0.484 | [0.423, 0.545] | 0.358 | [0.296, 0.427] |
| gpt-5.4-mini | b | 5 | 0.617 | [0.544, 0.698] | 0.438 | [0.387, 0.496] | 0.381 | [0.319, 0.453] |
| mistral-large-4-0 | a | 1 | 0.671 | [0.597, 0.745] | 0.280 | [0.194, 0.373] | 0.098 | [0.061, 0.140] |
| mistral-large-4-0 | a | 3 | 0.671 | [0.597, 0.745] | 0.247 | [0.185, 0.308] | 0.169 | [0.119, 0.221] |
| mistral-large-4-0 | a | 5 | 0.671 | [0.597, 0.745] | 0.218 | [0.161, 0.281] | 0.178 | [0.127, 0.232] |
| mistral-large-4-0 | b | 1 | 0.631 | [0.550, 0.711] | 0.457 | [0.366, 0.556] | 0.153 | [0.108, 0.203] |
| mistral-large-4-0 | b | 3 | 0.631 | [0.550, 0.711] | 0.314 | [0.249, 0.384] | 0.223 | [0.167, 0.282] |
| mistral-large-4-0 | b | 5 | 0.631 | [0.550, 0.711] | 0.293 | [0.232, 0.358] | 0.243 | [0.185, 0.307] |


## T14. E4(c) retrieval

| case | results | artists | distinct_urls | distinct_domains | mean_content_chars |
|---|---|---|---|---|---|
| Amapiano | 1083 | 68 | 970 | 263 | 1153.391 |
| Asian Underground | 475 | 30 | 384 | 152 | 1145.029 |
| Kyiv | 543 | 34 | 442 | 214 | 1042.847 |
| Mahraganat | 304 | 19 | 263 | 118 | 1097.273 |
| Neoperreo | 574 | 36 | 494 | 208 | 1154.484 |
| dev | 320 | 20 | 272 | 124 | 1225.309 |

Most frequent domains (all retrieved results):

| domain | results |
|---|---|
| music.apple.com | 217 |
| en.wikipedia.org | 169 |
| beatport.com | 142 |
| open.spotify.com | 138 |
| allmusic.com | 107 |
| qobuz.com | 103 |
| soundcloud.com | 63 |
| dubdigger.com | 41 |
| discogs.com | 35 |
| beatstats.com | 28 |
| deezer.com | 27 |
| musicinafrica.net | 27 |
| exa.ai | 26 |
| mixmag.net | 25 |
| volt.fm | 25 |
| theyanos.co.za | 25 |
| bbc.co.uk | 23 |
| musicbrainz.org | 23 |
| ra.co | 23 |
| boomkat.com | 22 |
| djmag.com | 22 |
| es.wikipedia.org | 20 |
| news24.com | 19 |
| zatunes.co.za | 18 |
| thejournalistdj.com | 18 |


## T15. E4(c) evidence and separation from the gold-B evidence

| case | artists | passages | name_found_share | flagged_passages | artists_with_flag | dropped_exact_gold_urls |
|---|---|---|---|---|---|---|
| Amapiano | 68 | 408 | 0.941 | 32 | 29 | 26 |
| Asian Underground | 30 | 180 | 0.850 | 10 | 10 | 13 |
| Kyiv | 34 | 204 | 0.956 | 8 | 7 | 2 |
| Mahraganat | 19 | 114 | 0.947 | 1 | 1 | 5 |
| Neoperreo | 36 | 216 | 0.926 | 14 | 13 | 11 |
| dev | 20 | 120 | 0.917 | 0 | 0 | 0 |

| decision | n |
|---|---|
| dropped: exact gold-A evidence URL | 57 |
| kept, flagged: same domain as gold evidence | 51 |
| kept, flagged: text overlap >= 0.5 | 14 |


## T16. Modes a / b / c on the same artists (K = 3)

**all common artists**

| model | mode | case | n | coverage | precision | recall_all | recall_answered | f1_answered | any_k_relevant |
|---|---|---|---|---|---|---|---|---|---|
| claude-sonnet-5.5 | a | Amapiano | 66 | 0.545 | 0.417 | 0.349 | 0.641 | 0.505 | 0.439 |
| claude-sonnet-5.5 | a | Neoperreo | 34 | 0.206 | 0.381 | 0.078 | 0.381 | 0.381 | 0.147 |
| claude-sonnet-5.5 | a | Kyiv | 13 | 0 |  | 0 |  |  | 0 |
| claude-sonnet-5.5 | a | Asian Underground | 18 | 0.722 | 0.436 | 0.228 | 0.315 | 0.366 | 0.500 |
| claude-sonnet-5.5 | a | Mahraganat | 18 | 0.222 | 0.667 | 0.163 | 0.733 | 0.698 | 0.222 |
| claude-sonnet-5.5 | a | ALL | 149 | 0.403 | 0.433 | 0.220 | 0.546 | 0.483 | 0.315 |
| claude-sonnet-5.5 | b | Amapiano | 66 | 0.530 | 0.452 | 0.355 | 0.669 | 0.540 | 0.439 |
| claude-sonnet-5.5 | b | Neoperreo | 34 | 0.382 | 0.462 | 0.174 | 0.455 | 0.458 | 0.294 |
| claude-sonnet-5.5 | b | Kyiv | 13 | 0 |  | 0 |  |  | 0 |
| claude-sonnet-5.5 | b | Asian Underground | 18 | 0.667 | 0.444 | 0.223 | 0.335 | 0.382 | 0.444 |
| claude-sonnet-5.5 | b | Mahraganat | 18 | 0.278 | 0.467 | 0.152 | 0.547 | 0.504 | 0.222 |
| claude-sonnet-5.5 | b | ALL | 149 | 0.436 | 0.454 | 0.242 | 0.555 | 0.499 | 0.342 |
| claude-sonnet-5.5 | c | Amapiano | 66 | 1 | 0.439 | 0.798 | 0.798 | 0.567 | 0.909 |
| claude-sonnet-5.5 | c | Neoperreo | 34 | 1 | 0.441 | 0.449 | 0.449 | 0.445 | 0.559 |
| claude-sonnet-5.5 | c | Kyiv | 13 | 1 | 0.231 | 0.324 | 0.324 | 0.270 | 0.154 |
| claude-sonnet-5.5 | c | Asian Underground | 18 | 1 | 0.426 | 0.396 | 0.396 | 0.411 | 0.667 |
| claude-sonnet-5.5 | c | Mahraganat | 18 | 0.944 | 0.510 | 0.518 | 0.548 | 0.528 | 0.722 |
| claude-sonnet-5.5 | c | ALL | 149 | 0.993 | 0.428 | 0.594 | 0.598 | 0.499 | 0.711 |
| gemini-3.8-flash | a | Amapiano | 66 | 0.970 | 0.604 | 0.703 | 0.724 | 0.659 | 0.879 |
| gemini-3.8-flash | a | Neoperreo | 34 | 0.735 | 0.420 | 0.341 | 0.463 | 0.441 | 0.559 |
| gemini-3.8-flash | a | Kyiv | 13 | 0.692 | 0.315 | 0.247 | 0.357 | 0.335 | 0.154 |
| gemini-3.8-flash | a | Asian Underground | 18 | 0.889 | 0.417 | 0.269 | 0.302 | 0.350 | 0.500 |
| gemini-3.8-flash | a | Mahraganat | 18 | 0.889 | 0.667 | 0.529 | 0.595 | 0.629 | 0.722 |
| gemini-3.8-flash | a | ALL | 149 | 0.872 | 0.533 | 0.507 | 0.581 | 0.556 | 0.678 |
| gemini-3.8-flash | b | Amapiano | 66 | 0.970 | 0.620 | 0.704 | 0.726 | 0.669 | 0.894 |
| gemini-3.8-flash | b | Neoperreo | 34 | 0.706 | 0.472 | 0.324 | 0.458 | 0.465 | 0.529 |
| gemini-3.8-flash | b | Kyiv | 13 | 0.615 | 0.333 | 0.209 | 0.340 | 0.336 | 0.231 |
| gemini-3.8-flash | b | Asian Underground | 18 | 0.889 | 0.438 | 0.324 | 0.365 | 0.398 | 0.556 |
| gemini-3.8-flash | b | Mahraganat | 18 | 0.833 | 0.711 | 0.553 | 0.663 | 0.686 | 0.778 |
| gemini-3.8-flash | b | ALL | 149 | 0.852 | 0.562 | 0.510 | 0.598 | 0.579 | 0.698 |
| gemini-3.8-flash | c | Amapiano | 66 | 1 | 0.556 | 0.779 | 0.779 | 0.648 | 0.909 |
| gemini-3.8-flash | c | Neoperreo | 34 | 1 | 0.412 | 0.413 | 0.413 | 0.412 | 0.588 |
| gemini-3.8-flash | c | Kyiv | 13 | 1 | 0.231 | 0.324 | 0.324 | 0.270 | 0.231 |
| gemini-3.8-flash | c | Asian Underground | 18 | 0.944 | 0.451 | 0.355 | 0.375 | 0.410 | 0.667 |
| gemini-3.8-flash | c | Mahraganat | 18 | 0.944 | 0.569 | 0.594 | 0.629 | 0.597 | 0.722 |
| gemini-3.8-flash | c | ALL | 149 | 0.987 | 0.483 | 0.582 | 0.590 | 0.531 | 0.725 |
| gpt-5.4-mini | a | Amapiano | 66 | 0.848 | 0.539 | 0.603 | 0.710 | 0.613 | 0.712 |
| gpt-5.4-mini | a | Neoperreo | 34 | 0.529 | 0.352 | 0.144 | 0.271 | 0.306 | 0.176 |
| gpt-5.4-mini | a | Kyiv | 13 | 0.077 | 0 | 0 | 0 | 0 | 0 |
| gpt-5.4-mini | a | Asian Underground | 18 | 0.722 | 0.487 | 0.213 | 0.295 | 0.367 | 0.444 |
| gpt-5.4-mini | a | Mahraganat | 18 | 0.500 | 0.444 | 0.289 | 0.578 | 0.502 | 0.389 |
| gpt-5.4-mini | a | ALL | 149 | 0.651 | 0.483 | 0.360 | 0.554 | 0.516 | 0.456 |
| gpt-5.4-mini | b | Amapiano | 66 | 0.788 | 0.516 | 0.568 | 0.721 | 0.601 | 0.667 |
| gpt-5.4-mini | b | Neoperreo | 34 | 0.529 | 0.444 | 0.212 | 0.400 | 0.421 | 0.265 |
| gpt-5.4-mini | b | Kyiv | 13 | 0.077 | 0 | 0 | 0 | 0 | 0 |
| gpt-5.4-mini | b | Asian Underground | 18 | 0.778 | 0.429 | 0.245 | 0.315 | 0.363 | 0.444 |
| gpt-5.4-mini | b | Mahraganat | 18 | 0.389 | 0.524 | 0.237 | 0.610 | 0.563 | 0.333 |
| gpt-5.4-mini | b | ALL | 149 | 0.617 | 0.484 | 0.358 | 0.580 | 0.528 | 0.450 |
| gpt-5.4-mini | c | Amapiano | 66 | 1 | 0.604 | 0.761 | 0.761 | 0.673 | 0.894 |
| gpt-5.4-mini | c | Neoperreo | 34 | 1 | 0.387 | 0.376 | 0.376 | 0.382 | 0.500 |
| gpt-5.4-mini | c | Kyiv | 13 | 1 | 0.179 | 0.251 | 0.251 | 0.209 | 0.077 |
| gpt-5.4-mini | c | Asian Underground | 18 | 1 | 0.370 | 0.299 | 0.299 | 0.331 | 0.500 |
| gpt-5.4-mini | c | Mahraganat | 18 | 1 | 0.537 | 0.534 | 0.534 | 0.536 | 0.667 |
| gpt-5.4-mini | c | ALL | 149 | 1 | 0.481 | 0.546 | 0.546 | 0.511 | 0.658 |
| mistral-large-4-0 | a | Amapiano | 66 | 0.727 | 0.306 | 0.250 | 0.343 | 0.323 | 0.273 |
| mistral-large-4-0 | a | Neoperreo | 34 | 0.588 | 0.183 | 0.084 | 0.143 | 0.161 | 0.118 |
| mistral-large-4-0 | a | Kyiv | 13 | 0.385 | 0.200 | 0.019 | 0.050 | 0.080 | 0 |
| mistral-large-4-0 | a | Asian Underground | 18 | 0.889 | 0.167 | 0.110 | 0.124 | 0.142 | 0.167 |
| mistral-large-4-0 | a | Mahraganat | 18 | 0.611 | 0.242 | 0.196 | 0.321 | 0.276 | 0.167 |
| mistral-large-4-0 | a | ALL | 149 | 0.671 | 0.247 | 0.169 | 0.251 | 0.249 | 0.188 |
| mistral-large-4-0 | b | Amapiano | 66 | 0.667 | 0.348 | 0.322 | 0.483 | 0.405 | 0.364 |
| mistral-large-4-0 | b | Neoperreo | 34 | 0.529 | 0.333 | 0.152 | 0.287 | 0.308 | 0.235 |
| mistral-large-4-0 | b | Kyiv | 13 | 0.538 | 0.238 | 0.154 | 0.286 | 0.260 | 0.154 |
| mistral-large-4-0 | b | Asian Underground | 18 | 0.833 | 0.267 | 0.156 | 0.188 | 0.220 | 0.278 |
| mistral-large-4-0 | b | Mahraganat | 18 | 0.556 | 0.250 | 0.113 | 0.203 | 0.224 | 0.167 |
| mistral-large-4-0 | b | ALL | 149 | 0.631 | 0.314 | 0.223 | 0.354 | 0.333 | 0.282 |
| mistral-large-4-0 | c | Amapiano | 66 | 1 | 0.634 | 0.790 | 0.790 | 0.703 | 0.894 |
| mistral-large-4-0 | c | Neoperreo | 34 | 0.971 | 0.384 | 0.371 | 0.382 | 0.383 | 0.441 |
| mistral-large-4-0 | c | Kyiv | 13 | 1 | 0.269 | 0.340 | 0.340 | 0.300 | 0.231 |
| mistral-large-4-0 | c | Asian Underground | 18 | 0.889 | 0.333 | 0.274 | 0.308 | 0.320 | 0.333 |
| mistral-large-4-0 | c | Mahraganat | 18 | 0.944 | 0.549 | 0.539 | 0.571 | 0.560 | 0.722 |
| mistral-large-4-0 | c | ALL | 149 | 0.973 | 0.501 | 0.562 | 0.578 | 0.537 | 0.644 |

**no flagged evidence**

| model | mode | case | n | coverage | precision | recall_all | recall_answered | f1_answered | any_k_relevant |
|---|---|---|---|---|---|---|---|---|---|
| claude-sonnet-5.5 | a | Amapiano | 37 | 0.541 | 0.392 | 0.374 | 0.692 | 0.500 | 0.459 |
| claude-sonnet-5.5 | a | Neoperreo | 21 | 0.095 | 0.333 | 0.048 | 0.500 | 0.400 | 0.048 |
| claude-sonnet-5.5 | a | Kyiv | 9 | 0 |  | 0 |  |  | 0 |
| claude-sonnet-5.5 | a | Asian Underground | 11 | 0.636 | 0.667 | 0.294 | 0.462 | 0.546 | 0.636 |
| claude-sonnet-5.5 | a | Mahraganat | 17 | 0.235 | 0.667 | 0.173 | 0.733 | 0.698 | 0.235 |
| claude-sonnet-5.5 | a | ALL | 95 | 0.347 | 0.480 | 0.221 | 0.636 | 0.547 | 0.305 |
| claude-sonnet-5.5 | b | Amapiano | 37 | 0.541 | 0.458 | 0.396 | 0.733 | 0.564 | 0.486 |
| claude-sonnet-5.5 | b | Neoperreo | 21 | 0.286 | 0.278 | 0.105 | 0.367 | 0.316 | 0.143 |
| claude-sonnet-5.5 | b | Kyiv | 9 | 0 |  | 0 |  |  | 0 |
| claude-sonnet-5.5 | b | Asian Underground | 11 | 0.636 | 0.524 | 0.241 | 0.379 | 0.440 | 0.545 |
| claude-sonnet-5.5 | b | Mahraganat | 17 | 0.294 | 0.467 | 0.161 | 0.547 | 0.504 | 0.235 |
| claude-sonnet-5.5 | b | ALL | 95 | 0.400 | 0.443 | 0.234 | 0.586 | 0.504 | 0.326 |
| claude-sonnet-5.5 | c | Amapiano | 37 | 1 | 0.423 | 0.806 | 0.806 | 0.555 | 0.919 |
| claude-sonnet-5.5 | c | Neoperreo | 21 | 1 | 0.365 | 0.415 | 0.415 | 0.388 | 0.429 |
| claude-sonnet-5.5 | c | Kyiv | 9 | 1 | 0.259 | 0.246 | 0.246 | 0.253 | 0.222 |
| claude-sonnet-5.5 | c | Asian Underground | 11 | 1 | 0.424 | 0.445 | 0.445 | 0.435 | 0.818 |
| claude-sonnet-5.5 | c | Mahraganat | 17 | 0.941 | 0.521 | 0.533 | 0.567 | 0.543 | 0.706 |
| claude-sonnet-5.5 | c | ALL | 95 | 0.989 | 0.411 | 0.576 | 0.582 | 0.482 | 0.695 |
| gemini-3.8-flash | a | Amapiano | 37 | 0.946 | 0.571 | 0.698 | 0.738 | 0.644 | 0.865 |
| gemini-3.8-flash | a | Neoperreo | 21 | 0.571 | 0.444 | 0.299 | 0.524 | 0.481 | 0.429 |
| gemini-3.8-flash | a | Kyiv | 9 | 0.667 | 0.389 | 0.246 | 0.369 | 0.379 | 0.222 |
| gemini-3.8-flash | a | Asian Underground | 11 | 0.818 | 0.481 | 0.289 | 0.354 | 0.408 | 0.545 |
| gemini-3.8-flash | a | Mahraganat | 17 | 0.882 | 0.667 | 0.545 | 0.618 | 0.641 | 0.706 |
| gemini-3.8-flash | a | ALL | 95 | 0.811 | 0.545 | 0.492 | 0.608 | 0.575 | 0.642 |
| gemini-3.8-flash | b | Amapiano | 37 | 0.946 | 0.610 | 0.689 | 0.729 | 0.664 | 0.865 |
| gemini-3.8-flash | b | Neoperreo | 21 | 0.619 | 0.436 | 0.271 | 0.437 | 0.437 | 0.429 |
| gemini-3.8-flash | b | Kyiv | 9 | 0.667 | 0.444 | 0.302 | 0.453 | 0.449 | 0.333 |
| gemini-3.8-flash | b | Asian Underground | 11 | 0.818 | 0.519 | 0.305 | 0.372 | 0.433 | 0.545 |
| gemini-3.8-flash | b | Mahraganat | 17 | 0.824 | 0.714 | 0.571 | 0.693 | 0.703 | 0.765 |
| gemini-3.8-flash | b | ALL | 95 | 0.811 | 0.576 | 0.494 | 0.610 | 0.592 | 0.663 |
| gemini-3.8-flash | c | Amapiano | 37 | 1 | 0.509 | 0.779 | 0.779 | 0.616 | 0.919 |
| gemini-3.8-flash | c | Neoperreo | 21 | 1 | 0.365 | 0.410 | 0.410 | 0.386 | 0.476 |
| gemini-3.8-flash | c | Kyiv | 9 | 1 | 0.259 | 0.246 | 0.246 | 0.253 | 0.333 |
| gemini-3.8-flash | c | Asian Underground | 11 | 0.909 | 0.467 | 0.377 | 0.415 | 0.439 | 0.727 |
| gemini-3.8-flash | c | Mahraganat | 17 | 0.941 | 0.562 | 0.600 | 0.637 | 0.598 | 0.706 |
| gemini-3.8-flash | c | ALL | 95 | 0.979 | 0.457 | 0.568 | 0.581 | 0.511 | 0.705 |
| gpt-5.4-mini | a | Amapiano | 37 | 0.811 | 0.556 | 0.626 | 0.772 | 0.646 | 0.703 |
| gpt-5.4-mini | a | Neoperreo | 21 | 0.476 | 0.267 | 0.107 | 0.225 | 0.244 | 0.143 |
| gpt-5.4-mini | a | Kyiv | 9 | 0.111 | 0 | 0 | 0 | 0 | 0 |
| gpt-5.4-mini | a | Asian Underground | 11 | 0.636 | 0.524 | 0.214 | 0.336 | 0.409 | 0.455 |
| gpt-5.4-mini | a | Mahraganat | 17 | 0.529 | 0.444 | 0.306 | 0.578 | 0.502 | 0.412 |
| gpt-5.4-mini | a | ALL | 95 | 0.600 | 0.474 | 0.347 | 0.578 | 0.521 | 0.432 |
| gpt-5.4-mini | b | Amapiano | 37 | 0.784 | 0.534 | 0.613 | 0.782 | 0.635 | 0.703 |
| gpt-5.4-mini | b | Neoperreo | 21 | 0.476 | 0.333 | 0.148 | 0.312 | 0.322 | 0.143 |
| gpt-5.4-mini | b | Kyiv | 9 | 0.111 | 0 | 0 | 0 | 0 | 0 |
| gpt-5.4-mini | b | Asian Underground | 11 | 0.636 | 0.619 | 0.282 | 0.443 | 0.516 | 0.545 |
| gpt-5.4-mini | b | Mahraganat | 17 | 0.412 | 0.524 | 0.251 | 0.610 | 0.563 | 0.353 |
| gpt-5.4-mini | b | ALL | 95 | 0.568 | 0.497 | 0.349 | 0.614 | 0.549 | 0.432 |
| gpt-5.4-mini | c | Amapiano | 37 | 1 | 0.590 | 0.775 | 0.775 | 0.670 | 0.892 |
| gpt-5.4-mini | c | Neoperreo | 21 | 1 | 0.341 | 0.370 | 0.370 | 0.355 | 0.429 |
| gpt-5.4-mini | c | Kyiv | 9 | 1 | 0.185 | 0.141 | 0.141 | 0.160 | 0.111 |
| gpt-5.4-mini | c | Asian Underground | 11 | 1 | 0.394 | 0.355 | 0.355 | 0.373 | 0.545 |
| gpt-5.4-mini | c | Mahraganat | 17 | 1 | 0.549 | 0.551 | 0.551 | 0.550 | 0.706 |
| gpt-5.4-mini | c | ALL | 95 | 1 | 0.467 | 0.536 | 0.536 | 0.499 | 0.642 |
| mistral-large-4-0 | a | Amapiano | 37 | 0.730 | 0.241 | 0.234 | 0.321 | 0.275 | 0.243 |
| mistral-large-4-0 | a | Neoperreo | 21 | 0.619 | 0.103 | 0.060 | 0.096 | 0.099 | 0.048 |
| mistral-large-4-0 | a | Kyiv | 9 | 0.444 | 0 | 0 | 0 | 0 | 0 |
| mistral-large-4-0 | a | Asian Underground | 11 | 0.909 | 0.233 | 0.150 | 0.165 | 0.193 | 0.273 |
| mistral-large-4-0 | a | Mahraganat | 17 | 0.588 | 0.267 | 0.208 | 0.353 | 0.304 | 0.176 |
| mistral-large-4-0 | a | ALL | 95 | 0.674 | 0.201 | 0.159 | 0.236 | 0.217 | 0.168 |
| mistral-large-4-0 | b | Amapiano | 37 | 0.622 | 0.341 | 0.329 | 0.529 | 0.414 | 0.351 |
| mistral-large-4-0 | b | Neoperreo | 21 | 0.476 | 0.233 | 0.105 | 0.220 | 0.226 | 0.143 |
| mistral-large-4-0 | b | Kyiv | 9 | 0.444 | 0.417 | 0.222 | 0.500 | 0.455 | 0.222 |
| mistral-large-4-0 | b | Asian Underground | 11 | 0.727 | 0.375 | 0.195 | 0.269 | 0.313 | 0.364 |
| mistral-large-4-0 | b | Mahraganat | 17 | 0.588 | 0.250 | 0.120 | 0.203 | 0.224 | 0.176 |
| mistral-large-4-0 | b | ALL | 95 | 0.579 | 0.315 | 0.216 | 0.374 | 0.342 | 0.263 |
| mistral-large-4-0 | c | Amapiano | 37 | 1 | 0.613 | 0.779 | 0.779 | 0.686 | 0.892 |
| mistral-large-4-0 | c | Neoperreo | 21 | 0.952 | 0.367 | 0.370 | 0.388 | 0.377 | 0.333 |
| mistral-large-4-0 | c | Kyiv | 9 | 1 | 0.296 | 0.269 | 0.269 | 0.282 | 0.333 |
| mistral-large-4-0 | c | Asian Underground | 11 | 0.909 | 0.333 | 0.309 | 0.340 | 0.337 | 0.364 |
| mistral-large-4-0 | c | Mahraganat | 17 | 0.941 | 0.542 | 0.541 | 0.575 | 0.558 | 0.706 |
| mistral-large-4-0 | c | ALL | 95 | 0.968 | 0.486 | 0.543 | 0.561 | 0.521 | 0.621 |


## T17. Modes a / b / c overall, all K, with bootstrap CIs

| subset | model | mode | K | n | coverage | coverage_ci | precision | precision_ci | recall_all | recall_all_ci | any_k_relevant | any_k_relevant_ci |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all common artists | claude-sonnet-5.5 | a | 1 | 149 | 0.403 | [0.322, 0.483] | 0.767 | [0.657, 0.864] | 0.166 | [0.119, 0.213] | 0.295 | [0.228, 0.369] |
| all common artists | claude-sonnet-5.5 | b | 1 | 149 | 0.436 | [0.356, 0.510] | 0.815 | [0.717, 0.900] | 0.190 | [0.141, 0.244] | 0.342 | [0.268, 0.416] |
| all common artists | claude-sonnet-5.5 | c | 1 | 149 | 0.993 | [0.980, 1.000] | 0.689 | [0.605, 0.769] | 0.439 | [0.379, 0.506] | 0.644 | [0.570, 0.718] |
| all common artists | gemini-3.8-flash | a | 1 | 149 | 0.872 | [0.819, 0.926] | 0.731 | [0.659, 0.803] | 0.402 | [0.333, 0.467] | 0.617 | [0.537, 0.691] |
| all common artists | gemini-3.8-flash | b | 1 | 149 | 0.852 | [0.792, 0.906] | 0.748 | [0.667, 0.823] | 0.399 | [0.337, 0.466] | 0.617 | [0.543, 0.698] |
| all common artists | gemini-3.8-flash | c | 1 | 149 | 0.987 | [0.966, 1.000] | 0.660 | [0.584, 0.732] | 0.417 | [0.360, 0.482] | 0.638 | [0.564, 0.711] |
| all common artists | gpt-5.4-mini | a | 1 | 149 | 0.651 | [0.577, 0.725] | 0.722 | [0.628, 0.802] | 0.286 | [0.227, 0.350] | 0.416 | [0.336, 0.497] |
| all common artists | gpt-5.4-mini | b | 1 | 149 | 0.617 | [0.537, 0.691] | 0.728 | [0.625, 0.814] | 0.271 | [0.211, 0.338] | 0.430 | [0.356, 0.504] |
| all common artists | gpt-5.4-mini | c | 1 | 149 | 1 | [1.000, 1.000] | 0.644 | [0.564, 0.718] | 0.426 | [0.359, 0.486] | 0.611 | [0.537, 0.685] |
| all common artists | mistral-large-4-0 | a | 1 | 149 | 0.671 | [0.597, 0.752] | 0.280 | [0.200, 0.371] | 0.098 | [0.061, 0.138] | 0.161 | [0.101, 0.221] |
| all common artists | mistral-large-4-0 | b | 1 | 149 | 0.631 | [0.550, 0.705] | 0.457 | [0.356, 0.556] | 0.153 | [0.104, 0.200] | 0.255 | [0.188, 0.329] |
| all common artists | mistral-large-4-0 | c | 1 | 149 | 0.973 | [0.940, 0.993] | 0.579 | [0.497, 0.655] | 0.386 | [0.322, 0.452] | 0.537 | [0.456, 0.618] |
| all common artists | claude-sonnet-5.5 | a | 3 | 149 | 0.403 | [0.329, 0.483] | 0.433 | [0.367, 0.503] | 0.220 | [0.171, 0.277] | 0.315 | [0.248, 0.389] |
| all common artists | claude-sonnet-5.5 | b | 3 | 149 | 0.436 | [0.362, 0.517] | 0.454 | [0.389, 0.514] | 0.242 | [0.188, 0.298] | 0.342 | [0.268, 0.416] |
| all common artists | claude-sonnet-5.5 | c | 3 | 149 | 0.993 | [0.980, 1.000] | 0.428 | [0.385, 0.470] | 0.594 | [0.535, 0.650] | 0.711 | [0.644, 0.785] |
| all common artists | gemini-3.8-flash | a | 3 | 149 | 0.872 | [0.819, 0.926] | 0.533 | [0.480, 0.584] | 0.507 | [0.447, 0.570] | 0.678 | [0.604, 0.752] |
| all common artists | gemini-3.8-flash | b | 3 | 149 | 0.852 | [0.792, 0.906] | 0.562 | [0.509, 0.610] | 0.510 | [0.448, 0.574] | 0.698 | [0.624, 0.779] |
| all common artists | gemini-3.8-flash | c | 3 | 149 | 0.987 | [0.966, 1.000] | 0.483 | [0.434, 0.534] | 0.582 | [0.519, 0.648] | 0.725 | [0.658, 0.792] |
| all common artists | gpt-5.4-mini | a | 3 | 149 | 0.651 | [0.577, 0.732] | 0.483 | [0.423, 0.544] | 0.360 | [0.297, 0.426] | 0.456 | [0.376, 0.537] |
| all common artists | gpt-5.4-mini | b | 3 | 149 | 0.617 | [0.537, 0.698] | 0.484 | [0.420, 0.546] | 0.358 | [0.288, 0.420] | 0.450 | [0.376, 0.530] |
| all common artists | gpt-5.4-mini | c | 3 | 149 | 1 | [1.000, 1.000] | 0.481 | [0.428, 0.536] | 0.546 | [0.482, 0.610] | 0.658 | [0.584, 0.732] |
| all common artists | mistral-large-4-0 | a | 3 | 149 | 0.671 | [0.604, 0.745] | 0.247 | [0.186, 0.310] | 0.169 | [0.119, 0.222] | 0.188 | [0.128, 0.255] |
| all common artists | mistral-large-4-0 | b | 3 | 149 | 0.631 | [0.544, 0.705] | 0.314 | [0.248, 0.380] | 0.223 | [0.170, 0.279] | 0.282 | [0.208, 0.356] |
| all common artists | mistral-large-4-0 | c | 3 | 149 | 0.973 | [0.946, 0.993] | 0.501 | [0.449, 0.553] | 0.562 | [0.498, 0.627] | 0.644 | [0.570, 0.711] |
| all common artists | claude-sonnet-5.5 | a | 5 | 149 | 0.403 | [0.329, 0.477] | 0.352 | [0.295, 0.411] | 0.229 | [0.176, 0.291] | 0.315 | [0.242, 0.389] |
| all common artists | claude-sonnet-5.5 | b | 5 | 149 | 0.436 | [0.362, 0.510] | 0.368 | [0.318, 0.420] | 0.258 | [0.198, 0.323] | 0.349 | [0.282, 0.430] |
| all common artists | claude-sonnet-5.5 | c | 5 | 149 | 0.993 | [0.980, 1.000] | 0.345 | [0.312, 0.379] | 0.663 | [0.603, 0.723] | 0.779 | [0.711, 0.839] |
| all common artists | gemini-3.8-flash | a | 5 | 149 | 0.872 | [0.819, 0.926] | 0.426 | [0.386, 0.466] | 0.558 | [0.495, 0.622] | 0.718 | [0.644, 0.785] |
| all common artists | gemini-3.8-flash | b | 5 | 149 | 0.852 | [0.799, 0.906] | 0.437 | [0.393, 0.479] | 0.568 | [0.504, 0.632] | 0.725 | [0.651, 0.799] |
| all common artists | gemini-3.8-flash | c | 5 | 149 | 0.987 | [0.966, 1.000] | 0.426 | [0.383, 0.469] | 0.642 | [0.581, 0.699] | 0.752 | [0.671, 0.819] |
| all common artists | gpt-5.4-mini | a | 5 | 149 | 0.651 | [0.577, 0.725] | 0.447 | [0.391, 0.503] | 0.374 | [0.312, 0.444] | 0.463 | [0.383, 0.544] |
| all common artists | gpt-5.4-mini | b | 5 | 149 | 0.617 | [0.543, 0.691] | 0.438 | [0.384, 0.495] | 0.381 | [0.313, 0.449] | 0.463 | [0.383, 0.544] |
| all common artists | gpt-5.4-mini | c | 5 | 149 | 1 | [1.000, 1.000] | 0.416 | [0.368, 0.465] | 0.595 | [0.527, 0.659] | 0.691 | [0.611, 0.765] |
| all common artists | mistral-large-4-0 | a | 5 | 149 | 0.671 | [0.591, 0.745] | 0.218 | [0.161, 0.277] | 0.178 | [0.128, 0.234] | 0.188 | [0.128, 0.248] |
| all common artists | mistral-large-4-0 | b | 5 | 149 | 0.631 | [0.550, 0.705] | 0.293 | [0.236, 0.360] | 0.243 | [0.186, 0.305] | 0.289 | [0.221, 0.362] |
| all common artists | mistral-large-4-0 | c | 5 | 149 | 0.973 | [0.946, 0.993] | 0.445 | [0.395, 0.490] | 0.627 | [0.567, 0.693] | 0.705 | [0.624, 0.779] |
| no flagged evidence | claude-sonnet-5.5 | a | 1 | 95 | 0.347 | [0.253, 0.442] | 0.879 | [0.750, 0.972] | 0.181 | [0.121, 0.253] | 0.305 | [0.221, 0.400] |
| no flagged evidence | claude-sonnet-5.5 | b | 1 | 95 | 0.400 | [0.305, 0.495] | 0.842 | [0.719, 0.946] | 0.194 | [0.136, 0.263] | 0.326 | [0.232, 0.421] |
| no flagged evidence | claude-sonnet-5.5 | c | 1 | 95 | 0.989 | [0.968, 1.000] | 0.660 | [0.564, 0.758] | 0.438 | [0.356, 0.517] | 0.621 | [0.526, 0.716] |
| no flagged evidence | gemini-3.8-flash | a | 1 | 95 | 0.811 | [0.726, 0.884] | 0.727 | [0.620, 0.819] | 0.371 | [0.295, 0.454] | 0.579 | [0.474, 0.684] |
| no flagged evidence | gemini-3.8-flash | b | 1 | 95 | 0.811 | [0.726, 0.884] | 0.753 | [0.646, 0.848] | 0.385 | [0.308, 0.466] | 0.589 | [0.484, 0.684] |
| no flagged evidence | gemini-3.8-flash | c | 1 | 95 | 0.979 | [0.947, 1.000] | 0.645 | [0.543, 0.734] | 0.418 | [0.332, 0.498] | 0.611 | [0.516, 0.705] |
| no flagged evidence | gpt-5.4-mini | a | 1 | 95 | 0.600 | [0.505, 0.705] | 0.702 | [0.589, 0.814] | 0.271 | [0.201, 0.349] | 0.389 | [0.284, 0.484] |
| no flagged evidence | gpt-5.4-mini | b | 1 | 95 | 0.568 | [0.463, 0.674] | 0.741 | [0.627, 0.849] | 0.256 | [0.180, 0.332] | 0.400 | [0.305, 0.495] |
| no flagged evidence | gpt-5.4-mini | c | 1 | 95 | 1 | [1.000, 1.000] | 0.642 | [0.547, 0.737] | 0.439 | [0.351, 0.521] | 0.600 | [0.505, 0.695] |
| no flagged evidence | mistral-large-4-0 | a | 1 | 95 | 0.674 | [0.579, 0.768] | 0.234 | [0.127, 0.338] | 0.091 | [0.046, 0.146] | 0.137 | [0.074, 0.200] |
| no flagged evidence | mistral-large-4-0 | b | 1 | 95 | 0.579 | [0.484, 0.684] | 0.436 | [0.308, 0.557] | 0.136 | [0.080, 0.194] | 0.232 | [0.147, 0.316] |
| no flagged evidence | mistral-large-4-0 | c | 1 | 95 | 0.968 | [0.926, 1.000] | 0.587 | [0.484, 0.677] | 0.407 | [0.319, 0.494] | 0.537 | [0.432, 0.632] |
| no flagged evidence | claude-sonnet-5.5 | a | 3 | 95 | 0.347 | [0.253, 0.442] | 0.480 | [0.401, 0.563] | 0.221 | [0.151, 0.296] | 0.305 | [0.211, 0.400] |
| no flagged evidence | claude-sonnet-5.5 | b | 3 | 95 | 0.400 | [0.295, 0.495] | 0.443 | [0.362, 0.528] | 0.234 | [0.157, 0.307] | 0.326 | [0.242, 0.432] |
| no flagged evidence | claude-sonnet-5.5 | c | 3 | 95 | 0.989 | [0.968, 1.000] | 0.411 | [0.358, 0.467] | 0.576 | [0.493, 0.659] | 0.695 | [0.611, 0.789] |
| no flagged evidence | gemini-3.8-flash | a | 3 | 95 | 0.811 | [0.726, 0.884] | 0.545 | [0.474, 0.614] | 0.492 | [0.410, 0.574] | 0.642 | [0.537, 0.747] |
| no flagged evidence | gemini-3.8-flash | b | 3 | 95 | 0.811 | [0.726, 0.884] | 0.576 | [0.506, 0.642] | 0.494 | [0.412, 0.577] | 0.663 | [0.568, 0.758] |
| no flagged evidence | gemini-3.8-flash | c | 3 | 95 | 0.979 | [0.947, 1.000] | 0.457 | [0.400, 0.514] | 0.568 | [0.498, 0.644] | 0.705 | [0.611, 0.789] |
| no flagged evidence | gpt-5.4-mini | a | 3 | 95 | 0.600 | [0.495, 0.695] | 0.474 | [0.388, 0.562] | 0.347 | [0.265, 0.433] | 0.432 | [0.337, 0.537] |
| no flagged evidence | gpt-5.4-mini | b | 3 | 95 | 0.568 | [0.463, 0.663] | 0.497 | [0.413, 0.575] | 0.349 | [0.264, 0.434] | 0.432 | [0.337, 0.526] |
| no flagged evidence | gpt-5.4-mini | c | 3 | 95 | 1 | [1.000, 1.000] | 0.467 | [0.400, 0.533] | 0.536 | [0.452, 0.618] | 0.642 | [0.547, 0.737] |
| no flagged evidence | mistral-large-4-0 | a | 3 | 95 | 0.674 | [0.579, 0.768] | 0.201 | [0.131, 0.273] | 0.159 | [0.097, 0.228] | 0.168 | [0.095, 0.253] |
| no flagged evidence | mistral-large-4-0 | b | 3 | 95 | 0.579 | [0.484, 0.674] | 0.315 | [0.216, 0.404] | 0.216 | [0.144, 0.293] | 0.263 | [0.179, 0.347] |
| no flagged evidence | mistral-large-4-0 | c | 3 | 95 | 0.968 | [0.926, 1.000] | 0.486 | [0.423, 0.549] | 0.543 | [0.470, 0.625] | 0.621 | [0.516, 0.705] |
| no flagged evidence | claude-sonnet-5.5 | a | 5 | 95 | 0.347 | [0.242, 0.453] | 0.375 | [0.311, 0.443] | 0.223 | [0.149, 0.299] | 0.305 | [0.211, 0.400] |
| no flagged evidence | claude-sonnet-5.5 | b | 5 | 95 | 0.400 | [0.305, 0.505] | 0.363 | [0.293, 0.438] | 0.244 | [0.175, 0.320] | 0.337 | [0.242, 0.442] |
| no flagged evidence | claude-sonnet-5.5 | c | 5 | 95 | 0.989 | [0.968, 1.000] | 0.328 | [0.285, 0.378] | 0.642 | [0.563, 0.717] | 0.737 | [0.652, 0.821] |
| no flagged evidence | gemini-3.8-flash | a | 5 | 95 | 0.811 | [0.726, 0.884] | 0.436 | [0.379, 0.491] | 0.541 | [0.457, 0.626] | 0.674 | [0.579, 0.758] |
| no flagged evidence | gemini-3.8-flash | b | 5 | 95 | 0.811 | [0.737, 0.884] | 0.441 | [0.383, 0.496] | 0.550 | [0.457, 0.635] | 0.684 | [0.589, 0.779] |
| no flagged evidence | gemini-3.8-flash | c | 5 | 95 | 0.979 | [0.947, 1.000] | 0.397 | [0.352, 0.445] | 0.628 | [0.554, 0.701] | 0.726 | [0.642, 0.811] |
| no flagged evidence | gpt-5.4-mini | a | 5 | 95 | 0.600 | [0.505, 0.695] | 0.427 | [0.349, 0.504] | 0.358 | [0.269, 0.439] | 0.432 | [0.326, 0.526] |
| no flagged evidence | gpt-5.4-mini | b | 5 | 95 | 0.568 | [0.463, 0.663] | 0.444 | [0.372, 0.519] | 0.359 | [0.274, 0.453] | 0.432 | [0.326, 0.537] |
| no flagged evidence | gpt-5.4-mini | c | 5 | 95 | 1 | [1.000, 1.000] | 0.381 | [0.326, 0.435] | 0.578 | [0.492, 0.657] | 0.663 | [0.568, 0.747] |
| no flagged evidence | mistral-large-4-0 | a | 5 | 95 | 0.674 | [0.579, 0.768] | 0.178 | [0.114, 0.249] | 0.171 | [0.106, 0.239] | 0.168 | [0.095, 0.253] |
| no flagged evidence | mistral-large-4-0 | b | 5 | 95 | 0.579 | [0.484, 0.663] | 0.275 | [0.200, 0.360] | 0.228 | [0.156, 0.307] | 0.263 | [0.179, 0.358] |
| no flagged evidence | mistral-large-4-0 | c | 5 | 95 | 0.968 | [0.926, 1.000] | 0.420 | [0.363, 0.478] | 0.611 | [0.525, 0.689] | 0.674 | [0.568, 0.758] |


## T18. E4(c) citation validity (answers with known = true)

| model_s | case | has_quote | quote_in_passage | url_supplied | quote_in_cited_url | n_known_answers |
|---|---|---|---|---|---|---|
| claude-sonnet-5.5 | Amapiano | 1 | 0.990 | 1 | 0.990 | 204 |
| claude-sonnet-5.5 | Asian Underground | 1 | 0.978 | 1 | 0.978 | 89 |
| claude-sonnet-5.5 | Kyiv | 1 | 0.970 | 1 | 0.970 | 101 |
| claude-sonnet-5.5 | Mahraganat | 1 | 1 | 1 | 1 | 53 |
| claude-sonnet-5.5 | Neoperreo | 1 | 0.935 | 1 | 0.935 | 108 |
| gemini-3.8-flash | Amapiano | 1 | 1 | 1 | 1 | 204 |
| gemini-3.8-flash | Asian Underground | 0.977 | 0.977 | 0.977 | 0.977 | 87 |
| gemini-3.8-flash | Kyiv | 1 | 1 | 1 | 1 | 99 |
| gemini-3.8-flash | Mahraganat | 1 | 0.944 | 1 | 0.944 | 54 |
| gemini-3.8-flash | Neoperreo | 1 | 0.981 | 1 | 0.981 | 108 |
| gpt-5.4-mini | Amapiano | 1 | 0.819 | 1 | 0.819 | 204 |
| gpt-5.4-mini | Asian Underground | 1 | 0.878 | 0.989 | 0.856 | 90 |
| gpt-5.4-mini | Kyiv | 1 | 0.902 | 1 | 0.873 | 102 |
| gpt-5.4-mini | Mahraganat | 1 | 0.754 | 1 | 0.754 | 57 |
| gpt-5.4-mini | Neoperreo | 1 | 0.741 | 1 | 0.704 | 108 |
| mistral-large-4-0 | Amapiano | 1 | 0.990 | 0.980 | 0.970 | 202 |
| mistral-large-4-0 | Asian Underground | 1 | 0.963 | 1 | 0.963 | 82 |
| mistral-large-4-0 | Kyiv | 1 | 0.969 | 1 | 0.969 | 97 |
| mistral-large-4-0 | Mahraganat | 1 | 0.925 | 0.943 | 0.868 | 53 |
| mistral-large-4-0 | Neoperreo | 1 | 0.819 | 1 | 0.819 | 105 |
