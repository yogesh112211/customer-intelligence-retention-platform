# Running the project on Windows

These instructions use PowerShell.

## 1. Get the files ready

You need:

- Python 3.11 (64-bit).
- This repository downloaded or cloned to your computer.
- The customer Excel workbook supplied by the university.

The Excel workbook is not stored on GitHub. Place it here:

`data/raw/Client_Data_Set.xlsx`

Check that the workbook has a worksheet called `Customer Data`.

## 2. Install the packages

Open PowerShell in the project folder and run:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 3. Train the model

Run:

```powershell
.\.venv\Scripts\python.exe -m src.train
```

This command reads the workbook, checks the customer records, trains and compares the models, and saves the selected model and its results in the `artifacts` folder.

## 4. Run the tests

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Train the model before running the tests because some tests use the saved model files.

## 5. Open the application

```powershell
.\.venv\Scripts\python.exe -m streamlit run app/main.py
```

Open the local URL printed in the terminal. It is normally http://localhost:8501.

## 6. Check the main pages

After the application opens, check these pages:

1. Executive Overview
2. Customer Explorer
3. Churn Prediction
4. Prediction History
5. Model Performance

Try the filters and make a test prediction. Check that the prediction is added to the history page.

Take screenshots only after running the application. Do not use sample images as proof that a feature works.

## Model limitation

The saved test results are not strong. The ROC-AUC is 0.5579 and the F1-score is 0.4073. The model can identify some churn cases, but its predictions are not reliable enough for real business use. The probability scores are also not calibrated.

## If something goes wrong

Keep the full error message from PowerShell. Check that the Excel workbook is in the correct folder and that its sheet is named `Customer Data`. Avoid changing several files at once when trying to fix an error.
