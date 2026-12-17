"""Streamlit UI for the AI-Powered Customer Intelligence and Retention Platform."""
from __future__ import annotations
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
import plotly.express as px
import streamlit as st

from src.analytics import calculate_kpis, churn_by_group
from src.config import ARTIFACTS_DIR, FEATURES
from src.data_loader import load_dataset
from src.database import get_prediction_history, save_prediction
from src.predict import predict_one
from src.recommendations import suggest_retention_actions

st.set_page_config(page_title="Customer Intelligence & Retention", page_icon="📊", layout="wide")

st.markdown("""
<style>
.block-container {padding-top: 1.4rem; padding-bottom: 2.5rem; max-width: 1500px;}
[data-testid="stMetric"] {background: rgba(128,128,128,.07); padding: 14px 16px; border-radius: 12px; border: 1px solid rgba(128,128,128,.18);}
div[data-testid="stSidebar"] {border-right: 1px solid rgba(128,128,128,.18);}
</style>
""", unsafe_allow_html=True)


@st.cache_data(show_spinner="Loading and validating customer data...")
def get_data():
    return load_dataset()


try:
    data = get_data()
except Exception as exc:
    st.error(f"Dataset could not be loaded: {exc}")
    st.info("Check that data/raw/Client_Data_Set.xlsx exists and contains the 'Customer Data' worksheet.")
    st.stop()

pages = ["Executive Overview", "Customer Analytics", "Churn Analysis", "Customer Segmentation",
         "Customer Explorer", "Churn Prediction", "Prediction History", "Model Performance", "Project Information"]
with st.sidebar:
    st.title("Customer Intelligence")
    st.caption("AI-powered retention decision support")
    page = st.radio("Navigate", pages, label_visibility="collapsed")
    st.divider()
    st.caption("Academic prototype · anonymised dataset")

kpis = calculate_kpis(data)

if page == "Executive Overview":
    st.title("Executive Overview")
    st.write("A consolidated view of customer retention, churn patterns and business indicators.")
    cols = st.columns(4)
    cols[0].metric("Total customers", f"{kpis['total_customers']:,}")
    cols[1].metric("Churned customers", f"{kpis['churned_customers']:,}")
    cols[2].metric("Churn rate", f"{kpis['churn_rate_pct']:.2f}%")
    cols[3].metric("Retention rate", f"{kpis['retention_rate_pct']:.2f}%")
    st.caption(f"Dataset: {kpis['total_customers']:,} customer records · Source IDs {data.Customer_ID.iloc[0]}–{data.Customer_ID.iloc[-1]}")
    c1, c2 = st.columns(2)
    with c1:
        region = churn_by_group(data, "Region")
        st.plotly_chart(px.bar(region, x="Region", y="churn_rate_pct", text_auto=".1f",
                               title="Churn rate by region", labels={"churn_rate_pct":"Churn rate (%)"}), use_container_width=True)
    with c2:
        segment = churn_by_group(data, "Customer_Segment")
        st.plotly_chart(px.bar(segment, x="Customer_Segment", y="churn_rate_pct", text_auto=".1f",
                               title="Churn rate by customer segment", labels={"churn_rate_pct":"Churn rate (%)"}), use_container_width=True)
    c3, c4 = st.columns(2)
    with c3:
        churn_counts = data["Churned"].value_counts().rename_axis("Customer outcome").reset_index(name="Customers")
        st.plotly_chart(px.pie(churn_counts, names="Customer outcome", values="Customers", hole=.55,
                               title="Customer outcome distribution"), use_container_width=True)
    with c4:
        st.plotly_chart(px.histogram(data, x="Satisfaction_Score", color="Churned", barmode="group",
                                     title="Satisfaction score by churn outcome"), use_container_width=True)

elif page == "Customer Analytics":
    st.title("Customer Analytics")
    st.write("Explore customer value, engagement and service indicators.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Average tenure", f"{kpis['average_tenure_months']:.1f} months")
    c2.metric("Average monthly spend", f"₹{kpis['average_monthly_spend_inr']:,.0f}")
    c3.metric("Average satisfaction", f"{kpis['average_satisfaction']:.2f} / 5")
    segment_options = ["All"] + sorted(data.Customer_Segment.unique().tolist())
    selected_segment = st.selectbox("Customer segment", segment_options)
    view = data if selected_segment == "All" else data[data.Customer_Segment == selected_segment]
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(px.histogram(view, x="Monthly_Spend_INR", color="Churned", marginal="box",
                                     title="Monthly spend distribution by churn outcome"), use_container_width=True)
    with c2:
        st.plotly_chart(px.box(view, x="Churned", y="Tenure_Months", color="Churned",
                               title="Customer tenure by churn outcome"), use_container_width=True)
    st.plotly_chart(px.scatter(view, x="App_Logins_30D", y="Days_Since_Last_Purchase", color="Churned",
                               hover_data=["Customer_ID", "Customer_Segment"],
                               title="App engagement versus purchase recency"), use_container_width=True)

