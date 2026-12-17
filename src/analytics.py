"""Descriptive customer and churn analytics."""
import pandas as pd


def calculate_kpis(df: pd.DataFrame) -> dict:
    total = int(len(df))
    churned = int(df["Churned_Binary"].sum())
    retained = total - churned
    churn_rate = (churned / total * 100) if total else 0.0
    return {
        "total_customers": total,
        "churned_customers": churned,
        "retained_customers": retained,
        "churn_rate_pct": round(churn_rate, 2),
        "retention_rate_pct": round(100 - churn_rate, 2),
        "average_tenure_months": round(float(df["Tenure_Months"].mean()), 2),
        "average_monthly_spend_inr": round(float(df["Monthly_Spend_INR"].mean()), 2),
        "average_satisfaction": round(float(df["Satisfaction_Score"].mean()), 2),
    }


def churn_by_group(df: pd.DataFrame, group_col: str) -> pd.DataFrame:
    if group_col not in df.columns:
        raise KeyError(f"Unknown grouping column: {group_col}")
    grouped = df.groupby(group_col, dropna=False)["Churned_Binary"].agg(
        customers="size", churned="sum", churn_rate="mean"
    ).reset_index()
    grouped["retained"] = grouped["customers"] - grouped["churned"]
    grouped["churn_rate_pct"] = (grouped["churn_rate"] * 100).round(2)
    return grouped.drop(columns="churn_rate").sort_values("churn_rate_pct", ascending=False)


def numeric_churn_summary(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    rows = []
    for col in columns:
        for label, part in df.groupby("Churned"):
            rows.append({
                "feature": col,
                "churned_label": label,
                "mean": float(part[col].mean()),
                "median": float(part[col].median()),
                "count": int(part[col].count()),
            })
    return pd.DataFrame(rows)
