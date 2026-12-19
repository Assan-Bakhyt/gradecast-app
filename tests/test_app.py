"""Screens and navigation, run with Streamlit's AppTest (no browser needed)."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from core.questions import QUESTIONS, STEPS

APP = str(Path(__file__).resolve().parent.parent / "app.py")

ANSWERS = {
    "sex": "F", "age": 16, "address": "R", "traveltime": 3, "famsize": "LE3",
    "Pstatus": "A", "Medu": 2, "Fedu": 1, "famrel": 5, "studytime": 3,
    "failures": 1, "absences": 10, "higher": "yes", "paid": "yes", "famsup": "no",
    "freetime": 2, "goout": 3, "health": 4, "internet": "no",
    "activities": "no", "romantic": "yes",
}


def start_quiz():
    at = AppTest.from_file(APP, default_timeout=60)
    at.run()
    assert at.session_state["page"] == "home"
    at.button(key="accent_start").click().run()
    assert at.session_state["page"] == "quiz"
    return at


def fill_step(at, index, answers):
    for question in STEPS[index]["questions"]:
        if question not in answers:
            continue
        key = f"q_{question}"
        if QUESTIONS[question]["type"] == "num":
            at.number_input(key=key).set_value(answers[question]).run()
        else:
            at.segmented_control(key=key).set_value(answers[question]).run()


def fill_required_steps(at, answers=ANSWERS):
    for index in range(4):
        assert at.session_state["step"] == index
        fill_step(at, index, answers)
        at.button(key="next").click().run()
    assert at.session_state["step"] == 4


def page_text(at):
    return " ".join(el.value for el in at.markdown) + " ".join(
        str(getattr(el, "body", "")) for el in at.get("html"))


def test_no_exceptions_on_every_screen():
    at = start_quiz()
    fill_required_steps(at)
    at.button(key="skip").click().run()
    assert not at.exception
    assert at.session_state["page"] == "result"


def test_next_is_blocked_until_step_is_answered():
    at = start_quiz()
    at.button(key="next").click().run()
    assert at.session_state["step"] == 0
    assert at.session_state["show_errors"] is True
    # One answer is not enough
    at.segmented_control(key="q_sex").set_value("M").run()
    at.button(key="next").click().run()
    assert at.session_state["step"] == 0
    fill_step(at, 0, ANSWERS)
    at.button(key="next").click().run()
    assert at.session_state["step"] == 1


def test_back_keeps_answers():
    at = start_quiz()
    fill_step(at, 0, ANSWERS)
    at.button(key="next").click().run()
    at.button(key="back").click().run()
    assert at.session_state["step"] == 0
    assert at.segmented_control(key="q_sex").value == "F"
    assert at.number_input(key="q_age").value == 16


def test_step_pill_cannot_jump_over_empty_steps():
    at = start_quiz()
    at.button(key="pill_3").click().run()
    assert at.session_state["step"] == 0
    assert at.session_state["show_errors"] is True


def test_skip_grades_uses_model_without_grades():
    at = start_quiz()
    fill_required_steps(at)
    at.button(key="skip").click().run()
    assert at.session_state["page"] == "result"
    assert at.session_state["answers"]["G1"] is None
    assert "без оценок" in page_text(at)


def test_grades_use_model_with_grades():
    at = start_quiz()
    fill_required_steps(at)
    fill_step(at, 4, {"G1": 11, "G2": 12})
    at.button(key="accent_finish").click().run()
    assert at.session_state["page"] == "result"
    assert "с оценками" in page_text(at)


def test_one_grade_only_is_blocked():
    at = start_quiz()
    fill_required_steps(at)
    fill_step(at, 4, {"G1": 11})
    at.button(key="accent_finish").click().run()
    assert at.session_state["page"] == "quiz"
    assert at.session_state["grades_error"] is True


def test_edit_answers_returns_filled_quiz():
    at = start_quiz()
    fill_required_steps(at)
    fill_step(at, 4, {"G1": 11, "G2": 12})
    at.button(key="accent_finish").click().run()
    at.button(key="accent_edit").click().run()
    assert at.session_state["page"] == "quiz"
    assert at.session_state["step"] == 0
    assert at.segmented_control(key="q_sex").value == "F"
    assert at.segmented_control(key="q_traveltime").value == 3
    # Go through all steps again without touching anything: answers are still there
    for _ in range(4):
        at.button(key="next").click().run()
    assert at.number_input(key="q_G1").value == 11
    at.button(key="accent_finish").click().run()
    assert at.session_state["page"] == "result"
    assert at.session_state["answers"] == {**ANSWERS, "G1": 11, "G2": 12}


def test_home_after_result_clears_answers():
    at = start_quiz()
    fill_required_steps(at)
    fill_step(at, 4, {"G1": 11, "G2": 12})
    at.button(key="accent_finish").click().run()
    assert at.session_state["page"] == "result"
    at.button(key="outline_home").click().run()
    assert at.session_state["page"] == "home"
    assert at.session_state["answers"] == {}
    # The next quiz starts empty, on the first step
    at.button(key="accent_start").click().run()
    assert at.session_state["step"] == 0
    assert at.segmented_control(key="q_sex").value is None
    assert at.number_input(key="q_age").value is None


@pytest.mark.parametrize("button", ["nav_exit"])
def test_exit_goes_home(button):
    at = start_quiz()
    at.button(key=button).click().run()
    assert at.session_state["page"] == "home"


def test_language_switch_keeps_answers():
    at = start_quiz()
    fill_step(at, 0, ANSWERS)
    at.segmented_control(key="lang_switch").set_value("en").run()
    assert at.session_state["lang"] == "en"
    assert at.button(key="next").label == "Next"
    assert at.segmented_control(key="q_sex").value == "F"
    at.segmented_control(key="lang_switch").set_value("kz").run()
    assert at.button(key="next").label == "Әрі қарай"
    at.button(key="next").click().run()
    assert at.session_state["step"] == 1


def test_lang_from_address():
    at = AppTest.from_file(APP, default_timeout=60)
    at.query_params["lang"] = "en"
    at.run()
    assert at.button(key="accent_start").label == "Get my grade"


def test_result_in_english():
    at = start_quiz()
    fill_required_steps(at)
    at.segmented_control(key="lang_switch").set_value("en").run()
    at.button(key="skip").click().run()
    assert not at.exception
    assert "without period grades" in page_text(at)
