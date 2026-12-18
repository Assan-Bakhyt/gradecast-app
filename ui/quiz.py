"""Quiz screen: 5 steps, step pills, progress bar, Back / Next."""

import streamlit as st

from core.questions import GRADES, QUESTIONS, STEPS, is_valid, missing_answers, option_label
from ui.common import ICON_LOCK, header, lang, t
from ui.state import (
    clear_grades, clear_messages, first_incomplete_required, go, step_complete,
    sync_answers, widget_key,
)


# ---------- button callbacks (run before the page is drawn) ----------

def move_to(index):
    """Change the step and remember the direction for the slide animation."""
    ss = st.session_state
    if index != ss.step:
        ss.step_dir = "fwd" if index > ss.step else "back"
        ss.scroll_top = True
    ss.step = index


def block_on_step(index, notice_key="quiz.missing_step"):
    """Stay on (or go back to) a step and highlight its empty questions."""
    ss = st.session_state
    move_to(index)
    ss.show_errors = True
    ss.notice = notice_key


def next_step():
    sync_answers()
    ss = st.session_state
    if missing_answers(ss.answers, STEPS[ss.step]["questions"]):
        block_on_step(ss.step)
        return
    clear_messages()
    move_to(ss.step + 1)


def prev_step():
    sync_answers()
    clear_messages()
    move_to(st.session_state.step - 1)


def goto_step(index):
    sync_answers()
    ss = st.session_state
    blocked = first_incomplete_required(ss.answers, before=index)
    if blocked is not None and blocked != index:
        block_on_step(blocked)
        return
    clear_messages()
    move_to(index)


def finish():
    sync_answers()
    ss = st.session_state
    blocked = first_incomplete_required(ss.answers)
    if blocked is not None:
        block_on_step(blocked)
        return
    given = [g for g in GRADES if ss.answers.get(g) is not None]
    if len(given) == 1:
        ss.grades_error = True
        ss.show_errors = True
        ss.notice = "quiz.both_grades"
        return
    go("result")


def skip_grades():
    clear_grades()
    finish()


# ---------- drawing ----------

def step_pills(current):
    answers = st.session_state.answers
    with st.container(horizontal=True, gap="small", key="step_pills"):
        for index, step in enumerate(STEPS):
            name = t(f"quiz.steps.{step['id']}")[0]
            done = step_complete(index, answers) and index != current
            st.button(
                name if done else f"{index + 1}  {name}",
                key=f"pill_{index}",
                type="primary" if index == current else "secondary",
                icon=":material/check_circle:" if done else None,
                on_click=goto_step, args=(index,),
            )


def question_widget(question, step_index, position, show_error):
    ss = st.session_state
    info = QUESTIONS[question]
    texts = t(f"questions.{question}")
    key = widget_key(question)
    # Restore the saved answer when the step is opened again
    if key not in ss:
        ss[key] = ss.answers.get(question)

    # The key becomes a CSS class: _s<step>_p<position> drives the entrance
    # animation, "_scale" = five equal buttons. The key must not change when an
    # error appears (a new key = a new box, and its animation would run again),
    # so the red style comes from the .field-error line inside the box.
    box_key = (f"qbox_{question}_s{step_index}_p{position}"
               + ("_scale" if info["type"] == "scale" else ""))
    with st.container(key=box_key):
        if info["type"] == "num":
            with st.container(horizontal=True, vertical_alignment="bottom", gap="small"):
                value = st.number_input(
                    texts["label"], min_value=info["min"], max_value=info["max"], step=1,
                    key=key, help=texts.get("help"),
                    placeholder=f"{info['min']}–{info['max']}", width=180,
                )
                st.html(f'<span class="unit">{texts["unit"]}</span>', width="content")
        else:
            is_scale = info["type"] == "scale"
            value = st.segmented_control(
                texts["label"], info["options"], key=key, help=texts.get("help"),
                format_func=lambda v, q=question: option_label(q, v, lang()),
                width="stretch" if is_scale else "content",
            )
            if is_scale:
                st.html(f'<div class="scale-ends"><span>1 — {texts["low"]}</span>'
                        f'<span>5 — {texts["high"]}</span></div>')
        if show_error:
            st.html(f'<div class="field-error">{t("quiz.required")}</div>')
    ss.answers[question] = value


def side_panel():
    st.html(
        f'<div class="side-dark"><div class="side-title">{t("quiz.honest_title")}</div>'
        f'<p>{t("quiz.honest_text")}</p></div>'
        f'<div class="side-card"><div class="side-title">{t("quiz.why_title")}</div>'
        f'<p>{t("quiz.why_text")}</p></div>'
        f'<div class="side-note">{ICON_LOCK}<span>{t("quiz.privacy")}</span></div>'
    )


def nav_buttons(index):
    last = index == len(STEPS) - 1
    with st.container(horizontal=True, horizontal_alignment="distribute",
                      vertical_alignment="center", key="quiz_nav"):
        if index > 0:
            st.button(t("quiz.back"), type="tertiary", icon=":material/arrow_back:",
                      key="back", on_click=prev_step)
        else:
            st.html("<span></span>", width="content")
        if last:
            with st.container(horizontal=True, width="content", gap="small"):
                st.button(t("quiz.skip"), key="skip", on_click=skip_grades)
                st.button(t("quiz.finish"), type="primary", key="accent_finish",
                          icon=":material/arrow_forward:", icon_position="right",
                          on_click=finish)
        else:
            st.button(t("quiz.next"), type="primary", key="next", on_click=next_step,
                      icon=":material/arrow_forward:", icon_position="right")


def progress_bar(index):
    """The bar grows from the value of the previous step to the new one."""
    ss = st.session_state
    new = (index + 1) / len(STEPS) * 100
    # Remember the start value once per step: if it changed on every click,
    # the bar would be drawn again and its animation would replay
    if ss.get("progress_step") != index:
        ss.progress_start = ss.progress_from
        ss.progress_step = index
    old = ss.progress_start
    ss.progress_from = new
    st.html(f'<div class="progress" role="progressbar" aria-valuemin="0" aria-valuemax="100" '
            f'aria-valuenow="{new:.0f}"><div style="--from:{old:.0f}%;--to:{new:.0f}%"></div></div>')


def render():
    ss = st.session_state
    # Widgets already hold the newest values: copy them before drawing the pills
    sync_answers()
    index = ss.step
    step = STEPS[index]
    _, title, subtitle = t(f"quiz.steps.{step['id']}")

    header("quiz")
    step_pills(index)

    main, side = st.columns([2.4, 1], gap="large")
    with main:
        with st.container(key="quiz_card"):
            progress_bar(index)
            st.html(
                f'<div class="step-head {ss.step_dir}" data-step="{index}">'
                f'<div class="step-of">{t("quiz.step_of").format(n=index + 1, total=len(STEPS))}</div>'
                f'<h2 class="step-title">{title}</h2><p class="step-sub">{subtitle}</p></div>'
            )
            # Always one element here (empty when there is no message), so the
            # questions below keep their places and are not built again
            if ss.notice:
                st.html(f'<div class="form-error" role="alert">{t(ss.notice)}</div>')
            else:
                st.html('<div class="form-error-empty"></div>')
            for position, question in enumerate(step["questions"]):
                required = not step["optional"] or ss.grades_error
                show_error = (ss.show_errors and required
                              and not is_valid(question, ss.get(widget_key(question),
                                                                ss.answers.get(question))))
                question_widget(question, index, position, show_error)
            nav_buttons(index)
    with side:
        side_panel()
