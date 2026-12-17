"""Load and validate the university-provided customer workbook."""
import re
from pathlib import Path
import pandas as pd
from src.config import DATA_PATH, EXPECTED_COLUMNS, NUMERIC_FEATURES

CUSTOMER_ID_PATTERN = re.compile(r"^C\d{5}$")


def load_raw(path: Path = DATA_PATH) -> pd.DataFrame:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Customer workbook not found: {path}")
    try:
        return pd.read_excel(path, sheet_name="Customer Data")
    except ValueError as exc:
        raise ValueError("Expected worksheet 'Customer Data' was not found.") from exc


def filter_customer_rows(raw: pd.DataFrame) -> pd.DataFrame:
    """Exclude blank/footer/LMS instruction rows using the customer ID format."""
    missing_columns = [c for c in EXPECTED_COLUMNS if c not in raw.columns]
    if missing_columns:
        raise ValueError(f"Required customer columns are missing: {missing_columns}")
    df = raw.copy()
    df["Customer_ID"] = df["Customer_ID"].astype("string").str.strip()
    is_customer = df["Customer_ID"].str.fullmatch(CUSTOMER_ID_PATTERN, na=False)
    df = df.loc[is_customer, EXPECTED_COLUMNS].copy().reset_index(drop=True)
    for col in NUMERIC_FEATURES:
        df[col] = pd.to_numeric(df[col], errors="raise")
    df["Churned"] = df["Churned"].astype("string").str.strip().str.lower()
    return df


def load_dataset(path: Path = DATA_PATH, *, enforce_expected_shape: bool = True) -> pd.DataFrame:
    """Return validated customer rows plus a binary target (1=Yes, 0=No)."""
    df = filter_customer_rows(load_raw(path))
    if df.empty:
        raise ValueError("No customer rows remained after excluding worksheet footer rows.")
    if df.isna().any().any():
        counts = df.isna().sum()
        bad = counts[counts > 0].to_dict()
        raise ValueError(f"Missing values found in customer records: {bad}")
    duplicates = int(df["Customer_ID"].duplicated().sum())
    if duplicates:
        raise ValueError(f"Found {duplicates} duplicate Customer_ID values.")
    if not df["Churned"].isin(["yes", "no"]).all():
        bad = sorted(df.loc[~df["Churned"].isin(["yes", "no"]), "Churned"].unique().tolist())
        raise ValueError(f"Unexpected Churned labels: {bad}")
    if enforce_expected_shape and len(df) != 2200:
        raise ValueError(f"Expected 2,200 customer rows after footer filtering; found {len(df)}.")
    df["Churned_Binary"] = df["Churned"].eq("yes").astype("int8")
    return df


def audit_dataset(df: pd.DataFrame) -> dict:
    total = len(df)
    churned = int(df["Churned_Binary"].sum())
    return {
        "records": total,
        "feature_columns": len(EXPECTED_COLUMNS),
        "first_customer_id": str(df["Customer_ID"].iloc[0]),
        "last_customer_id": str(df["Customer_ID"].iloc[-1]),
        "missing_cells": int(df[EXPECTED_COLUMNS].isna().sum().sum()),
        "duplicate_customer_ids": int(df["Customer_ID"].duplicated().sum()),
        "churned": churned,
        "retained": total - churned,
        "churn_rate_pct": round(churned / total * 100, 2) if total else 0.0,
        "retention_rate_pct": round((total - churned) / total * 100, 2) if total else 0.0,
    }
