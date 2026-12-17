"""Customer prediction, validation and clearly-labelled heuristic risk bands."""
import json
import joblib
import pandas as pd
from src.config import ARTIFACTS_DIR, FEATURES

CATEGORY_VALUES = {
    "Age_Group": {"18-24", "25-34", "35-44", "45-54", "55+"},
    "Region": {"East", "North", "Central", "West", "South"},
    "Customer_Segment": {"Value", "Premium", "Growth"},
}
# Range checks are defensive input validation bounds, not claims about observed maxima.
BOUNDS = {
    "Tenure_Months": (0, 120), "Monthly_Spend_INR": (0, 100000),
    "Transactions_90D": (0, 500), "Support_Tickets_90D": (0, 100),
    "Avg_Response_Hours": (0, 720), "Satisfaction_Score": (1, 5),
    "App_Logins_30D": (0, 500), "Days_Since_Last_Purchase": (0, 3650),
    "Discount_Usage_Pct": (0, 100), "Payment_Failures_90D": (0, 100),
}
INTEGER_FIELDS = {"Tenure_Months", "Transactions_90D", "Support_Tickets_90D", "Satisfaction_Score",
                  "App_Logins_30D", "Days_Since_Last_Purchase", "Payment_Failures_90D"}
_MODEL = None
_METRICS = None


def validate_payload(payload: dict) -> list[str]:
    errors = []
    expected = set(FEATURES)
    missing = sorted(expected - set(payload))
    if missing:
        errors.append(f"Missing fields: {', '.join(missing)}")
    for field, allowed in CATEGORY_VALUES.items():
        if field in payload and payload[field] not in allowed:
            errors.append(f"{field} must be one of: {', '.join(sorted(allowed))}")
    for field, (lo, hi) in BOUNDS.items():
        if field not in payload:
            continue
        value = payload[field]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            errors.append(f"{field} must be numeric")
            continue
        if value < lo or value > hi:
            errors.append(f"{field} must be between {lo} and {hi}")
        if field in INTEGER_FIELDS and int(value) != value:
            errors.append(f"{field} must be a whole number")
    return errors


def _load_artifacts():
    global _MODEL, _METRICS
    model_path = ARTIFACTS_DIR / "churn_pipeline.joblib"
    metrics_path = ARTIFACTS_DIR / "metrics.json"
    if not model_path.exists() or not metrics_path.exists():
        raise FileNotFoundError("Trained model not found. Run python -m src.train first.")
    if _MODEL is None:
        _MODEL = joblib.load(model_path)
        _METRICS = json.loads(metrics_path.read_text(encoding="utf-8"))
    return _MODEL, _METRICS


def risk_band(probability: float, metrics: dict) -> str:
    """Heuristic bands; distinct from the binary 0.5 classification threshold."""
    bounds = metrics["risk_band_method"]
    if probability < bounds["low_below"]:
        return "Low"
    if probability < bounds["medium_below"]:
        return "Medium"
    return "High"


def predict_one(payload: dict) -> dict:
    errors = validate_payload(payload)
    if errors:
        return {"error": "; ".join(errors)}
    try:
        model, metrics = _load_artifacts()
    except (FileNotFoundError, ValueError, KeyError) as exc:
        return {"error": str(exc)}
    row = pd.DataFrame([{feature: payload[feature] for feature in FEATURES}], columns=FEATURES)
    probability = float(model.predict_proba(row)[0, 1])
    threshold = 0.5
    return {
        "predicted_class": "Churn" if probability >= threshold else "Retain",
        "probability_score": round(probability, 4),
        "classification_threshold": threshold,
        "risk_band": risk_band(probability, metrics),
        "model_name": metrics["selected_model"],
        "probability_caveat": metrics["probability_caveat"],
    }
