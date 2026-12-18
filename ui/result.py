"""Result screen: grade, scale, what affects it, what-if, warning, expert details."""

import streamlit as st

from core.model import load_metrics
from core.predict import PASS_MARK, predict, round_half_up
from core.questions import QUESTIONS, option_label
from ui.common import fmt, fmt_signed, header, lang, t, warning_box
from ui.components import counting_number, effect_bars, grade_scale
from ui.state import first_incomplete_required, go


def main_card(result):
    grade = round_half_up(result["prediction"])
    low, high = result["range"]["low"], result["range"]["high"]
    mae = fmt(result["model"]["mae"])

    if not result["passed"]:
        note = t("result.pass_fail")
    elif low < PASS_MARK:
        note = t("result.pass_close")
    else:
        note = t("result.pass_safe")
    model_note = t("result.model_with" if result["model"]["with_grades"] else "result.model_without")
    band_class = "pass" if result["passed"] else "fail"
    band_text = t("result.bands." + result["band"])

    with st.container(key="res_main"):
        left, right = st.columns([1, 1.55], gap="large", vertical_alignment="center")
        with left:
            st.html(f'<div class="res-kicker">{t("result.title")}</div>'
                    f'<div class="big-grade">{counting_number(grade)}'
                    f'<span class="of">{t("result.of_20")}</span></div>')
            st.markdown(t("result.range").format(low=low, high=high),
                        help=t("result.range_help").format(mae=mae))
        with right:
            st.html(
                f'<div class="band-badge {band_class}">{band_text}</div>'
                + grade_scale(result["prediction"], low, high, zone_labels=t("result.zones"))
                + f'<p class="res-note">{note}</p><p class="res-model">{model_note}</p>'
            )


def effects_card(items):
    with st.container(key="res_effects"):
        st.html(f'<div class="card-head"><h3>{t("result.effects_title")}</h3>'
                f'<span>{t("result.effects_note")}</span></div>' + effect_bars(items))


@st.fragment
def what_if(answers, base_prediction):
    """Changing study time or going out re-runs only this block."""
    with st.container(key="whatif"):
        st.html(f'<h3>{t("result.whatif_title")}</h3><p>{t("result.whatif_lead")}</p>')
        study = st.segmented_control(
            t("result.whatif_study"), QUESTIONS["studytime"]["options"],
            default=answers["studytime"], key="wi_studytime",
            format_func=lambda v: option_label("studytime", v, lang()),
        )
        goout = st.segmented_control(
            t("result.whatif_goout"), QUESTIONS["goout"]["options"],
            default=answers["goout"], key="wi_goout",
        )
        # A click on the selected button clears it: then keep the real answer
        changed = {
            **answers,
            "studytime": study if study is not None else answers["studytime"],
            "goout": goout if goout is not None else answers["goout"],
        }
        new_prediction = predict(changed, top=0, lang=lang())["prediction"]
        delta = round(new_prediction - base_prediction, 1)
        if delta == 0:
            delta_html = f'<span class="delta">{t("result.whatif_same")}</span>'
        else:
            direction = "up" if delta > 0 else "down"
            delta_html = (f'<span class="delta {direction}">'
                          f'{t("result.whatif_delta").format(value=fmt_signed(delta))}</span>')
        st.html(f'<div class="whatif-out" aria-live="polite"><span>{t("result.whatif_new")}</span>'
                f'<span><b>{fmt(new_prediction)}</b> {t("result.of_20")} · {delta_html}</span></div>')


def expert_block(result):
    metrics = load_metrics()
    used = "with_grades" if result["model"]["with_grades"] else "no_grades"
    m = metrics[used]
    with st.expander(f'**{t("result.expert_title")}** · {t("result.expert_caption")}'):
        st.markdown(t("result.expert_used").format(name=result["model"]["name"]))
        st.markdown(t("result.expert_data").format(n=metrics["n_students"]))
        st.markdown(t("result.expert_split").format(n_train=m["n_train"], n_test=m["n_test"]))
        st.markdown(t("result.expert_model").format(
            version=metrics["sklearn_version"],
            k1=metrics["no_grades"]["n_features"], k2=metrics["with_grades"]["n_features"]))

        cols = t("result.expert_cols")
        lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
        for key in ["no_grades", "with_grades"]:
            row = metrics[key]
            name = t(f"result.expert_rows.{key}")
            if key == used:
                name = f"**{name}**"
            lines.append(f'| {name} | {row["mae"]:.3f} | {row["rmse"]:.3f} | {row["r2"]:.3f} | '
                         f'{row["cv_r2_mean"]:.3f} ± {row["cv_r2_std"]:.3f} |')
        st.markdown("\n".join(lines))
        st.caption(t("result.expert_contrib"))


def render():
    ss = st.session_state
    # Opened without a finished quiz (should not happen): go back to the quiz
    blocked = first_incomplete_required(ss.answers)
    if blocked is not None:
        go("quiz", blocked)
        st.rerun()

    header("result")
    result = predict(ss.answers, lang=lang())

    main_card(result)
    effects_card(result["contributions"])
    what_if(ss.answers, result["prediction"])
    warning_box(t("result.warn_title"), t("result.warn_text"))

    with st.container(horizontal=True, gap="small", key="res_buttons"):
        st.button(t("result.edit"), key="accent_edit", on_click=go, args=("quiz", 0))
        st.button(t("result.home"), key="outline_home", on_click=go, args=("home",))

    expert_block(result)
