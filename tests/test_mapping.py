"""Every quiz option maps to the dataset value from DESIGN_SPEC.md, section 3."""

from pathlib import Path

import pandas as pd
import pytest

from core.features import FEATURES, RAW_COLUMNS, answers_to_frame, make_features
from core.questions import QUESTIONS, REQUIRED, STEPS, is_valid, option_label, option_value

# (question, text in the UI, feature value) -- copied from the spec table
SPEC_TABLE = [
    ("sex", "Парень", "M"), ("sex", "Девушка", "F"),
    ("address", "В городе", "U"), ("address", "В селе", "R"),
    ("traveltime", "До 15 мин", 1), ("traveltime", "15–30 мин", 2),
    ("traveltime", "30–60 мин", 3), ("traveltime", "Больше 1 ч", 4),
    ("famsize", "3 и меньше", "LE3"), ("famsize", "Больше 3", "GT3"),
    ("Pstatus", "Да", "T"), ("Pstatus", "Нет", "A"),
    ("Medu", "Нет", 0), ("Medu", "1–4 класса", 1), ("Medu", "5–9 классов", 2),
    ("Medu", "Среднее", 3), ("Medu", "Высшее", 4),
    ("Fedu", "Нет", 0), ("Fedu", "1–4 класса", 1), ("Fedu", "5–9 классов", 2),
    ("Fedu", "Среднее", 3), ("Fedu", "Высшее", 4),
    ("studytime", "Меньше 2 ч", 1), ("studytime", "2–5 ч", 2),
    ("studytime", "5–10 ч", 3), ("studytime", "Больше 10 ч", 4),
    ("failures", "Ни разу", 0), ("failures", "1 раз", 1),
    ("failures", "2 раза", 2), ("failures", "3 и больше", 3),
]
for q in ["higher", "paid", "famsup", "internet", "activities", "romantic"]:
    SPEC_TABLE += [(q, "Да", "yes"), (q, "Нет", "no")]
for q in ["famrel", "freetime", "goout", "health"]:
    SPEC_TABLE += [(q, str(v), v) for v in range(1, 6)]

NUMBER_RANGES = {"age": (15, 22), "absences": (0, 93), "G1": (0, 20), "G2": (0, 20)}


@pytest.mark.parametrize("question, label, value", SPEC_TABLE)
def test_option_maps_to_feature_value(question, label, value):
    assert option_value(question, label) == value
    assert option_label(question, value) == label


def test_every_choice_question_is_in_spec_table():
    covered = {q for q, _, _ in SPEC_TABLE}
    choice_questions = {q for q, info in QUESTIONS.items() if info["type"] != "num"}
    assert covered == choice_questions
    # No extra options beyond the spec
    for q in choice_questions:
        spec_values = [v for qq, _, v in SPEC_TABLE if qq == q]
        assert sorted(QUESTIONS[q]["options"], key=str) == sorted(spec_values, key=str)


@pytest.mark.parametrize("question, bounds", NUMBER_RANGES.items())
def test_number_ranges(question, bounds):
    low, high = bounds
    assert QUESTIONS[question]["type"] == "num"
    assert is_valid(question, low) and is_valid(question, high)
    assert not is_valid(question, low - 1)
    assert not is_valid(question, high + 1)
    assert not is_valid(question, None)


def test_steps_cover_all_questions_once():
    asked = [q for step in STEPS for q in step["questions"]]
    assert sorted(asked) == sorted(QUESTIONS)
    assert len(STEPS) == 5
    assert [s["optional"] for s in STEPS] == [False, False, False, False, True]
    # Every raw dataset column used by the model is asked in the quiz
    assert set(RAW_COLUMNS) == set(REQUIRED)


def test_answers_to_features():
    answers = {
        "sex": "M", "age": 17, "address": "U", "traveltime": 2, "famsize": "GT3",
        "Pstatus": "T", "Medu": 4, "Fedu": 3, "famrel": 4, "studytime": 2,
        "failures": 0, "absences": 4, "higher": "yes", "paid": "no", "famsup": "yes",
        "freetime": 3, "goout": 4, "health": 5, "internet": "yes",
        "activities": "yes", "romantic": "no",
    }
    X = answers_to_frame(answers, with_grades=False)
    row = X.iloc[0]
    assert list(X.columns) == FEATURES
    assert row["sex"] == 1 and row["address"] == 1 and row["famsize"] == 0
    assert row["Pstatus"] == 1 and row["higher"] == 1 and row["paid"] == 0
    assert row["parent_edu"] == 3.5
    assert row["absences_log"] == pytest.approx(1.6094, abs=1e-4)  # log(1 + 4)
    assert row["studytime"] == 2 and row["goout"] == 4


def test_missing_answer_is_an_error():
    with pytest.raises(ValueError):
        answers_to_frame({"sex": "M"}, with_grades=False)


DATA = Path(__file__).resolve().parent.parent.parent / "data" / "student-por.csv"


@pytest.mark.skipif(not DATA.exists(), reason="dataset is only in the project repository")
def test_encoding_matches_notebook_on_real_data():
    """The fixed 0/1 maps give the same result as the notebook's sorted-unique rule."""
    df = pd.read_csv(DATA, sep=";")
    X = make_features(df, with_grades=False)
    for col in ["sex", "address", "famsize", "Pstatus", "higher", "romantic"]:
        values = sorted(df[col].unique())
        expected = df[col].map({values[0]: 0, values[1]: 1}).astype(float)
        assert X[col].equals(expected)