elif page == "Churn Analysis":
    st.title("Exploratory Churn Analysis")
    st.write("Descriptive comparisons; differences show association, not proof of causation.")
    for left, right in [("Satisfaction_Score", "Support_Tickets_90D"),
                        ("Payment_Failures_90D", "App_Logins_30D"),
                        ("Days_Since_Last_Purchase", "Transactions_90D")]:
        c1, c2 = st.columns(2)
        with c1:
            st.plotly_chart(px.histogram(data, x=left, color="Churned", barmode="overlay",
                                         opacity=.65, title=f"{left} by churn outcome"), use_container_width=True)
        with c2:
            st.plotly_chart(px.box(data, x="Churned", y=right, color="Churned",
                                   title=f"{right} by churn outcome"), use_container_width=True)

elif page == "Customer Segmentation":
    st.title("Customer Segmentation")
    dimension = st.selectbox("Group customers by", ["Customer_Segment", "Region", "Age_Group"])
    grouped = churn_by_group(data, dimension)
    st.dataframe(grouped, use_container_width=True, hide_index=True)
    st.plotly_chart(px.bar(grouped, x=dimension, y="churn_rate_pct", text_auto=".1f",
                           title=f"Churn rate by {dimension}", labels={"churn_rate_pct":"Churn rate (%)"}), use_container_width=True)

elif page == "Customer Explorer":
    st.title("Customer Explorer")
    c1, c2, c3 = st.columns(3)
    region = c1.selectbox("Region", ["All"] + sorted(data.Region.unique().tolist()))
    segment = c2.selectbox("Segment", ["All"] + sorted(data.Customer_Segment.unique().tolist()))
    outcome = c3.selectbox("Churn outcome", ["All", "Yes", "No"])
    view = data.copy()
    if region != "All":
        view = view[view.Region == region]
    if segment != "All":
        view = view[view.Customer_Segment == segment]
    if outcome != "All":
        view = view[view.Churned == outcome.lower()]
    st.caption(f"Showing {len(view):,} customers")
    st.dataframe(view[FEATURES + ["Customer_ID", "Churned"]], use_container_width=True, hide_index=True, height=480)
    st.download_button("Download filtered customer data", view.to_csv(index=False).encode("utf-8"),
                       file_name="filtered_customer_data.csv", mime="text/csv")

elif page == "Churn Prediction":
    st.title("Customer Churn Prediction")
    st.warning("Academic decision-support prototype. Model scores are estimates, not guarantees, and have not been independently probability-calibrated.")
    mode = st.radio("Prediction input", ["Enter customer details", "Use an existing customer record"], horizontal=True)
    if mode == "Use an existing customer record":
        customer_id = st.selectbox("Select customer ID", data.Customer_ID.tolist())
        row = data.loc[data.Customer_ID == customer_id].iloc[0]
        payload = {feature: row[feature].item() if hasattr(row[feature], "item") else row[feature] for feature in FEATURES}
        st.dataframe(pd.DataFrame([payload]), use_container_width=True, hide_index=True)
        submitted = st.button("Predict churn risk for this customer", type="primary")
    else:
        with st.form("customer_prediction_form"):
            c1, c2, c3 = st.columns(3)
            age = c1.selectbox("Age group", sorted(data.Age_Group.unique().tolist()))
            region = c2.selectbox("Region", sorted(data.Region.unique().tolist()))
            segment = c3.selectbox("Customer segment", sorted(data.Customer_Segment.unique().tolist()))
            tenure = c1.number_input("Tenure (months)", min_value=0, max_value=120, value=24)
            spend = c2.number_input("Monthly spend (INR)", min_value=0.0, max_value=100000.0, value=3000.0, step=100.0)
            transactions = c3.number_input("Transactions in 90 days", min_value=0, max_value=500, value=8)
            tickets = c1.number_input("Support tickets in 90 days", min_value=0, max_value=100, value=2)
            response = c2.number_input("Average response time (hours)", min_value=0.0, max_value=720.0, value=12.0, step=.5)
            satisfaction = c3.slider("Satisfaction score", min_value=1, max_value=5, value=3)
            logins = c1.number_input("App logins in 30 days", min_value=0, max_value=500, value=15)
            days = c2.number_input("Days since last purchase", min_value=0, max_value=3650, value=30)
            discount = c3.number_input("Discount usage (%)", min_value=0.0, max_value=100.0, value=30.0, step=1.0)
            failures = c1.number_input("Payment failures in 90 days", min_value=0, max_value=100, value=1)
            submitted = st.form_submit_button("Predict churn", type="primary")
        payload = {"Age_Group":age, "Region":region, "Customer_Segment":segment,
                   "Tenure_Months":tenure, "Monthly_Spend_INR":spend,
                   "Transactions_90D":transactions, "Support_Tickets_90D":tickets,
                   "Avg_Response_Hours":response, "Satisfaction_Score":satisfaction,
                   "App_Logins_30D":logins, "Days_Since_Last_Purchase":days,
                   "Discount_Usage_Pct":discount, "Payment_Failures_90D":failures}
    if submitted:
        result = predict_one(payload)
        if "error" in result:
            st.error(result["error"])
        else:
            c1, c2, c3 = st.columns(3)
            c1.metric("Model classification", result["predicted_class"])
            c2.metric("Estimated churn score", f"{result['probability_score']:.1%}")
            c3.metric("Heuristic risk band", result["risk_band"])
            st.caption("The classification uses a 0.50 threshold. Risk bands are separate descriptive bands anchored to dataset prevalence; they are not calibrated business thresholds.")
            st.subheader("Suggested retention actions")
            for action in suggest_retention_actions(payload):
                st.write(f"- {action}")
            try:
                record_id = save_prediction(payload, result)
                st.success(f"Prediction saved to local history (record #{record_id}).")
            except Exception as exc:
                st.error(f"Prediction completed but could not be saved to SQLite: {exc}")

