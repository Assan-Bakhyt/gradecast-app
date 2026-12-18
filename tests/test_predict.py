"""predict(): range of the output, model choice, bands and contributions."""

import itertools
import random

import pytest

from core.model import load_metrics, load_models
from core.predict import band_for, contributions, has_grades, predict
from core.features import answers_to_frame
from core.questions import QUESTIONS, REQUIRED

BASE = {
    "sex": "M", "age": 17, "address": "U", "traveltime": 2, "famsize": "GT3",
    "Pstatus": "T", "Medu": 4, "Fedu": 3, "famrel": 4, "studytime": 2,
    "failures": 0, "absences": 4, "higher": "yes", "paid": "no", "famsup": "yes",
    "freetime": 3, "goout": 4, "health": 5, "internet": "yes",
    "activities": "yes", "romantic": "no",
}
KEYS = ["prediction", "range", "band", "passed", "model", "contributions"]


def all_values(question):
    info = QUESTIONS[question]
    if info["type"] == "num":
        return [info["min"], info["max"]]
    return info["options"]


def test_result_has_all_api_fields():
    result = predict(BASE)
    assert list(result) == KEYS
    assert set(result["model"]) == {"name", "with_grades", "mae", "rmse", "r2"}
    assert set(result["range"]) == {"low", "high"}


def test_prediction_in_0_20_for_random_answers():
    rng = random.Random(42)
    for _ in range(300):
        answers = {q: rng.choice(all_values(q)) for q in REQUIRED}
        if rng.random() < 0.5:
            answers["G1"] = rng.randint(0, 20)
            answers["G2"] = rng.randint(0, 20)
        result = predict(answers)
        assert 0 <= result["prediction"] <= 20
        assert 0 <= result["range"]["low"] <= result["range"]["high"] <= 20


def test_prediction_clipped_for_extreme_grades():
    assert predict({**BASE, "G1": 20, "G2": 20})["prediction"] <= 20
    assert predict({**BASE, "G1": 0, "G2": 0, "failures": 3, "higher": "no"})["prediction"] >= 0


def test_no_grades_uses_model_without_grades():
    result = predict(BASE)
    assert result["model"]["with_grades"] is False
    assert result["model"]["mae"] == load_metrics()["no_grades"]["mae"]
    assert all(c["feature"] not in ("G1", "G2") for c in predict(BASE, top=None)["contributions"])


def test_both_grades_use_model_with_grades():
    result = predict({**BASE, "G1": 12, "G2": 13})
    assert result["model"]["with_grades"] is True
    assert result["model"]["mae"] == load_metrics()["with_grades"]["mae"]


@pytest.mark.parametrize("partial", [{"G1": 12}, {"G2": 13}, {"G1": None, "G2": None}])
def test_one_grade_only_falls_back_to_no_grades(partial):
    assert has_grades({**BASE, **partial}) is False
    assert predict({**BASE, **partial})["model"]["with_grades"] is False


@pytest.mark.parametrize("value, band", [
    (0, "fail"), (9, "fail"), (9.4, "fail"),
    (9.5, "satisfactory"), (10, "satisfactory"), (13, "satisfactory"), (13.4, "satisfactory"),
    (13.5, "good"), (14, "good"), (15, "good"), (15.4, "good"),
    (15.5, "excellent"), (16, "excellent"), (20, "excellent"),
])
def test_band_boundaries(value, band):
    assert band_for(value) == band


def test_passed_matches_band():
    for g1, g2 in itertools.product([0, 8, 10, 14, 18], repeat=2):
        result = predict({**BASE, "G1": g1, "G2": g2})
        assert result["passed"] == (result["band"] != "fail")


def test_range_is_prediction_plus_minus_mae():
    result = predict(BASE)
    mae = result["model"]["mae"]
    assert result["range"]["low"] == pytest.approx(result["prediction"] - mae, abs=0.6)
    assert result["range"]["high"] == pytest.approx(result["prediction"] + mae, abs=0.6)


def test_contributions_add_up_to_prediction():
    """Average grade of the training students + all contributions = prediction."""
    pipeline = load_models()["no_grades"]
    X = answers_to_frame(BASE, with_grades=False)
    items = contributions(pipeline, X, BASE, top=None)
    intercept = pipeline.named_steps["linearregression"].intercept_
    total = intercept + sum(item["value"] for item in items)
    assert total == pytest.approx(pipeline.predict(X)[0], abs=0.05)


def test_contributions_top5_sorted_with_labels():
    items = predict(BASE)["contributions"]
    assert len(items) == 5
    sizes = [abs(item["value"]) for item in items]
    assert sizes == sorted(sizes, reverse=True)
    for item in items:
        assert item["label"] and item["label_ru"] and item["detail"]


def test_fewer_failures_gives_higher_grade():
    """Sanity check of the model direction: failures is the strongest negative feature."""
    good = predict({**BASE, "failures": 0})["prediction"]
    bad = predict({**BASE, "failures": 3})["prediction"]
    assert good > bad


@pytest.mark.parametrize("lang, word", [("en", "Failed subjects"), ("kz", "Пәннен құлау"),
                                        ("ru", "Провалы по предметам")])
def test_labels_follow_language(lang, word):
    items = predict({**BASE, "failures": 3}, lang=lang)["contributions"]
    assert items[0]["feature"] == "failures"
    assert items[0]["label"] == word
    assert items[0]["label_ru"] == "Провалы по предметам"
