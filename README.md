# Customer Churn Prediction

My BCA 6th semester major project. Churn means a customer stops using a company's service. The app shows which groups of customers leave more and tries to predict if a customer may leave.

I used Python, pandas, scikit-learn, Streamlit and SQLite. I took help from AI tools for parts of the code and documentation.

## Data

The dataset (2,200 customers) is from the university so I have not uploaded it. Put `Client_Data_Set.xlsx` in the `data` folder.

## How to run

    pip install -r requirements.txt
    python train.py
    streamlit run app.py

Tests: `python -m pytest` (results in TESTING.md)

Docker (run train.py first):

    docker build -t churn .
    docker run -p 8501:8501 churn

## Files

- `train.py` compares 4 models and saves the best one
- `app.py` the web app
- `helpers.py` loading data, input checks, suggestions, saving history
- `test_project.py` small tests
- `TESTING.md` what was tested

## Results

Logistic Regression was selected. On test data: accuracy 55.7%, precision 33.5%, recall 51.9%, ROC-AUC 0.56.

This is weak, only a little better than guessing. Always saying "will stay" gets 70.7% accuracy but finds no churned customers. The suggestions are simple if-else rules, not from the model.
