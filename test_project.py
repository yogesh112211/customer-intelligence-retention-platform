from helpers import check_input, get_history, save_prediction, suggestions

customer = {"Age_Group": "25-34", "Region": "East", "Customer_Segment": "Value",
            "Tenure_Months": 12, "Monthly_Spend_INR": 3000, "Transactions_90D": 8,
            "Support_Tickets_90D": 2, "Avg_Response_Hours": 10, "Satisfaction_Score": 3,
            "App_Logins_30D": 15, "Days_Since_Last_Purchase": 30,
            "Discount_Usage_Pct": 30, "Payment_Failures_90D": 0}


def test_good_input():
    assert check_input(customer) is None


def test_bad_score():
    assert check_input({**customer, "Satisfaction_Score": 9}) is not None


def test_payment_tip():
    tips = suggestions({**customer, "Payment_Failures_90D": 3})
    assert "Help the customer fix payment problems" in tips


def test_history(tmp_path):
    db = tmp_path / "test.db"
    save_prediction(customer, "May churn", 0.6, db)
    assert len(get_history(db)) == 1


def test_missing_field():
    row = dict(customer)
    del row["Region"]
    assert check_input(row) == "Region is missing"


def test_negative_number():
    assert check_input({**customer, "Tenure_Months": -1}) is not None


def test_discount_over_100():
    assert check_input({**customer, "Discount_Usage_Pct": 120}) is not None


def test_no_tip_needed():
    assert suggestions(customer) == ["No special action needed"]


def test_low_satisfaction_tip():
    tips = suggestions({**customer, "Satisfaction_Score": 1})
    assert "Call the customer to find out why they are unhappy" in tips


def test_empty_history(tmp_path):
    assert get_history(tmp_path / "empty.db").empty
