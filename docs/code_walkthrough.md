# Code walkthrough

This note explains where the main parts of the project are located.

## When the project starts

The application starts from `app/main.py`. Streamlit creates the pages and shows the customer information. The application first calls the data loader so that it can use the checked customer records.

## Loading the Excel file

The code in `src/data_loader.py` reads the `Customer Data` worksheet. It checks that the required columns exist, keeps customer IDs in the expected format, checks missing values and duplicate IDs, and converts the churn answer into 1 or 0.

## Calculating customer information

The functions in `src/analytics.py` calculate totals, churn rate, retention rate and group comparisons. The churn rate is:

`churned customers / total customers × 100`

These calculations describe the supplied dataset. They do not show that one customer characteristic causes churn.

## Training the model

The training code is in `src/train.py`.

The data is divided into 80% training data and 20% test data. The split is stratified so that the churn and retained proportions are kept similar in both parts.

The project compares Logistic Regression, Decision Tree, Random Forest and Gradient Boosting. It uses five-fold cross-validation on the training part to select the model with the highest mean F1-score. The selected model is then evaluated on the test data.

The current saved run selected Logistic Regression. Its F1-score was 0.4073 and its ROC-AUC was 0.5579. These results are limited and should be explained honestly.

## Making a prediction

The prediction page collects customer details. The function in `src/predict.py` checks the values and sends them to the saved model. The model returns a predicted class and an estimated score.

The Low, Medium and High risk labels are simple display groups. They are not calibrated probabilities or proven business thresholds.

## Retention suggestions

The function in `src/recommendations.py` checks a few customer values and returns suggestions. For example, a high number of payment failures can lead to a suggestion to review payment support.

These are written rules. They are separate from the machine-learning prediction.

## Saving prediction history

The functions in `src/database.py` save prediction details in a local SQLite database. The application reads this database to show previous predictions.

## Running checks

Automated tests are in `tests/test_project.py`. Run them after training the model:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

The automated tests do not replace checking the application in a browser or testing the Docker setup.
