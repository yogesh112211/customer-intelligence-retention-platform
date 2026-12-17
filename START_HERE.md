# Start Here — Windows Setup

## Before starting

1. Install Python 3.11 (64-bit) and enable the Python launcher.
2. Clone or download this repository.
3. Obtain the university-provided customer workbook through your LMS. It is deliberately not stored in this public repository.
4. Place the workbook at data/raw/Client_Data_Set.xlsx. It must contain the Customer Data worksheet.

## Install dependencies and train

Open PowerShell in the project folder and run:

~~~powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.train
~~~

Training loads and validates the data, compares four classifiers with stratified five-fold cross-validation on the training split, selects by mean F1, and evaluates once on a separate holdout split. It writes the model and evaluation report into artifacts.

## Run automated tests

~~~powershell
.\.venv\Scripts\python.exe -m pytest -v
~~~

Tests that depend on trained artifacts require the training command to have completed first.

## Start the application

~~~powershell
.\.venv\Scripts\python.exe -m streamlit run app/main.py
~~~

Open the local URL shown by Streamlit, normally http://localhost:8501.

## Manual checks

1. Executive Overview: confirm the dataset totals and churn rate.
2. Customer Explorer: filter by region, segment and churn outcome.
3. Churn Prediction: submit a customer record and inspect the result.
4. Prediction History: confirm the new prediction is stored in SQLite.
5. Model Performance: inspect cross-validation, holdout metrics and the confusion matrix.

Capture screenshots only after a real local browser run. A screenshot of a mock-up is not evidence that the application works.

## Important model limitation

The saved evaluation run has weak churn discrimination (ROC-AUC 0.5579; F1 0.4073) and poorly calibrated raw probability scores. This is an academic demonstration, not a production-ready churn model. Do not present it as highly accurate or use it as the sole basis for decisions about real customers.

## Troubleshooting

If a command fails, save the complete terminal output. Do not remove failing tests or change multiple files at once just to obtain a green test result.
