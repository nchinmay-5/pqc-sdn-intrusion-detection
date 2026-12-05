# Frozen binary model evaluation

The supplied Random Forest pipeline was evaluated on the existing local datasets and the two CTU-13 Scenario 5 extracts. Its fitted imputer and variance filter were loaded from the checkpoint. Prediction used the saved pipeline's probability argmax. All 11 installed inference dependencies match their versions in `o5/requirements-lock.txt`, and the environment passed `pip check`.

The checkpoint's feature order and numeric classes were verified against `model_schema.json`. The schema maps class 0 to BENIGN and class 1 to ATTACK. All input features were already finite and nonnegative. The cleaning step therefore changed zero cells. The checkpoint SHA-256 was checked before and after inference and was identical. Source paths, hashes, dependency versions, complete metrics, and limitations are recorded in `metrics.json`.

| Dataset | Scored rows | Attack recall | Benign false-positive rate | Macro F1 |
| --- | ---: | ---: | ---: | ---: |
| Local current | 174,931 | 99.8418% | 0.0926% (1/1,080) | 0.942906 |
| Local deduplicated | 157,711 | 99.9968% | 0.1094% (1/914) | 0.998353 |
| Local balanced | 208 | 100% | 0% (0/104) | 1.000000 |
| CTU header-only, matched labels | 2,959 | 33.3333% (1/3) | 81.6306% (2,413/2,956) | 0.155512 |

The local datasets share captures. Their overlap with the frozen model's training data has not been audited because the training split manifests and training code were not supplied. These local scores describe checkpoint behavior on the available files. Independent holdout performance still requires a split audit. The balanced dataset contains 52 rows per original traffic category.

On the local current dataset, the model flagged 170,601 of 170,876 DoS flows and all 2,975 port-scan flows. It flagged 1 of 837 benign plaintext flows and 0 of 243 benign PQC flows. On the deduplicated dataset, it flagged 156,740 of 156,745 DoS flows and all 52 port-scan flows, with 1 of 678 benign plaintext flows and 0 of 236 benign PQC flows flagged.

The full-payload CTU capture yielded **1,031 attack predictions out of 1,879 flows (54.8696%)**. The capture has botnet-only provenance, but this run has no verified per-flow ground truth for it. This percentage is the alert fraction. Recall remains unverified.

The header-only CTU capture yielded **85,538 attack predictions out of 147,489 flows (57.9962%)**. Evaluation used the existing conservative Argus match of 2,956 benign and 3 attack flows. Its confusion counts were 543 true negatives, 2,413 false positives, 2 false negatives, and 1 true positive. Every flow in this capture has zero measured forward and backward payload, affecting byte counts, packet-length statistics, and byte rates. The label match also selects flows with matching segmentation in CICFlowMeter and Argus. Three attack flows provide too little support for a stable detection-rate estimate.

These CTU results identify an external evaluation limitation. Further evaluation needs representative captures with usable length features and independently verified labels. Model settings and the decision rule should remain frozen during that work.

Reproduce from the project directory with `o5/eval-env/bin/python -B o5/evaluate_frozen.py`. Each invocation creates a fresh results folder. Per-flow predictions include one-based feature-row references, attack probabilities, predictions, and available ground-truth labels.
