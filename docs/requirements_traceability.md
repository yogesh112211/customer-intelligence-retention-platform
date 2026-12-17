# Requirements Traceability

| ID | Requirement | Implementation | Verification |
|---|---|---|---|
| FR-01 | Display core customer KPIs | Executive Overview | TC-06; manual TC-18 |
| FR-02 | Analyse churn by region and segment | Analytics and Segmentation pages | TC-07, TC-08; manual review |
| FR-03 | Explore and filter customer records | Customer Explorer | Manual TC-19 |
| FR-04 | Accept customer features and predict churn | Prediction page and src/predict.py | TC-09, TC-10, TC-15; manual TC-20 |
| FR-05 | Provide retention suggestions | src/recommendations.py | TC-11; manual TC-20 |
| FR-06 | Store and display prediction history | src/database.py and Prediction History page | TC-12; manual TC-21 |
| FR-07 | Display model evaluation | Model Performance page | TC-13, TC-14; manual TC-22 |
| NFR-01 | Reproducible model training | Fixed seed, stratified split and CV | Model metadata |
| NFR-02 | Avoid test-set selection leakage | CV on training split; single held-out evaluation | Review of src/train.py and saved metrics |
| NFR-03 | Validate user input | src/predict.py | TC-09, TC-10 |
| NFR-04 | Persist prediction history | SQLite | TC-12 |
| NFR-05 | Container packaging | Dockerfile and Compose | File test; manual TC-23 remains pending |
| NFR-06 | Avoid false claims about predictions | Probability caveat and heuristic labels | UI review and model card |