elif page == "Prediction History":
    st.title("Prediction History")
    try:
        history = get_prediction_history(200)
        if history:
            st.dataframe(pd.DataFrame(history), use_container_width=True, hide_index=True)
        else:
            st.info("No predictions have been recorded yet. Run a prediction first.")
    except Exception as exc:
        st.error(f"Could not read SQLite prediction history: {exc}")

elif page == "Model Performance":
    st.title("Model Performance and Limitations")
    metrics_path = ARTIFACTS_DIR / "metrics.json"
    if not metrics_path.exists():
        st.error("Model evaluation has not been generated. Run python -m src.train from the project folder.")
        st.stop()
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    st.write(f"**Selected model:** {metrics['selected_model']}")
    st.write(f"**Selection method:** {metrics['selection_metric']}")
    st.subheader("Cross-validation results (training split only)")
    cv_df = pd.DataFrame(metrics["cross_validation"]["results"]).T.reset_index(names="Model")
    st.dataframe(cv_df, use_container_width=True, hide_index=True)
    st.subheader("Held-out test set metrics")
    test = metrics["held_out_test_metrics"]
    if test["roc_auc"] < 0.60:
        st.warning("The current model has weak discrimination on the held-out test set (ROC-AUC below 0.60). Treat predictions as an academic demonstration only; do not use them for real customer decisions.")
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Accuracy", f"{test['accuracy']:.3f}")
    c2.metric("Precision", f"{test['precision']:.3f}")
    c3.metric("Recall", f"{test['recall']:.3f}")
    c4.metric("F1 score", f"{test['f1']:.3f}")
    c5.metric("ROC-AUC", f"{test['roc_auc']:.3f}")
    st.write("**Majority-class baseline:**", metrics["majority_class_baseline"])
    st.write("**Confusion matrix** (rows = actual; columns = predicted; order retained, churned):")
    cm = test["confusion_matrix"]
    st.dataframe(pd.DataFrame(cm, index=["Actual retained", "Actual churned"], columns=["Predicted retained", "Predicted churned"]), use_container_width=True)
    st.subheader("Permutation importance")
    imp = pd.DataFrame(metrics["permutation_importance_on_test"])
    st.plotly_chart(px.bar(imp.sort_values("importance_mean"), x="importance_mean", y="feature", orientation="h",
                           error_x="importance_std", title="Permutation importance (F1 decrease when shuffled)"), use_container_width=True)
    st.info(metrics["probability_caveat"])

else:
    st.title("Project Information")
    st.markdown("""
    **Project:** AI-Powered Customer Intelligence and Retention Platform  
    **Project ID:** BCA-S6-MAJOR-AI-001  
    **Programme:** BCA · **Semester:** 6 · **Project type:** Major Project  
    **Technology:** Python, Pandas, scikit-learn, Streamlit, Plotly, SQLite and Docker  
    **Data:** Anonymised university-supplied customer dataset.  

    This prototype is intended for academic analysis and decision support. It does not guarantee that a customer will churn and should not be used as the sole basis for customer treatment.
    """)
