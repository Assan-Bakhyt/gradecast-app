"""predict(answers) -> dict with the fields from the API section of DESIGN_SPEC.md.

Contributions: the model is StandardScaler + LinearRegression, so the
prediction is exactly

    intercept + sum(coef_j * (x_j - mean_j) / std_j)

where mean_j and std_j come from the training set, and the intercept equals
the average grade of the training students. Each term is how many points this
answer adds or takes away compared with an average student. For a linear
model this is the same as SHAP values, so we do not need the shap library.
"""

import math

from core.features import GRADE_COLUMNS, answers_to_frame
from core.model import load_metrics, load_models
from core.questions import option_label
from i18n import t

PASS_MARK = 10
MIN_GRADE = 0
MAX_GRADE = 20


def clip_grade(value):
    return min(max(value, MIN_GRADE), MAX_GRADE)


def round_half_up(value):
    """12.5 -> 13. Python's round() gives 12 here (it rounds to even)."""
    return int(math.floor(value + 0.5))


def has_grades(answers):
    """The grades model is used only when both G1 and G2 are given."""
    return all(answers.get(col) is not None for col in GRADE_COLUMNS)


def band_for(prediction):
    """Band on the Portuguese scale, by the rounded grade shown on the screen."""
    grade = round_half_up(clip_grade(prediction))
    if grade <= 9:
        return "fail"
    if grade <= 13:
        return "satisfactory"
    if grade <= 15:
        return "good"
    return "excellent"


def feature_detail(feature, answers, lang="ru"):
    """Short text with the user's answer, for example "4 из 5"."""
    if feature == "parent_edu":
        return t("parent_edu_detail", lang).format(
            mother=option_label("Medu", answers["Medu"], lang).lower(),
            father=option_label("Fedu", answers["Fedu"], lang).lower(),
        )
    if feature == "absences_log":
        return t("absences_detail", lang).format(value=answers["absences"])
    if feature == "age":
        return t("age_detail", lang).format(value=answers["age"])
    if feature in GRADE_COLUMNS:
        return t("grade_detail", lang).format(value=answers[feature])
    if feature in ("famrel", "freetime", "goout", "health"):
        return t("scale_detail", lang).format(value=answers[feature])
    return option_label(feature, answers[feature], lang)


def contributions(pipeline, X, answers, top=5, lang="ru"):
    """Points each feature adds (+) or takes away (-) vs. an average student."""
    scaler = pipeline.named_steps["standardscaler"]
    lr = pipeline.named_steps["linearregression"]
    x = X.iloc[0].to_numpy()
    values = lr.coef_ * (x - scaler.mean_) / scaler.scale_

    items = []
    for feature, value in zip(X.columns, values):
        items.append({
            "feature": feature,
            "label": t(f"contrib.{feature}", lang),
            "label_ru": t(f"contrib.{feature}", "ru"),
            "detail": feature_detail(feature, answers, lang),
            "value": round(float(value), 2),
        })
    # The strongest effects first
    items.sort(key=lambda item: abs(item["value"]), reverse=True)
    if top is not None:
        items = items[:top]
    return items


def predict(answers, top=5, lang="ru"):
    """Predict the final grade G3 for one quiz result."""
    key = "with_grades" if has_grades(answers) else "no_grades"
    pipeline = load_models()[key]
    metrics = load_metrics()[key]

    X = answers_to_frame(answers, with_grades=(key == "with_grades"))
    raw_prediction = float(pipeline.predict(X)[0])
    prediction = round(clip_grade(raw_prediction), 1)

    # Likely range: prediction +/- the model's test MAE
    mae = metrics["mae"]
    low = round_half_up(clip_grade(raw_prediction - mae))
    high = round_half_up(clip_grade(raw_prediction + mae))

    # Band from the same value that the screen rounds, so they always agree
    band = band_for(prediction)
    return {
        "prediction": prediction,
        "range": {"low": low, "high": high},
        "band": band,
        "passed": band != "fail",
        "model": {
            "name": t(f"model_names.{key}", lang),
            "with_grades": key == "with_grades",
            "mae": metrics["mae"],
            "rmse": metrics["rmse"],
            "r2": metrics["r2"],
        },
        "contributions": contributions(pipeline, X, answers, top=top, lang=lang),
    }
