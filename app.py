import json
import joblib
import pandas as pd
import streamlit as st

from helpers import (CAT_COLS, NUM_COLS, check_input, get_history, load_data,
                     save_prediction, suggestions)

st.title("Customer Churn Project")
df = load_data()
df["churn_flag"] = (df["Churned"] == "yes").astype(int)

page = st.sidebar.radio("Page", ["Overview", "Customers", "Predict", "Model results"])

if page == "Overview":
    total = len(df)
    churned = df["churn_flag"].sum()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Customers", total)
    c2.metric("Churned", churned)
    c3.metric("Stayed", total - churned)
    c4.metric("Churn rate", f"{churned / total:.1%}")
    for col in ["Region", "Customer_Segment", "Age_Group"]:
        st.subheader("Churn rate (%) by " + col.replace("_", " "))
        st.bar_chart(df.groupby(col)["churn_flag"].mean() * 100)

elif page == "Customers":
    view = df
    for col in ["Region", "Customer_Segment", "Churned"]:
        choice = st.selectbox(col, ["All"] + sorted(df[col].unique()))
        if choice != "All":
            view = view[view[col] == choice]
    st.write(len(view), "customers")
    st.dataframe(view.drop(columns="churn_flag"))

elif page == "Predict":
    row = {}
    for col in CAT_COLS:
        row[col] = st.selectbox(col, sorted(df[col].unique()))
    for col in NUM_COLS:
        row[col] = st.number_input(col, min_value=0, value=int(df[col].median()))
    if st.button("Predict"):
        error = check_input(row)
        if error:
            st.error(error)
        else:
            model = joblib.load("model.pkl")
            score = float(model.predict_proba(pd.DataFrame([row]))[0, 1])
            result = "May churn" if score >= 0.5 else "Likely to stay"
            st.write(f"**{result}** (model score {score:.2f})")
            st.caption("The model is weak, so don't trust this much.")
            for tip in suggestions(row):
                st.write("-", tip)
            save_prediction(row, result, score)
    st.subheader("Past predictions")
    st.dataframe(get_history())

else:
    with open("results.json") as f:
        res = json.load(f)
    st.write("Model used:", res["model"])
    st.write("F1 score in cross validation")
    st.table(pd.Series(res["cv_f1"], name="F1"))
    st.write("Test data scores")
    st.table(pd.Series(res["test"], name="score"))
    st.write("Confusion matrix")
    st.table(pd.DataFrame(res["confusion_matrix"], index=["Actually stayed", "Actually churned"],
                          columns=["Predicted stay", "Predicted churn"]))
    st.write("Which columns mattered")
    st.bar_chart(pd.Series(res["importance"]))
