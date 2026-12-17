import json
from pathlib import Path
import pytest

from src.analytics import calculate_kpis, churn_by_group
from src.config import ARTIFACTS_DIR, EXPECTED_COLUMNS
from src.data_loader import load_dataset
from src.database import save_prediction, get_prediction_history
from src.predict import predict_one, validate_payload, risk_band
from src.recommendations import suggest_retention_actions


def sample_payload():
    return {
        "Age_Group": "25-34", "Region": "East", "Customer_Segment": "Value",
        "Tenure_Months": 12, "Monthly_Spend_INR": 3000.0, "Transactions_90D": 8,
        "Support_Tickets_90D": 2, "Avg_Response_Hours": 10.0, "Satisfaction_Score": 3,
        "App_Logins_30D": 15, "Days_Since_Last_Purchase": 30,
        "Discount_Usage_Pct": 30.0, "Payment_Failures_90D": 1,
    }


def test_01_loads_exactly_2200_customer_records():
    df = load_dataset()
    assert len(df) == 2200
    assert df.Customer_ID.iloc[0] == "C00001"
    assert df.Customer_ID.iloc[-1] == "C02200"


def test_02_has_all_original_15_columns():
    df = load_dataset()
    assert all(col in df.columns for col in EXPECTED_COLUMNS)
    assert len(EXPECTED_COLUMNS) == 15


def test_03_footer_rows_are_excluded():
    df = load_dataset()
    assert df.Customer_ID.str.fullmatch(r"C\d{5}").all()


def test_04_no_missing_values_or_duplicate_ids():
    df = load_dataset()
    assert int(df[EXPECTED_COLUMNS].isna().sum().sum()) == 0
    assert not df.Customer_ID.duplicated().any()


def test_05_actual_churn_distribution():
    df = load_dataset()
    assert int(df.Churned_Binary.sum()) == 643
    assert int((df.Churned_Binary == 0).sum()) == 1557
    assert round(df.Churned_Binary.mean() * 100, 2) == 29.23


def test_06_kpis_match_independent_calculation():
    df = load_dataset()
    k = calculate_kpis(df)
    assert k["total_customers"] == 2200
    assert k["churned_customers"] == 643
    assert k["retained_customers"] == 1557
    assert k["churn_rate_pct"] == 29.23
    assert k["retention_rate_pct"] == 70.77


def test_07_segment_aggregates_reconcile_to_full_dataset():
    df = load_dataset()
    out = churn_by_group(df, "Customer_Segment")
    assert int(out.customers.sum()) == 2200
    assert int(out.churned.sum()) == 643


def test_08_region_aggregates_reconcile_to_full_dataset():
    df = load_dataset()
    out = churn_by_group(df, "Region")
    assert int(out.customers.sum()) == 2200
    assert int(out.churned.sum()) == 643


def test_09_payload_validation_accepts_valid_input():
    assert validate_payload(sample_payload()) == []


def test_10_payload_validation_rejects_invalid_categories_and_ranges():
    bad = sample_payload()
    bad["Region"] = "Mars"
    bad["Satisfaction_Score"] = 8
    bad["Tenure_Months"] = -1
    errors = validate_payload(bad)
    assert len(errors) >= 3


def test_11_retention_rules_are_transparent_and_return_actions():
    payload = sample_payload()
    payload.update({"Payment_Failures_90D": 3, "Satisfaction_Score": 1,
                    "Days_Since_Last_Purchase": 120, "Support_Tickets_90D": 6})
    actions = suggest_retention_actions(payload)
    assert len(actions) >= 3
    assert any("payment" in a.lower() for a in actions)


def test_12_sqlite_prediction_history_round_trip(tmp_path):
    result = {"predicted_class": "Retain", "probability_score": 0.21,
              "risk_band": "Low", "model_name": "test-model"}
    db_path = tmp_path / "predictions.db"
    rid = save_prediction(sample_payload(), result, path=db_path)
    history = get_prediction_history(path=db_path)
    assert rid == 1
    assert len(history) == 1
    assert history[0]["predicted_class"] == "Retain"


def test_13_model_artifacts_exist_after_training():
    model_path = ARTIFACTS_DIR / "churn_pipeline.joblib"
    metrics_path = ARTIFACTS_DIR / "metrics.json"
    assert model_path.exists(), "Missing trained model. Run python -m src.train first."
    assert metrics_path.exists(), "Missing metrics.json. Run python -m src.train first."
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    assert metrics["dataset_audit"]["records"] == 2200
    assert metrics["selected_model"]
    assert len(metrics["cross_validation"]["results"]) >= 4


def test_14_held_out_test_metrics_are_in_valid_ranges():
    metrics_path = ARTIFACTS_DIR / "metrics.json"
    assert metrics_path.exists(), "Missing metrics.json. Run python -m src.train first."
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))["held_out_test_metrics"]
    for key in ["accuracy", "precision", "recall", "f1", "roc_auc", "brier_score"]:
        assert 0 <= metrics[key] <= 1, f"Invalid {key}: {metrics[key]}"
    assert len(metrics["confusion_matrix"]) == 2


def test_15_prediction_runs_with_trained_model():
    model_path = ARTIFACTS_DIR / "churn_pipeline.joblib"
    assert model_path.exists(), "Missing trained model. Run python -m src.train first."
    result = predict_one(sample_payload())
    assert "error" not in result, result.get("error")
    assert 0 <= result["probability_score"] <= 1
    assert result["risk_band"] in {"Low", "Medium", "High"}
    assert result["predicted_class"] in {"Churn", "Retain"}


def test_16_risk_bands_follow_documented_prevalence_heuristic():
    metrics_path = ARTIFACTS_DIR / "metrics.json"
    assert metrics_path.exists(), "Missing metrics.json. Run python -m src.train first."
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    assert risk_band(0.05, metrics) == "Low"
    assert risk_band(0.40, metrics) == "Medium"
    assert risk_band(0.80, metrics) == "High"


def test_17_streamlit_application_and_docker_files_are_present():
    root = Path(__file__).resolve().parents[1]
    assert (root / "app" / "main.py").exists()
    assert (root / "Dockerfile").exists()
    assert (root / "docker-compose.yml").exists()
    assert (root / "requirements.txt").exists()
