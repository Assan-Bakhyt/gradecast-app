"""Answers (or dataset rows) -> model features.

The same function is used in train.py and in the app, so training and
prediction always prepare the data in the same way. The steps repeat the
project notebook: parent_edu = mean of Medu and Fedu, absences_log =
log(1 + absences), text columns with two values -> 0/1 in alphabetical order.
"""

import numpy as np
import pandas as pd

# Dataset columns asked in the quiz
RAW_COLUMNS = [
    "sex", "age", "address", "famsize", "Pstatus", "Medu", "Fedu", "traveltime",
    "studytime", "failures", "paid", "famsup", "activities", "higher", "internet",
    "romantic", "famrel", "freetime", "goout", "health", "absences",
]
GRADE_COLUMNS = ["G1", "G2"]

# 0/1 in alphabetical order, the same as in the notebook
BINARY_MAPS = {
    "sex": {"F": 0, "M": 1},
    "address": {"R": 0, "U": 1},
    "famsize": {"GT3": 0, "LE3": 1},
    "Pstatus": {"A": 0, "T": 1},
    "paid": {"no": 0, "yes": 1},
    "famsup": {"no": 0, "yes": 1},
    "activities": {"no": 0, "yes": 1},
    "higher": {"no": 0, "yes": 1},
    "internet": {"no": 0, "yes": 1},
    "romantic": {"no": 0, "yes": 1},
}

# Model input columns, in a fixed order
FEATURES = [
    "sex", "age", "address", "famsize", "Pstatus", "traveltime", "studytime",
    "failures", "paid", "famsup", "activities", "higher", "internet", "romantic",
    "famrel", "freetime", "goout", "health", "parent_edu", "absences_log",
]
FEATURES_WITH_GRADES = FEATURES + GRADE_COLUMNS


def make_features(raw, with_grades):
    """Turn raw dataset columns into the model features."""
    X = pd.DataFrame(index=raw.index)
    for col in FEATURES:
        if col == "parent_edu":
            X[col] = (raw["Medu"] + raw["Fedu"]) / 2
        elif col == "absences_log":
            X[col] = np.log1p(raw["absences"])
        elif col in BINARY_MAPS:
            X[col] = raw[col].map(BINARY_MAPS[col])
        else:
            X[col] = raw[col]
    if with_grades:
        for col in GRADE_COLUMNS:
            X[col] = raw[col]
    # A value outside the known categories becomes NaN after map()
    if X.isna().any().any():
        bad = list(X.columns[X.isna().any()])
        raise ValueError(f"Unknown or missing values in: {bad}")
    return X.astype(float)


def answers_to_frame(answers, with_grades):
    """One quiz result (dict) -> one-row DataFrame of model features."""
    cols = RAW_COLUMNS + (GRADE_COLUMNS if with_grades else [])
    missing = [c for c in cols if answers.get(c) is None]
    if missing:
        raise ValueError(f"Missing answers: {missing}")
    raw = pd.DataFrame([{c: answers[c] for c in cols}])
    return make_features(raw, with_grades)
