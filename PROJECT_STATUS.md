# Project Build and Verification Status

The following checks were performed in the project build environment. Local browser and Docker checks remain the student's responsibility because the build environment did not have Streamlit or Docker available.

| Item | Status | Evidence / limitation |
|---|---|---|
| Original customer workbook inspected | Complete | Supplied source workbook reviewed |
| Valid customer rows filtered | Complete | 2,200 rows, 15 original fields, no missing cells or duplicate IDs |
| Descriptive analysis | Complete | EDA summary and analysis documentation |
| Four model candidates compared | Complete | Training output and metrics report |
| CV model selection on training split | Complete | Five-fold stratified CV; test set not used to select model |
| Single held-out evaluation | Complete | Separate 20% test split |
| Trained scikit-learn pipeline | Generated locally during build | Model binary is not checked into this repository; retrain locally |
| Prediction function and validation | Complete | Included in the automated test suite |
| SQLite persistence | Complete at module/unit-test level | SQLite insert/read round-trip test passed |
| Streamlit application source | Implemented | Python source compiled; local browser workflow not run in build environment |
| Automated tests | Passed in build environment | 17 tests passed; see docs/automated_test_results.txt |
| Dockerfile / Compose | Written | Docker image build and container run remain unverified |
| Manual browser UI validation | Pending | Must be run on the student's computer |
| Docker launch validation | Pending | Must be run where Docker is installed |
| Genuine application screenshots | Pending | Capture after local browser launch |
| Official university workbook | Pending | Complete the university's exact workbook after manual checks |

## Current machine-learning results

- Selected model: Logistic Regression.
- Selection: highest mean F1 over five stratified folds on the training split only.
- Held-out accuracy: 0.5568.
- Held-out precision: 0.3350.
- Held-out recall: 0.5194.
- Held-out F1: 0.4073.
- Held-out ROC-AUC: 0.5579.
- Held-out Brier score: 0.2471.
- Majority-prior baseline accuracy: 0.7068; churn recall: 0.0000; F1: 0.0000; Brier score: 0.2072.

The model detects some churn cases but has weak ranking performance and poorly calibrated raw probability scores. The limitations must be stated in the workbook and demonstration.
