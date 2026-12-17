# Model Card

## Intended use

An academic prototype for demonstrating customer churn classification and decision-support analytics using the university-supplied anonymised dataset.

## Target and features

- Target: Churned (Yes=1, No=0).
- Model inputs: age group, region, customer segment, tenure, spending, transactions, support, response time, satisfaction, app logins, purchase recency, discount usage and payment failures.
- Excluded: Customer_ID (identifier) and the target label from input features.

## Training and selection protocol

- Stratified 80/20 train/test split; random seed 42.
- Candidate models: Logistic Regression, Decision Tree, Random Forest and Gradient Boosting.
- Selection: highest mean F1 across five stratified folds on the training split only.
- The selected model is refitted on the full training split and evaluated once on the untouched test split.

## Observed evaluation

See artifacts/metrics.json for the run-generated results. The current saved run selects Logistic Regression. Its held-out accuracy is 0.5568, precision 0.3350, recall 0.5194, F1 0.4073 and ROC-AUC 0.5579. This is weak discrimination: ROC-AUC is only slightly above 0.5 and should not be portrayed as production performance.

The majority-prior baseline accuracy is 0.7068 because most holdout customers are retained; however, that baseline predicts no churners and therefore has zero churn recall. The model Brier score is 0.2471 versus 0.2072 for a constant-prior baseline, reinforcing that raw scores should not be represented as calibrated probabilities.

## Probability interpretation

The predict_proba scores have not been independently calibrated. The Brier score is reported to make probability quality visible. The interface labels the value as an estimated model score and shows a caveat. Low/Medium/High risk bands are heuristic display buckets anchored to observed churn prevalence; they are not calibrated or validated business decision thresholds.

## Limitations

- Only 2,200 rows from one supplied anonymised dataset are available.
- Observational associations do not establish causes of churn.
- Performance is limited; ROC-AUC close to 0.5 means ranking quality is only slightly above random on this split.
- There is no evidence of temporal validation or external validation.
- Suggested retention actions are rules based on selected input values, not interventions proven to reduce churn.

## Appropriate use

Use for coursework demonstration and discussion. Do not deploy as the sole basis for decisions about real customers without stronger data, calibration, temporal/external validation, fairness review and a business cost analysis.
