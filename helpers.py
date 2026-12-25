import json
import sqlite3
from datetime import datetime
import pandas as pd

DATA_FILE = "data/Client_Data_Set.xlsx"
DB_FILE = "history.db"

CAT_COLS = ["Age_Group", "Region", "Customer_Segment"]
NUM_COLS = ["Tenure_Months", "Monthly_Spend_INR", "Transactions_90D", "Support_Tickets_90D",
            "Avg_Response_Hours", "Satisfaction_Score", "App_Logins_30D",
            "Days_Since_Last_Purchase", "Discount_Usage_Pct", "Payment_Failures_90D"]


def load_data(path=DATA_FILE):
    df = pd.read_excel(path, sheet_name="Customer Data")
    # the sheet has some note rows at the bottom, so keep only real IDs like C00001
    df = df[df["Customer_ID"].astype(str).str.match(r"^C\d{5}$")].copy()
    df[NUM_COLS] = df[NUM_COLS].apply(pd.to_numeric)
    df["Churned"] = df["Churned"].str.strip().str.lower()
    return df.reset_index(drop=True)


def check_input(row):
    for col in CAT_COLS + NUM_COLS:
        if col not in row:
            return col + " is missing"
    for col in NUM_COLS:
        if row[col] < 0:
            return col + " cannot be negative"
    if not 1 <= row["Satisfaction_Score"] <= 5:
        return "Satisfaction score must be from 1 to 5"
    if row["Discount_Usage_Pct"] > 100:
        return "Discount cannot be more than 100"
    return None


def suggestions(row):
    tips = []
    if row["Payment_Failures_90D"] >= 2:
        tips.append("Help the customer fix payment problems")
    if row["Satisfaction_Score"] <= 2:
        tips.append("Call the customer to find out why they are unhappy")
    if row["Days_Since_Last_Purchase"] >= 90:
        tips.append("Send a reminder or offer")
    if row["Support_Tickets_90D"] >= 5:
        tips.append("Check for unsolved support tickets")
    if row["App_Logins_30D"] <= 5:
        tips.append("Show the customer how to use the app")
    if row["Tenure_Months"] <= 6:
        tips.append("Check in, since this is a new customer")
    return tips or ["No special action needed"]


def save_prediction(row, result, score, path=DB_FILE):
    con = sqlite3.connect(path)
    con.execute("CREATE TABLE IF NOT EXISTS history (time TEXT, inputs TEXT, result TEXT, score REAL)")
    con.execute("INSERT INTO history VALUES (?, ?, ?, ?)",
                (datetime.now().isoformat(timespec="seconds"), json.dumps(row), result, score))
    con.commit()
    con.close()


def get_history(path=DB_FILE):
    con = sqlite3.connect(path)
    con.execute("CREATE TABLE IF NOT EXISTS history (time TEXT, inputs TEXT, result TEXT, score REAL)")
    df = pd.read_sql("SELECT * FROM history ORDER BY time DESC", con)
    con.close()
    return df
