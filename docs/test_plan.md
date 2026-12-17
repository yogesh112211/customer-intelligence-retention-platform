# Test Plan

Automated tests are in tests/test_project.py.

| ID | Area | Expected result |
|---|---|---|
| TC-01 | Dataset loading | Exactly 2,200 valid customer rows load |
| TC-02 | Schema | All 15 original fields are retained |
| TC-03 | Footer filtering | Only IDs matching C plus five digits remain |
| TC-04 | Data quality | No missing values or duplicate customer IDs |
| TC-05 | Target distribution | 643 churned and 1,557 retained |
| TC-06 | KPI calculation | KPI counts and rates reconcile independently |
| TC-07 | Segment aggregation | Segment totals reconcile to the dataset |
| TC-08 | Region aggregation | Region totals reconcile to the dataset |
| TC-09 | Input validation | Valid customer feature payload is accepted |
| TC-10 | Input validation | Invalid categories and out-of-range values are rejected |
| TC-11 | Retention suggestions | Multiple matching rules produce action suggestions |
| TC-12 | SQLite | Prediction record can be inserted and read back |
| TC-13 | Model artifacts | Trained model and metrics exist after training |
| TC-14 | Evaluation metrics | Reported metrics remain within numeric bounds |
| TC-15 | Prediction | Valid input yields a class, score and risk band |
| TC-16 | Risk bands | Band logic matches documented heuristic boundaries |
| TC-17 | Packaging | Streamlit app, Dockerfile, Compose and requirements files exist |

## Execution commands

~~~bash
python -m src.train
python -m pytest -v
python -m compileall -q src app tests scripts
~~~

## Manual UI tests still required on the student's computer

- TC-18: Open Executive Overview and reconcile dashboard totals against 2,200 / 643 / 1,557 / 29.23%.
- TC-19: Filter Customer Explorer by region, segment and churn outcome; verify the row count changes consistently.
- TC-20: Run a customer prediction and inspect the class, estimated score, heuristic risk band and recommendations.
- TC-21: Open Prediction History and verify the new record appears.
- TC-22: Open Model Performance and confirm CV results, held-out test metrics and confusion matrix render.
- TC-23: Run docker compose up --build and confirm the app responds at http://localhost:8501.

Manual UI and Docker tests must be recorded only after execution in a browser and Docker environment.
