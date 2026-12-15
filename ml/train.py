
from pathlib import Path

import joblib
import pandas as pd

from sklearn.model_selection import GroupShuffleSplit
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    roc_auc_score,
    average_precision_score,
)

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "fraud_data.csv"
MODEL_PATH = ROOT / "models" / "fraud_model.pkl"

TARGET = "is_fraud"
GROUP = "user_id"

DROP = [
    TARGET,
    "transaction_id",
    GROUP,
    "transaction_time",
]


def main():

    print("Loading AegisCommerce fraud dataset...")

    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    df = pd.read_csv(DATA_PATH)

    if not set(DROP).issubset(df.columns):
        raise ValueError(
            f"Missing columns: {set(DROP) - set(df.columns)}"
        )

    if df[TARGET].isna().any():
        raise ValueError("Target column contains missing values.")

    X = df.drop(columns=DROP)
    y = df[TARGET].astype(int)
    groups = df[GROUP]

    if not y.isin([0, 1]).all():
        raise ValueError("is_fraud must contain only 0 and 1.")

    # Split by user to reduce user-level data leakage.
    splitter = GroupShuffleSplit(
        n_splits=1,
        test_size=0.20,
        random_state=42,
    )

    train_idx, test_idx = next(
        splitter.split(X, y, groups=groups)
    )

    X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
    y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

    cats = X.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    nums = X.select_dtypes(
        include=["number", "bool"]
    ).columns.tolist()

    prep = ColumnTransformer([
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            cats,
        ),
        ("numerical", "passthrough", nums),
    ])

    model = RandomForestClassifier(
        n_estimators=300,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1,
    )

    pipe = Pipeline([
        ("preprocessor", prep),
        ("model", model),
    ])

    print("Training transactions:", len(X_train))
    print("Testing transactions:", len(X_test))
    print("Training fraud cases:", int(y_train.sum()))
    print("Testing fraud cases:", int(y_test.sum()))

    print("\nTraining model...")

    pipe.fit(X_train, y_train)

    predictions = pipe.predict(X_test)
    probabilities = pipe.predict_proba(X_test)[:, 1]

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0,
        )
    )

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    print(
        "ROC-AUC:",
        round(roc_auc_score(y_test, probabilities), 4),
    )

    print(
        "PR-AUC:",
        round(average_precision_score(y_test, probabilities), 4),
    )

    MODEL_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    joblib.dump(pipe, MODEL_PATH)

    print("\nModel saved successfully:")
    print(MODEL_PATH)


if __name__ == "__main__":
    main()
