# System Architecture

## Component overview

University-provided XLSX
  -> Data loader and validation (Pandas)
  -> Exploratory analytics and KPI summaries
  -> Feature selection and preprocessing pipeline
  -> Stratified train/test split
  -> Training-only five-fold cross-validation
  -> Selected classifier fitted on the full training split
  -> Held-out test evaluation and model artifacts
  -> Streamlit application
      -> Dashboard and customer/segment analytics
      -> Customer prediction
      -> Rule-based retention suggestions
      -> SQLite prediction history
      -> Model performance view

## Main modules

- src/data_loader.py: reads the Customer Data worksheet, removes non-customer footer rows based on the customer ID pattern, validates columns, missing values, duplicate IDs and target labels.
- src/analytics.py: calculates KPIs and churn by group.
- src/modeling.py: builds preprocessing and classifier pipelines.
- src/train.py: compares classifiers using stratified cross-validation on training data only, selects by mean F1, fits on the full training split and evaluates once on an untouched holdout split.
- src/predict.py: validates form input and applies the saved model. It distinguishes the binary class threshold from descriptive risk bands.
- src/recommendations.py: provides rule-based action suggestions, not purported model explanations.
- src/database.py: stores anonymised prediction feature values and outcomes in a local SQLite database.
- app/main.py: Streamlit user interface.

## Data flow and leakage controls

Customer_ID and Churned are not included in the model feature matrix. The target is Churned_Binary (Yes=1, No=0). Preprocessing is fitted inside a scikit-learn Pipeline during cross-validation. Candidate selection uses only the training split. The held-out test split is not used for selecting the model or thresholds.

## Storage and security

The original Excel files are not committed to this public repository. Place the primary workbook under data/raw/. Model files and metrics are written to artifacts/. Prediction history is stored in data/runtime/predictions.db. The application stores feature inputs and prediction results, not customer IDs for manually entered records. The supplied data is anonymised and the prototype is intended for academic use.

## Packaging

The Docker image installs requirements, copies the project and trains the model during image build. Docker Compose persists the SQLite runtime directory using a named volume and does not mount an empty host artifacts directory over the model artifacts in the image.
