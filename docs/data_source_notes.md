# Data Source Notes

The project was supplied with three Excel workbooks.

- Client Data Set: primary anonymised customer table used for descriptive analytics and model training.
- Competitor Alpha: inspect the actual workbook before use; the supplied copy functions as a data dictionary/supporting reference, not a row-level competitor customer dataset.
- Competitor Beta: the supplied copy contains project templates such as requirements, test cases and model evaluation sheets; it is not treated as competitor customer transaction data.

The public repository does not contain the source workbooks. Add the primary customer workbook locally under data/raw/ and do not redistribute university-provided materials without permission.

The current primary customer table audit is: 2,200 customer records, 15 original columns, zero missing values, zero duplicate customer IDs, 643 churned and 1,557 retained (29.23% churn).
