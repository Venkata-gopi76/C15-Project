"""
Software Defect Prediction using Machine Learning Algorithms
------------------------------------------------------------
Trains and compares four classifiers (Decision Tree, Naive Bayes,
Random Forest, SVM) on the NASA JM1 software-metrics dataset.

This script is a cleaned, runnable version of the sample code in
docs/Project_Report.pdf (Chapter 5.8). The original was written in
Google Colab; paths, the undefined `seed`, and the unfinished
`RunModels` helper have been fixed.

Usage:
    python src/defect_prediction.py --data data/jm1.csv
    python src/defect_prediction.py --data data/jm1.csv --target defects
"""
import argparse

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import KFold, cross_val_score, train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

SEED = 0


def add_complexity_label(df: pd.DataFrame) -> pd.DataFrame:
    """Label each module 'Successful' or 'Redesign' using the report's
    complexity thresholds on n, v, d, e and t."""
    ok = (df["n"] < 300) & (df["v"] < 1000) & (df["d"] < 50) & (df["e"] < 500000) & (df["t"] < 5000)
    df = df.copy()
    df["complexityEvaluation"] = ok.map({True: "Successful", False: "Redesign"})
    return df


def load_data(path: str, target: str):
    df = pd.read_csv(path)
    if target == "complexity":
        # Matches the project report: first 15 metric columns as features.
        features = list(df.columns[:15])
        df = add_complexity_label(df)
        return df[features], df["complexityEvaluation"]
    # Real defect label (stricter experiment, no label derived from features).
    return df.drop(columns=["defects"]), df["defects"].astype(str)


def get_models():
    return {
        "Decision Tree": DecisionTreeClassifier(random_state=SEED),
        "Naive Bayes": GaussianNB(),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=SEED),
        "SVM (linear)": SVC(kernel="linear", C=0.01),
    }


def run(path: str, target: str) -> None:
    X, y = load_data(path, target)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=SEED
    )
    print(f"Samples: {len(X)} | Features: {X.shape[1]} | Target mode: {target}\n")

    for name, model in get_models().items():
        cv = cross_val_score(
            model, X_train, y_train,
            cv=KFold(n_splits=10, shuffle=True, random_state=SEED),
            scoring="accuracy",
        )
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        print("=" * 60)
        print(name)
        print(f"10-fold CV accuracy: {cv.mean():.4f} (+/- {cv.std():.4f})")
        print(classification_report(y_test, pred, zero_division=0))
        print("Confusion matrix:\n", confusion_matrix(y_test, pred))
        print(f"Test accuracy: {accuracy_score(y_test, pred):.4f}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Software defect prediction on JM1")
    parser.add_argument("--data", required=True, help="Path to jm1.csv")
    parser.add_argument(
        "--target", choices=["complexity", "defects"], default="complexity",
        help="'complexity' reproduces the report; 'defects' predicts the real defect flag",
    )
    args = parser.parse_args()
    run(args.data, args.target)
