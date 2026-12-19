"""Session state: language, current page, quiz step and answers.

Answers live only in st.session_state (one browser session). Nothing is
written to disk or to logs.
"""

import streamlit as st

from core.questions import GRADES, QUESTIONS, STEPS, missing_answers
from i18n import DEFAULT_LANG, LANGUAGES


def init_state():
    ss = st.session_state
    if "lang" not in ss:
        # ?lang=en in the address opens the app in that language
        wanted = st.query_params.get("lang", DEFAULT_LANG)
        ss.lang = wanted if wanted in LANGUAGES else DEFAULT_LANG
    ss.setdefault("page", "home")       # home / quiz / result
    ss.setdefault("step", 0)            # 0..4
    ss.setdefault("step_dir", "fwd")    # direction of the last step change (for animation)
    ss.setdefault("progress_from", 0)   # progress bar animates from here
    ss.setdefault("answers", {})        # question -> dataset value
    ss.setdefault("show_errors", False) # highlight unanswered questions
    ss.setdefault("grades_error", False)
    ss.setdefault("notice", None)       # message key shown above the questions
    ss.setdefault("scroll_top", False)


def widget_key(question):
    return f"q_{question}"


def sync_answers():
    """Copy the values of quiz widgets into the answers dict.

    Streamlit deletes the state of widgets that are not on the screen, so the
    answers dict is the place that keeps every answer between steps.
    """
    ss = st.session_state
    for question in QUESTIONS:
        key = widget_key(question)
        if key in ss:
            ss.answers[question] = ss[key]


def clear_messages():
    ss = st.session_state
    ss.show_errors = False
    ss.grades_error = False
    ss.notice = None


def reset_quiz():
    """Forget every answer, so the next person starts with an empty quiz."""
    ss = st.session_state
    ss.answers = {}
    for key in [widget_key(q) for q in QUESTIONS] + ["wi_studytime", "wi_goout"]:
        if key in ss:
            del ss[key]
    ss.step = 0
    ss.step_dir = "fwd"


def go(page, step=None):
    sync_answers()
    ss = st.session_state
    # Leaving the result screen (except "Change answers") ends this quiz:
    # all answers are cleared, the next quiz starts empty.
    if ss.page == "result" and page != "quiz":
        reset_quiz()
    ss.page = page
    if step is not None:
        ss.step = step
        ss.step_dir = "fwd"
    ss.progress_from = 0                # the progress bar grows from zero on a new page
    ss.progress_step = None
    clear_messages()
    ss.scroll_top = True


def step_complete(index, answers):
    """A step is complete when all its questions have valid answers."""
    return not missing_answers(answers, STEPS[index]["questions"])


def first_incomplete_required(answers, before=None):
    """Index of the first required step that is not complete, or None."""
    last = len(STEPS) if before is None else before
    for index in range(last):
        if not STEPS[index]["optional"] and not step_complete(index, answers):
            return index
    return None


def clear_grades():
    """Skip the grades step: remove G1/G2 from the answers and the widgets."""
    ss = st.session_state
    for question in GRADES:
        ss.answers[question] = None
        key = widget_key(question)
        if key in ss:
            del ss[key]
