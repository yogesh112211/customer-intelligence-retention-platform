from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = Path(os.getenv("CHURN_DATA_PATH", ROOT / "data" / "raw" / "Client_Data_Set.xlsx"))
ARTIFACTS_DIR = Path(os.getenv("CHURN_ARTIFACTS_DIR", ROOT / "artifacts"))
RUNTIME_DIR = Path(os.getenv("CHURN_RUNTIME_DIR", ROOT / "data" / "runtime"))
DB_PATH = Path(os.getenv("CHURN_DB_PATH", RUNTIME_DIR / "predictions.db"))
ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
RUNTIME_DIR.mkdir(parents=True, exist_ok=True)
RANDOM_SEED = 42

EXPECTED_COLUMNS = [
    "Customer_ID", "Age_Group", "Region", "Customer_Segment", "Tenure_Months",
    "Monthly_Spend_INR", "Transactions_90D", "Support_Tickets_90D",
    "Avg_Response_Hours", "Satisfaction_Score", "App_Logins_30D",
    "Days_Since_Last_Purchase", "Discount_Usage_Pct", "Payment_Failures_90D", "Churned"
]
CATEGORICAL_FEATURES = ["Age_Group", "Region", "Customer_Segment"]
NUMERIC_FEATURES = [
    "Tenure_Months", "Monthly_Spend_INR", "Transactions_90D", "Support_Tickets_90D",
    "Avg_Response_Hours", "Satisfaction_Score", "App_Logins_30D",
    "Days_Since_Last_Purchase", "Discount_Usage_Pct", "Payment_Failures_90D"
]
FEATURES = CATEGORICAL_FEATURES + NUMERIC_FEATURES
