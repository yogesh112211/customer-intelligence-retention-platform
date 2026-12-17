# Requirements Specification

## Functional requirements

- FR-01 — Customer KPI dashboard: display total customers, churned customers, retained customers, churn rate and retention rate calculated from the validated dataset.
- FR-02 — Churn analytics: provide churn comparisons across customer segment, region and age group.
- FR-03 — Customer exploration: allow filtering and inspection of customer records using region, segment and churn outcome.
- FR-04 — Churn prediction: accept required customer attributes and use a saved trained classifier pipeline to return a predicted class and estimated model score.
- FR-05 — Retention suggestions: display transparent rule-based actions related to selected customer signals.
- FR-06 — Prediction history: persist successful prediction requests and results in SQLite and provide a history view.
- FR-07 — Model evaluation: present cross-validation results, held-out test metrics, a confusion matrix and feature permutation importance.

## Non-functional requirements

- NFR-01 — Reproducibility: training uses fixed random seeds and records its split and cross-validation methodology.
- NFR-02 — Evaluation integrity: model selection uses training data only; final performance is reported on an untouched held-out test set.
- NFR-03 — Input validation: invalid categories, missing fields and out-of-range numeric values are rejected with understandable messages.
- NFR-04 — Maintainability: data loading, analytics, modelling, prediction, recommendations, database operations and UI are separated into modules.
- NFR-05 — Portability: the prototype can run locally on a supported Python installation and is packaged with Docker.
- NFR-06 — Responsible interpretation: predictions are decision support; heuristic suggestions and risk-band display rules are not represented as causal findings or calibrated guarantees.
