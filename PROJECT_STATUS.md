# Project status

This file records what has been checked and what still needs to be tested on the student's computer.

## Completed in the build environment

- The university customer workbook was inspected.
- The data loader keeps 2,200 customer rows and removes worksheet footer rows.
- The data checks found no missing cells or duplicate customer IDs in those rows.
- The churn summary and charts were prepared.
- Four classification models were compared using five-fold cross-validation on the training data.
- The selected model was evaluated on a separate test set.
- The Streamlit application and prediction modules were written.
- The automated test suite passed: 17 tests.

## Still needs to be checked locally

- Open the Streamlit application in a browser and check each page.
- Try the customer filters.
- Submit a prediction and check the result.
- Confirm that the prediction appears in SQLite history.
- Check the model performance page.
- Build and run the Docker container.
- Take screenshots of the application after these checks.
- Complete the official university project workbook.

The build environment did not have Streamlit or Docker available, so the browser and Docker checks above have not been marked as complete.

## Saved model results

The current saved run selected Logistic Regression.

| Metric | Result |
|---|---:|
| Accuracy | 0.5568 |
| Precision | 0.3350 |
| Recall | 0.5194 |
| F1-score | 0.4073 |
| ROC-AUC | 0.5579 |
| Brier score | 0.2471 |

The confusion matrix is:

```
                 Predicted
                 Retain  Churn
Actual Retain      178    133
Actual Churn        62     67
```

The model has weak predictive performance. The majority-class baseline has 0.7068 accuracy but identifies no churned customers. The model should not be described as highly accurate or production-ready.

The model's probability scores have not been calibrated. The Low, Medium and High labels in the application are display bands based on the dataset churn rate, not tested business thresholds.

## Before submission

Update this file only after completing the local checks. Record what actually happened and do not mark a test as passed if it was not run.
