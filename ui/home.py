"""Home screen: hero, example result, how it works, what the model uses, warning."""

from html import escape

import streamlit as st

from core.model import load_metrics
from core.predict import predict, round_half_up
from ui.common import ICON_CHECK, fmt, header, lang, t
from ui.components import counting_number, grade_scale
from ui.state import go

# Answers of an example student. The card shows what the model really
# predicts for them, so there are no hand-written numbers on the page.
EXAMPLE = {
    "sex": "F", "age": 17, "address": "U", "traveltime": 1, "famsize": "GT3",
    "Pstatus": "T", "Medu": 3, "Fedu": 3, "famrel": 4, "studytime": 2,
    "failures": 0, "absences": 2, "higher": "yes", "paid": "no", "famsup": "yes",
    "freetime": 3, "goout": 3, "health": 4, "internet": "yes",
    "activities": "yes", "romantic": "no",
}


def hero_text():
    # Every word of the title flies in on its own
    words = "".join(f'<span class="w" style="--i:{i}">{escape(word)}</span>'
                    for i, word in enumerate(t("home.title").split()))
    checks = "".join(f'<span style="--i:{i}">{ICON_CHECK}{escape(item)}</span>'
                     for i, item in enumerate(t("home.checks")))
    st.html(
        f'<div class="chip"><span class="dot"></span>{t("home.chip")}</div>'
        f'<h1 class="hero-title" aria-label="{escape(t("home.title"))}">{words}</h1>'
        f'<p class="hero-lead">{t("home.lead")}</p>'
    )
    with st.container(horizontal=True, gap="small", vertical_alignment="center", key="hero_buttons"):
        st.button(t("home.start"), key="accent_start", on_click=go, args=("quiz", 0),
                  icon=":material/arrow_forward:", icon_position="right")
        st.html(f'<a class="pill-link" href="#how">{t("home.how_button")}</a>', width="content")
    st.html(f'<div class="hero-checks">{checks}</div>')


def example_card():
    result = predict(EXAMPLE, lang=lang())
    grade = round_half_up(result["prediction"])
    # The strongest effect in the direction of the result
    wanted = [c for c in result["contributions"] if (c["value"] > 0) == result["passed"]]
    top = (wanted or result["contributions"])[0]
    reason = t("home.example_reason").format(
        direction=t("home.example_up" if top["value"] > 0 else "home.example_down"),
        label=top["label"], detail=top["detail"].lower(),
    )
    verdict = t("home.example_pass" if result["passed"] else "home.example_fail")

    with st.container(key="hero_card"):
        st.html(
            f'<div class="card-head"><b>{t("home.example_title")}</b>'
            f'<span class="tag">{t("home.example_tag")}</span></div>'
            f'<div class="mid-grade">{counting_number(grade)}'
            f'<span class="of">{t("result.of_20")}</span></div>'
            + grade_scale(result["prediction"], end_labels=("0", t("home.pass_mark_label"), "20"))
            + f'<div class="example-note {"pass" if result["passed"] else "fail"}">'
              f'<b>{verdict}</b> {escape(reason)}</div>'
        )
        st.button(t("home.example_button"), key="accent_example", icon=":material/arrow_forward:",
                  icon_position="right", width="stretch", on_click=go, args=("quiz", 0))


def cards_section(anchor, title, cards, numbered):
    items = []
    for index, (head, text) in enumerate(cards, start=1):
        number = f'<span class="num">{index}</span>' if numbered else ""
        items.append(f'<div class="info-card" style="--i:{index}">{number}'
                     f'<b>{escape(head)}</b><p>{escape(text)}</p></div>')
    st.html(f'<div id="{anchor}" class="anchor"></div><h2 class="section-title">{title}</h2>'
            f'<div class="card-grid">{"".join(items)}</div>')


def render():
    header("home")
    left, right = st.columns([1.25, 1], gap="large", vertical_alignment="center")
    with left:
        hero_text()
    with right:
        example_card()

    cards_section("how", t("home.how_title"), t("home.how_steps"), numbered=True)
    cards_section("model", t("home.model_title"), t("home.model_cards"), numbered=False)

    mae = fmt(load_metrics()["no_grades"]["mae"])
    st.html(f'<div class="warn-box reveal"><span class="warn-icon">'
            f'<span class="gf-icon i-info" aria-hidden="true"></span></span>'
            f'<div>{t("disclaimer_home").format(mae=mae)}</div></div>')
    st.html(f'<p class="footer-note">{t("home.footer")}</p>')
