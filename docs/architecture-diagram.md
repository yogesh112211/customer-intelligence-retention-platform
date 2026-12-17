# Architecture Diagram

~~~mermaid
flowchart TD
    A[University customer workbook] --> B[Data loading and validation]
    B --> C[Exploratory analytics and KPI calculations]
    B --> D[Feature preparation pipeline]
    D --> E[Stratified train/test split]
    E --> F[Training-only cross-validation]
    F --> G[Selected classifier]
    G --> H[Held-out evaluation and model artifacts]
    C --> I[Streamlit application]
    H --> I
    I --> J[Customer dashboard and segmentation]
    I --> K[Customer churn prediction]
    I --> L[Rule-based retention suggestions]
    K --> M[SQLite prediction history]
~~~

The original workbook is loaded locally and is not stored in the public repository. The model-training pipeline excludes the customer identifier and churn outcome from the input features.
