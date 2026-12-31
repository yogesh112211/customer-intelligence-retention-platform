# how I tested this

I ran the Python tests with:

```bash
python -m pytest -v
```

The test run recorded for this project was **10 passed, 0 failed**. The tests are in `test_project.py`. They check normal input, a few invalid values, the suggestion rules and saving prediction history to a temporary SQLite database.

## app checks I did

These were checked with Streamlit AppTest, not by manually clicking around in a real browser.

| What I tried | What happened |
|---|---|
| Open overview | Showed 2,200 customers |
| Check churn totals | 643 churned and 1,557 stayed |
| Filter Region to East | Showed 439 customers |
| Predict with default inputs | Showed "Likely to stay", score 0.43, and saved it |
| Set satisfaction to 9 | Input error was shown |
| Open model results | Tables appeared without an AppTest error |

## model score

Logistic Regression was selected. The test scores were:

- Accuracy: 55.7%
- Precision: 33.5%
- Recall: 51.9%
- F1: 40.7%
- ROC-AUC: 0.56

The model is weak, especially for making reliable individual predictions. This is something I still need to work on.

## not checked yet

- Docker build and run (Docker was not available during testing)
- Manual testing in a normal browser
- How it behaves with many users at the same time

These are the checks I managed to do. It is not a full testing report.
