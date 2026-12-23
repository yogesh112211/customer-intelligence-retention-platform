# AI-Powered Customer Intelligence and Retention Platform

This is a BCA Semester 6 project. It uses the customer dataset supplied for the project to study churn and show basic customer information in a Streamlit application.

The application also includes a machine-learning model that estimates whether a customer may churn. It is a coursework prototype, not a finished business product.

## What the project does

- Shows the number of customers, churned customers and retained customers.
- Compares churn across regions and customer segments.
- Lets the user filter and view customer records.
- Accepts customer details and returns a churn prediction.
- Shows simple retention suggestions based on customer details.
- Saves prediction history in a local SQLite database.
- Displays model evaluation results.

## Dataset

The original Excel workbook is not included in this repository. It is provided through the university LMS.

Copy the workbook to:

`data/raw/Client_Data_Set.xlsx`

The workbook must contain a sheet named `Customer Data`.

The checked dataset contains 2,200 customer records. Out of these, 643 are marked as churned and 1,557 as retained. The churn rate is 29.23%.

## Software used

- Python
- Pandas
- scikit-learn
- Streamlit
- SQLite
- Docker

## Run on Windows

Python 3.11 is recommended. Open PowerShell in the project folder and run:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Put the Excel workbook in the location shown above. Then train the model:

```powershell
.\.venv\Scripts\python.exe -m src.train
```

Run the tests:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Start the application:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app/main.py
```

Streamlit will show a local address. Open that address in a browser. It is usually http://localhost:8501.

More detailed steps are in [START_HERE.md](START_HERE.md).

## Main folders

- `app/` contains the Streamlit application.
- `src/` contains the data, analytics, model and prediction code.
- `tests/` contains automated tests.
- `docs/` contains project notes and diagrams.
- `artifacts/` stores model metrics and generated files.
- `data/raw/` is where the Excel workbook should be placed.

## Model results and limitations

The saved evaluation run selected Logistic Regression. Its results on the held-out test data were:

| Metric | Result |
|---|---:|
| Accuracy | 55.68% |
| Precision | 33.50% |
| Recall | 51.94% |
| F1-score | 40.73% |
| ROC-AUC | 55.79% |

These results are limited. The model is only slightly better than random at ranking churn risk, and its probability scores have not been calibrated. The majority-class baseline has higher accuracy because most customers in the dataset did not churn, but it does not identify churned customers.

The risk labels shown in the application are simple display bands. They are not validated business thresholds. The model should not be used to make real customer decisions.

## Project status

The code and automated tests were checked in the project build environment. Running the application in a local browser, checking Docker and taking screenshots still need to be done on the student's computer. See [PROJECT_STATUS.md](PROJECT_STATUS.md).

## AI assistance

AI tools assisted with parts of the project code and documentation. The code and results need to be reviewed and understood by the student. Any disclosure required by the university's academic-integrity rules should be followed.
