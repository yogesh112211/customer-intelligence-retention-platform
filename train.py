import json
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

from helpers import CAT_COLS, NUM_COLS, load_data

df = load_data()
X = df[CAT_COLS + NUM_COLS]
y = (df["Churned"] == "yes").astype(int)

# 80% for training, 20% kept aside for testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

# class_weight="balanced" because far fewer customers churned than stayed
models = {
    "Logistic Regression": LogisticRegression(max_iter=2000, class_weight="balanced"),
    "Decision Tree": DecisionTreeClassifier(max_depth=5, min_samples_leaf=15,
                                            class_weight="balanced", random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=300, min_samples_leaf=5,
                                            class_weight="balanced_subsample", random_state=42),
    "Gradient Boosting": GradientBoostingClassifier(learning_rate=0.05, max_depth=2, random_state=42),
}


def make_pipeline(model):
    prep = ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), CAT_COLS),
        ("num", StandardScaler(), NUM_COLS),
    ])
    return Pipeline([("prep", prep), ("model", model)])


cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
cv_scores = {}
for name, model in models.items():
    scores = cross_val_score(make_pipeline(model), X_train, y_train, cv=cv, scoring="f1")
    cv_scores[name] = round(float(scores.mean()), 4)
    print(name, cv_scores[name])

best = max(cv_scores, key=cv_scores.get)
pipe = make_pipeline(models[best])
pipe.fit(X_train, y_train)

pred = pipe.predict(X_test)
proba = pipe.predict_proba(X_test)[:, 1]
imp = permutation_importance(pipe, X_test, y_test, scoring="f1", n_repeats=10, random_state=42)

results = {
    "model": best,
    "cv_f1": cv_scores,
    "test": {
        "accuracy": accuracy_score(y_test, pred),
        "precision": precision_score(y_test, pred, zero_division=0),
        "recall": recall_score(y_test, pred),
        "f1": f1_score(y_test, pred),
        "roc_auc": roc_auc_score(y_test, proba),
    },
    "confusion_matrix": confusion_matrix(y_test, pred).tolist(),
    "importance": dict(zip(X.columns, imp.importances_mean.tolist())),
}
print(results["test"])

joblib.dump(pipe, "model.pkl")
with open("results.json", "w") as f:
    json.dump(results, f, indent=2)
