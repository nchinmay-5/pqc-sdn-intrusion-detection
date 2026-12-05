#!/usr/bin/env python3
"""Run the saved binary pipeline on local and extracted CTU features."""

import hashlib
import importlib.metadata
import json
import tempfile
import warnings
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.exceptions import InconsistentVersionWarning
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
CTU = ROOT / "ctu13_scenario05_gUqE8j"
ARTIFACTS = ROOT / "o5/artifacts/binary"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    checkpoint = ARTIFACTS / "best_model.joblib"
    before = digest(checkpoint)
    schema = json.loads((ARTIFACTS / "model_schema.json").read_text())
    features = schema["features"]
    with warnings.catch_warnings():
        warnings.simplefilter("error", InconsistentVersionWarning)
        model = joblib.load(checkpoint)
    assert list(model.feature_names_in_) == features
    assert list(model.classes_) == [0, 1], model.classes_
    assert schema["classes"] == ["BENIGN", "ATTACK"]
    output = Path(tempfile.mkdtemp(prefix="frozen_eval_", dir=ROOT / "o5"))
    report = {
        "checkpoint_sha256": before,
        "schema_sha256": digest(ARTIFACTS / "model_schema.json"),
        "selection_sha256": digest(ARTIFACTS / "selection.json"),
        "versions": {name: importlib.metadata.version(name) for name in
                     ["scikit-learn", "numpy", "pandas", "scipy", "joblib",
                      "threadpoolctl", "narwhals", "python-dateutil", "cloudpickle",
                      "tzdata"]},
        "decision_rule": "Saved pipeline predict, fixed probability argmax",
        "datasets": {},
        "limitations": [
            "Local dataset overlap with model training data has not been audited.",
            "Local aggregate datasets contain overlapping captures and must not be pooled.",
            "CTU full-payload rows have capture provenance but no verified per-flow truth.",
            "CTU matched subset has only three attack flows and zero measured payload.",
            "CTU label matching selects flows that both extractors segmented similarly.",
        ],
    }
    inputs = [
        ("local_current", ROOT / "processed_final/o4_dataset_current.csv"),
        ("local_dedup", ROOT / "processed_final/o4_dataset_dedup.csv"),
        ("local_balanced", ROOT / "processed_final/o4_dataset_eval_balanced.csv"),
        ("ctu_full_payload", CTU / "botnet_full_payload/features.csv"),
        ("ctu_header_only", CTU / "mixed_header_only/features.csv"),
    ]
    for name, path in inputs:
        frame = pd.read_csv(path)
        numeric = frame[features].apply(pd.to_numeric, errors="raise")
        cleaned = numeric.replace([np.inf, -np.inf], np.nan).clip(lower=0)
        predicted = model.predict(cleaned)
        probabilities = model.predict_proba(cleaned)[:, 1]
        result = {
            "source": str(path), "source_sha256": digest(path), "rows": len(frame),
            "missing_or_infinite_cells": int(cleaned.isna().sum().sum()),
            "negative_cells_clipped": int((numeric < 0).sum().sum()),
            "predicted_attack": int(predicted.sum()),
            "predicted_attack_fraction": float(predicted.mean()),
        }
        predictions = pd.DataFrame({"feature_row": np.arange(1, len(frame) + 1),
                                    "prediction": predicted,
                                    "attack_probability": probabilities})
        if "label" in frame:
            labels = frame["label"]
            valid = labels.str.startswith(("attack_", "benign_"))
            assert valid.all(), labels[~valid].unique()
            predictions["truth"] = labels.str.startswith("attack_").astype(int)
            predictions["original_label"] = labels
        elif name == "ctu_header_only":
            label_path = CTU / "mixed_header_only/labels.csv"
            labels = pd.read_csv(label_path)
            assert labels.feature_row.is_unique
            predictions = predictions.merge(labels, on="feature_row", how="left",
                                            validate="one_to_one")
            predictions["truth"] = predictions["label"].map({"benign": 0, "attack": 1})
            result["labels_sha256"] = digest(label_path)
        if "truth" in predictions:
            matched = predictions.dropna(subset=["truth"])
            truth = matched["truth"].astype(int)
            result["evaluated_rows"] = len(matched)
            result["confusion_matrix_benign_attack"] = confusion_matrix(
                truth, matched.prediction, labels=[0, 1]).tolist()
            tn, fp, fn, tp = np.asarray(result["confusion_matrix_benign_attack"]).ravel()
            result["false_positive_rate"] = float(fp / (tn + fp)) if tn + fp else None
            result["attack_recall"] = float(tp / (tp + fn)) if tp + fn else None
            result["classification_report"] = classification_report(
                truth, matched.prediction, labels=[0, 1],
                target_names=["BENIGN", "ATTACK"], output_dict=True, zero_division=0)
            if truth.nunique() == 2:
                result["roc_auc"] = roc_auc_score(truth, matched.attack_probability)
            if "original_label" in matched:
                result["by_capture_label"] = {
                    label: {"rows": len(group),
                            "predicted_attack_fraction": float(group.prediction.mean())}
                    for label, group in matched.groupby("original_label")}
        predictions.to_csv(output / (name + "_predictions.csv"), index=False)
        report["datasets"][name] = result
        print(f"{name}: {len(frame):,} rows scored", flush=True)
    assert digest(checkpoint) == before, "Checkpoint hash changed during inference"
    report["checkpoint_verified_unchanged"] = True
    (output / "metrics.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(output)


if __name__ == "__main__":
    main()
