"""Generate reproducible EDA summaries and figures from the local customer workbook."""
import json
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

from src.analytics import calculate_kpis, churn_by_group
from src.config import ARTIFACTS_DIR, NUMERIC_FEATURES, ROOT
from src.data_loader import load_dataset, audit_dataset

FIGURES_DIR = ROOT / "docs" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)


def save_bar(frame: pd.DataFrame, category: str, metric: str, title: str, filename: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(frame[category].astype(str), frame[metric])
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set_title(title)
    ax.set_ylabel("Churn rate (%)")
    ax.tick_params(axis="x", rotation=12)
    ax.grid(axis="y", alpha=0.2)
    fig.tight_layout()
    fig.savefig(FIGURES_DIR / filename, dpi=170, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    df = load_dataset()
    audit = audit_dataset(df)
    kpis = calculate_kpis(df)
    by_segment = churn_by_group(df, "Customer_Segment")
    by_region = churn_by_group(df, "Region")
    by_age = churn_by_group(df, "Age_Group")

    save_bar(by_segment, "Customer_Segment", "churn_rate_pct", "Churn rate by customer segment", "churn_by_segment.png")
    save_bar(by_region, "Region", "churn_rate_pct", "Churn rate by region", "churn_by_region.png")
    save_bar(by_age, "Age_Group", "churn_rate_pct", "Churn rate by age group", "churn_by_age_group.png")

    outcomes = df["Churned"].value_counts().reindex(["no", "yes"]).fillna(0)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    bars = ax.bar(["Retained", "Churned"], [int(outcomes["no"]), int(outcomes["yes"])])
    ax.bar_label(bars, padding=3)
    ax.set_ylabel("Customers")
    ax.set_title("Customer outcome distribution")
    ax.grid(axis="y", alpha=0.2)
    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "churn_distribution.png", dpi=170, bbox_inches="tight")
    plt.close(fig)

    summary = {
        "dataset_audit": audit,
        "kpis": kpis,
        "churn_by_segment": by_segment.to_dict(orient="records"),
        "churn_by_region": by_region.to_dict(orient="records"),
        "churn_by_age_group": by_age.to_dict(orient="records"),
        "mean_numeric_by_churn": df.groupby("Churned")[NUMERIC_FEATURES].mean().round(3).to_dict(),
    }
    (ARTIFACTS_DIR / "eda_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    selected = ["Satisfaction_Score", "Days_Since_Last_Purchase", "Payment_Failures_90D",
                "Support_Tickets_90D", "App_Logins_30D"]
    means = df.groupby("Churned")[selected].mean().T.rename(columns={"no": "Retained", "yes": "Churned"})
    ax = means.plot(kind="bar", figsize=(9, 5), title="Selected indicators by churn outcome")
    ax.set_ylabel("Mean value")
    ax.tick_params(axis="x", rotation=15)
    ax.grid(axis="y", alpha=0.2)
    ax.figure.tight_layout()
    ax.figure.savefig(FIGURES_DIR / "customer_indicators_by_outcome.png", dpi=170, bbox_inches="tight")
    plt.close(ax.figure)

    metrics_path = ARTIFACTS_DIR / "metrics.json"
    if metrics_path.exists():
        metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
        cm = metrics["held_out_test_metrics"]["confusion_matrix"]
        fig, ax = plt.subplots(figsize=(5.5, 4.5))
        image = ax.imshow(cm)
        ax.set_xticks([0, 1], ["Predicted retained", "Predicted churned"])
        ax.set_yticks([0, 1], ["Actual retained", "Actual churned"])
        ax.set_title("Held-out test confusion matrix")
        for i in range(2):
            for j in range(2):
                ax.text(j, i, str(cm[i][j]), ha="center", va="center")
        fig.colorbar(image, ax=ax, shrink=0.8, label="Customers")
        fig.tight_layout()
        fig.savefig(FIGURES_DIR / "confusion_matrix.png", dpi=170, bbox_inches="tight")
        plt.close(fig)

    print(f"Analysis summary saved to {ARTIFACTS_DIR / 'eda_summary.json'}")
    print(f"Figures saved to {FIGURES_DIR}")


if __name__ == "__main__":
    main()
