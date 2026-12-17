"""Train models with CV-only model selection, then evaluate once on held-out test data."""
import json
import warnings
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             roc_auc_score, confusion_matrix, brier_score_loss)
from sklearn.dummy import DummyClassifier
from sklearn.inspection import permutation_importance
from src.config import ARTIFACTS_DIR, FEATURES, RANDOM_SEED
from src.data_loader import load_dataset, audit_dataset
from src.modeling import model_candidates, build_pipeline


def main() -> dict:
    df = load_dataset()
    X, y = df[FEATURES], df["Churned_Binary"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, stratify=y, random_state=RANDOM_SEED
    )
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_SEED)
    scoring = {"f1": "f1", "precision": "precision", "recall": "recall", "roc_auc": "roc_auc"}
    cv_results = {}
    best_name, best_score = None, -np.inf
    candidates = model_candidates()

    for name, estimator in candidates.items():
        pipeline = build_pipeline(estimator)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            scores = cross_validate(pipeline, X_train, y_train, cv=cv, scoring=scoring,
                                    n_jobs=-1, error_score="raise", return_train_score=False)
        cv_results[name] = {
            f"{metric}_mean": round(float(np.mean(scores[f"test_{metric}"])), 4)
            for metric in scoring
        }
        cv_results[name]["f1_std"] = round(float(np.std(scores["test_f1"], ddof=1)), 4)
        if cv_results[name]["f1_mean"] > best_score:
            best_name, best_score = name, cv_results[name]["f1_mean"]

    selected = build_pipeline(candidates[best_name])
    selected.fit(X_train, y_train)
    pred = selected.predict(X_test)
    proba = selected.predict_proba(X_test)[:, 1]
    cm = confusion_matrix(y_test, pred, labels=[0, 1])
    test_metrics = {
        "accuracy": round(float(accuracy_score(y_test, pred)), 4),
        "precision": round(float(precision_score(y_test, pred, zero_division=0)), 4),
        "recall": round(float(recall_score(y_test, pred, zero_division=0)), 4),
        "f1": round(float(f1_score(y_test, pred, zero_division=0)), 4),
        "roc_auc": round(float(roc_auc_score(y_test, proba)), 4),
        "brier_score": round(float(brier_score_loss(y_test, proba)), 4),
        "confusion_matrix": cm.tolist(),
        "confusion_matrix_labels": ["Retained (0)", "Churned (1)"],
    }
    dummy = DummyClassifier(strategy="prior")
    dummy.fit(X_train, y_train)
    dummy_pred = dummy.predict(X_test)
    dummy_probability = dummy.predict_proba(X_test)[:, 1]
    baseline_metrics = {
        "accuracy": round(float(accuracy_score(y_test, dummy_pred)), 4),
        "precision": round(float(precision_score(y_test, dummy_pred, zero_division=0)), 4),
        "recall": round(float(recall_score(y_test, dummy_pred, zero_division=0)), 4),
        "f1": round(float(f1_score(y_test, dummy_pred, zero_division=0)), 4),
        "brier_score": round(float(brier_score_loss(y_test, dummy_probability)), 4),
    }

    # Permutation importance is descriptive only; it does not influence model choice.
    perm = permutation_importance(selected, X_test, y_test, n_repeats=10,
                                  random_state=RANDOM_SEED, scoring="f1", n_jobs=-1)
    importance = [{"feature": f, "importance_mean": round(float(m), 5),
                   "importance_std": round(float(s), 5)}
                  for f, m, s in sorted(zip(FEATURES, perm.importances_mean, perm.importances_std),
                                        key=lambda x: x[1], reverse=True)]

    audit = audit_dataset(df)
    base_rate = float(y.mean())
    metrics = {
        "project": "AI-Powered Customer Intelligence and Retention Platform",
        "dataset_audit": audit,
        "selected_model": best_name,
        "selection_metric": "Highest mean F1 across 5-fold stratified CV on training data only",
        "cross_validation": {"folds": 5, "random_seed": RANDOM_SEED, "results": cv_results},
        "split": {"test_size": 0.20, "random_seed": RANDOM_SEED,
                  "train_records": len(X_train), "test_records": len(X_test)},
        "held_out_test_metrics": test_metrics,
        "majority_class_baseline": baseline_metrics,
        "permutation_importance_on_test": importance,
        "risk_band_method": {
            "low_below": round(base_rate, 4),
            "medium_below": round(min(1.0, 2 * base_rate), 4),
            "description": "Heuristic presentation bands anchored to the dataset churn prevalence. They are not calibrated business thresholds. Review with business costs and probability calibration before operational use."
        },
        "probability_caveat": "predict_proba scores are model estimates and have not been independently calibrated; do not interpret them as guaranteed outcomes.",
        "features": FEATURES,
        "positive_class": "Churned=Yes (1)",
    }
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(selected, ARTIFACTS_DIR / "churn_pipeline.joblib")
    (ARTIFACTS_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    pd.DataFrame(importance).to_csv(ARTIFACTS_DIR / "permutation_importance.csv", index=False)
    print(json.dumps({"audit": audit, "selected_model": best_name,
                      "cv_results": cv_results, "test_metrics": test_metrics,
                      "majority_class_baseline": baseline_metrics}, indent=2))
    print(f"Saved model and evaluation artifacts in {ARTIFACTS_DIR}")
    return metrics


if __name__ == "__main__":
    main()
