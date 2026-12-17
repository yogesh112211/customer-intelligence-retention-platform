# Student Project Workbook — Activity Evidence Map

This is an implementation/evidence map, not a substitute for the university workbook. Complete the university's exact questions using actual execution evidence and the official workbook template.

| Activity | Project evidence |
|---|---|
| 1. Problem Definition & Scope | README.md; docs/functional_requirements.md |
| 2. Requirements Engineering | docs/functional_requirements.md; docs/requirements_traceability.md |
| 3. Dataset Understanding & Data Quality | src/data_loader.py; artifacts/eda_summary.json; docs/analysis_summary.md |
| 4. Exploratory Business Analytics | src/analytics.py; docs/analysis_summary.md |
| 5. Feature Preparation | src/modeling.py; src/config.py; docs/architecture.md |
| 6. Machine Learning Model Development | src/train.py; artifacts/metrics.json |
| 7. Model Evaluation & Interpretation | artifacts/metrics.json; artifacts/permutation_importance.csv; docs/model_card.md |
| 8. Software & Data Architecture | docs/architecture.md |
| 9. Application Prototype Development | app/main.py; genuine screenshots to be captured after local launch |
| 10. Cloud-Native Design & Packaging | Dockerfile; docker-compose.yml; docs/architecture.md |
| 11. Testing & Validation | tests/test_project.py; docs/test_plan.md; actual pytest output |
| 12. Final Demonstration & Recommendations | app pages; src/recommendations.py; docs/model_card.md; genuine demonstration screenshots |

Generated analysis figures can be recreated by running python -m scripts.generate_analysis after placing the source workbook in data/raw/.

Do not state that manual UI or Docker validation is complete until those steps have actually been performed.
