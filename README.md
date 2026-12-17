# Customer Intelligence and Retention Platform

BCA Semester 6 major project prototype for customer analytics and churn-risk exploration.

## Overview

This project analyses an anonymised customer dataset, explores churn patterns, trains and evaluates classification models, provides a Streamlit interface for customer-level predictions, and records prediction history in SQLite.

## Features

- Customer KPI dashboard and exploratory charts
- Region, segment and age-group churn comparisons
- Filterable customer explorer
- Churn prediction using a scikit-learn preprocessing/model pipeline
- Rule-based retention suggestions (separate from model explanations)
- SQLite prediction history
- Model cross-validation and held-out evaluation
- Docker packaging

## Dataset setup

The university-provided Excel workbooks are not included in this public repository. Place the primary workbook at:

`data/raw/Client_Data_Set.xlsx`

The application reads the `Customer Data` worksheet, retains customer rows with IDs matching the `C00001` format, excludes footer/instruction rows, and validates the expected fields.

The supplied customer table contains 2,200 records and 15 original columns: 643 marked churned and 1,557 retained (29.23% churn). These are descriptive statistics for this supplied dataset, not estimates for a wider population.

## Windows setup

Python 3.11 is recommended.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m src.train
pytest -v
streamlit run app/main.py
```

Open the local URL printed by Streamlit, normally http://localhost:8501.

Alternatively, run `run_windows.bat` after placing the workbook in the expected location.

## Docker

```bash
docker compose up --build
```

Then open http://localhost:8501. The container build trains the model and stores runtime SQLite data in a named volume.

## Machine-learning workflow

1. Create a stratified 80/20 train/test split with a fixed random seed.
2. Compare Logistic Regression, Decision Tree, Random Forest and Gradient Boosting using stratified five-fold cross-validation on the training split only.
3. Select the model by mean cross-validated F1.
4. Fit the selected pipeline on the full training split.
5. Evaluate once on the untouched test split and report accuracy, precision, recall, F1, ROC-AUC, Brier score and confusion matrix.
6. Compare results with a majority-prior baseline.

## Current model limitations

The checked-in evaluation report describes one reproducible split. The selected model has weak discrimination (held-out ROC-AUC 0.5579 and F1 0.4073). Its raw probability scores are not well calibrated; risk bands are presentation heuristics anchored to the observed churn prevalence. The app presents predictions as decision-support estimates, not guaranteed outcomes. Do not describe this model as highly accurate or production-ready.

For a fresh run, execute `python -m src.train` locally and inspect `artifacts/metrics.json`.

## Project structure

```text
app/          Streamlit application
src/          Data loading, analytics, training, prediction and database modules
tests/        Automated tests
scripts/      Reproducible analysis script
docs/         Architecture, analysis, requirements and test documentation
artifacts/    Metrics and generated model outputs
data/raw/     Local source workbook (not committed)
```

## Testing and evidence

Run `pytest -v` after training the model. The tests check the dataset audit, KPI calculations, aggregation, input validation, prediction behaviour, retention suggestions and SQLite persistence.

A passing automated suite does not replace manual UI and Docker checks. Capture screenshots only after running the app locally; do not use mock-ups as evidence of successful execution. See `PROJECT_STATUS.md` for the current verification boundaries.

## University workbook

Use the university's official Student Project Workbook as the final submission template. The documents in `docs/` help organise evidence and map work to the workbook activities; they do not replace the official workbook. Complete workbook answers and declarations based on work you have actually performed and verified.

## AI and external assistance

AI tools were used as development aids during parts of this project. The student remains responsible for reviewing, understanding, testing and explaining the code and results. Follow the university's academic-integrity and AI-use policy and make any required disclosure.

## Licence

No licence is granted for redistribution. Obtain permission for any third-party or university-provided materials before redistributing them.
