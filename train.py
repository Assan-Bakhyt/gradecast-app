"""Train the two app models and save them with their real test metrics.

Run from the streamlit_app folder:
    python train.py
or with another data path:
    python train.py --data path/to/student-por.csv

The cleaning and the split are the same as in the project notebook
(week4_final/10_Week4_Final.ipynb): drop the 15 students with a missing
final grade, 80/20 split with random_state=42.
"""

import argparse
import json
from pathlib import Path

import joblib
import pandas as pd
import sklearn
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from core.features import make_features
from core.model import METRICS_FILE, MODEL_FILES, MODELS_DIR

DEFAULT_DATA = Path(__file__).resolve().parent.parent / "data" / "student-por.csv"


def load_clean_data(path):
    df = pd.read_csv(path, sep=";")
    # G3 = 0 while G1 or G2 is above 0 means that the final grade is missing
    missing_grade = (df["G3"] == 0) & ((df["G1"] > 0) | (df["G2"] > 0))
    return df[~missing_grade].reset_index(drop=True)


def train_one(df, with_grades):
    X = make_features(df, with_grades=with_grades)
    y = df["G3"]

    # The same 80/20 split as in the notebook
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Scaler inside the pipeline: CV refits it in every fold (no leakage)
    model = make_pipeline(StandardScaler(), LinearRegression())
    model.fit(X_train, y_train)

    # Real metrics on the 20% test students
    y_pred = model.predict(X_test)
    cv = cross_val_score(model, X_train, y_train, cv=5)
    metrics = {
        "model": "StandardScaler + LinearRegression",
        "with_grades": with_grades,
        "features": list(X.columns),
        "n_features": X.shape[1],
        "n_train": len(X_train),
        "n_test": len(X_test),
        "mae": round(mean_absolute_error(y_test, y_pred), 3),
        "rmse": round(root_mean_squared_error(y_test, y_pred), 3),
        "r2": round(r2_score(y_test, y_pred), 3),
        "train_r2": round(r2_score(y_train, model.predict(X_train)), 3),
        "cv_r2_mean": round(cv.mean(), 3),
        "cv_r2_std": round(cv.std(), 3),
    }
    return model, metrics


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default=str(DEFAULT_DATA))
    args = parser.parse_args()

    df = load_clean_data(args.data)
    print("Students after cleaning:", len(df))

    MODELS_DIR.mkdir(exist_ok=True)
    all_metrics = {
        "dataset": "UCI Student Performance, Portuguese course",
        "n_students": len(df),
        "sklearn_version": sklearn.__version__,
    }
    for key in ["no_grades", "with_grades"]:
        model, metrics = train_one(df, with_grades=(key == "with_grades"))
        joblib.dump(model, MODELS_DIR / MODEL_FILES[key])
        all_metrics[key] = metrics
        print(f"{key}: {metrics['n_features']} features, "
              f"test MAE {metrics['mae']}, RMSE {metrics['rmse']}, R2 {metrics['r2']}, "
              f"CV R2 {metrics['cv_r2_mean']} +/- {metrics['cv_r2_std']}")

    with open(MODELS_DIR / METRICS_FILE, "w", encoding="utf-8") as f:
        json.dump(all_metrics, f, indent=2, ensure_ascii=False)
    print("Saved to", MODELS_DIR)


if __name__ == "__main__":
    main()
