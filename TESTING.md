# Testing

Run on 25 December 2026 with Python 3.12.3, on the university dataset. These runs were done with an AI assistant (Claude).

## Automated tests (`python -m pytest -v`)

10 passed, 0 failed. They cover input checks, suggestions and prediction history.

## App checks (Streamlit AppTest, not a real browser)

| Check | Result |
|---|---|
| Overview totals | 2200 customers, 643 churned, 1557 stayed, 29.2% |
| Region filter set to East | 439 customers, all East |
| Predict with default values | "Likely to stay", score 0.43, saved to history |
| Satisfaction score set to 9 | error message shown |
| Model results page | 3 tables, no errors |

## Model on test data

Logistic Regression: accuracy 55.7%, precision 33.5%, recall 51.9%, F1 40.7%, ROC-AUC 0.56. This is weak.

## Not tested

- Docker build (Docker was not available)
- Manual clicking in a browser
- Many users at once
