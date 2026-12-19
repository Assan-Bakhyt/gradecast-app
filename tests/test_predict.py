"""predict(): range of the output, the model, bands and contributions."""

import itertools
import random

import pytest

from core.model import load_metrics, load_models
from core.predict import band_for, contributions, predict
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
    assert set(result["model"]) == {"name", "mae", "rmse", "r2"}
    assert set(result["range"]) == {"low", "high"}


def test_prediction_in_0_20_for_random_answers():
    rng = random.Random(42)
    for _ in range(300):
        answers = {q: rng.choice(all_values(q)) for q in REQUIRED}
        result = predict(answers)
        assert 0 <= result["prediction"] <= 20
        assert 0 <= result["range"]["low"] <= result["range"]["high"] <= 20


def test_one_model_without_period_grades():
    result = predict(BASE)
    assert result["model"]["mae"] == load_metrics()["no_grades"]["mae"]
    assert list(load_models()) == ["no_grades"]
    assert all(c["feature"] not in ("G1", "G2") for c in predict(BASE, top=None)["contributions"])
    # Extra keys in the answers are ignored
    assert predict({**BASE, "G1": 20, "G2": 20})["prediction"] == result["prediction"]


@pytest.mark.parametrize("value, band", [
    (0, "fail"), (9, "fail"), (9.4, "fail"),
    (9.5, "satisfactory"), (10, "satisfactory"), (13, "satisfactory"), (13.4, "satisfactory"),
    (13.5, "good"), (14, "good"), (15, "good"), (15.4, "good"),
    (15.5, "excellent"), (16, "excellent"), (20, "excellent"),
])
def test_band_boundaries(value, band):
    assert band_for(value) == band


def test_passed_matches_band():
    for failures, higher, studytime in itertools.product([0, 1, 2, 3], ["yes", "no"], [1, 2, 3, 4]):
        result = predict({**BASE, "failures": failures, "higher": higher, "studytime": studytime})
        assert result["passed"] == (result["band"] != "fail")


def test_range_is_prediction_plus_minus_mae():
    result = predict(BASE)
    mae = result["model"]["mae"]
    assert result["range"]["low"] == pytest.approx(result["prediction"] - mae, abs=0.6)
    assert result["range"]["high"] == pytest.approx(result["prediction"] + mae, abs=0.6)


def test_contributions_add_up_to_prediction():
    """Average grade of the training students + all contributions = prediction."""
    pipeline = load_models()["no_grades"]
    X = answers_to_frame(BASE)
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
