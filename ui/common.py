"""Shared UI pieces: language, styles, theme switch, header, icons, numbers."""

import json
from pathlib import Path

import streamlit as st

import i18n
from ui.state import go

CSS_FILE = Path(__file__).resolve().parent.parent / "assets" / "style.css"
JS_FILE = Path(__file__).resolve().parent.parent / "assets" / "theme.js"

# Line icons, no emoji. st.html removes <svg> and <img> tags, so the icons are
# CSS masks (see the .i-* classes in assets/style.css) and take the text colour.
ICON_LOGO = '<span class="gf-icon i-logo" aria-hidden="true"></span>'
ICON_CHECK = '<span class="gf-icon i-check" aria-hidden="true"></span>'
ICON_LOCK = '<span class="gf-icon i-lock" aria-hidden="true"></span>'
ICON_INFO = '<span class="gf-icon i-info" aria-hidden="true"></span>'


# ---------- language ----------

def lang():
    return st.session_state.get("lang", i18n.DEFAULT_LANG)


def t(key):
    """Text in the language chosen by the user."""
    return i18n.t(key, lang())


def fmt(value, digits=1):
    """13.2 -> "13,2" in Russian and Kazakh, "13.2" in English."""
    return f"{value:.{digits}f}".replace(".", i18n.DECIMAL_SEP[lang()])


def fmt_signed(value, digits=1):
    sign = "+" if value > 0 else "−" if value < 0 else ""
    return sign + fmt(abs(value), digits)


def set_lang():
    """Callback of the language switch."""
    ss = st.session_state
    chosen = ss.lang_switch
    if chosen is None:            # a click on the selected button clears it: keep the old one
        ss.lang_switch = ss.lang
        return
    ss.lang = chosen
    st.query_params["lang"] = chosen


# ---------- page setup ----------

def hidden_html(body):
    """HTML that runs a script but takes no space on the page."""
    st.html(f'<div class="gf-hidden">{body}</div>', unsafe_allow_javascript=True)


def load_assets():
    """Styles, the theme script and the page language."""
    st.html(f"<style>{CSS_FILE.read_text(encoding='utf-8')}</style>")
    hidden_html(f"<script>{JS_FILE.read_text(encoding='utf-8')}</script>")
    hidden_html(f"<script>document.documentElement.lang = {json.dumps(i18n.HTML_LANG[lang()])};"
                "</script>")


def scroll_to_top_if_needed():
    """Streamlit keeps the scroll position; after a page or step change go to the top.

    The element is drawn on every run and only its number changes. If it appeared
    on one run and not on the next, every element below it would move one place,
    and Streamlit would build the whole page again (all entrance animations replay).
    """
    ss = st.session_state
    if ss.scroll_top:
        ss.scroll_top = False
        ss.scroll_count = ss.get("scroll_count", 0) + 1
    hidden_html(
        f'<script data-n="{ss.get("scroll_count", 0)}">'
        "window.scrollTo({top: 0, behavior: 'smooth'});"
        "var m = document.querySelector('[data-testid=\"stMain\"]');"
        "if (m) { m.scrollTo({top: 0, behavior: 'smooth'}); }</script>"
    )


# ---------- header ----------

def theme_button():
    """Light/dark switch. It works in the browser only (assets/theme.js)."""
    return (
        f'<button type="button" class="theme-toggle" '
        f'data-to-dark="{t("theme.to_dark")}" data-to-light="{t("theme.to_light")}" '
        f'aria-label="{t("theme.to_dark")}" title="{t("theme.to_dark")}">'
        '<span class="gf-icon i-moon" aria-hidden="true"></span>'
        '<span class="gf-icon i-sun" aria-hidden="true"></span></button>'
    )


def header(page):
    """Top bar: logo on the left; links, language and theme on the right."""
    ss = st.session_state
    if "lang_switch" not in ss:
        ss.lang_switch = ss.lang

    # wrap=False: logo and controls always stay in one row, also on a phone
    with st.container(horizontal=True, horizontal_alignment="distribute",
                      vertical_alignment="center", key="topbar", wrap=False):
        st.html(
            f'<div class="brand"><span class="brand-logo">{ICON_LOGO}</span>'
            f'<span class="brand-text">{t("app_title")}</span></div>',
            width="content",
        )
        with st.container(horizontal=True, width="content", vertical_alignment="center",
                          gap="small", key="topbar_links", wrap=False):
            if page == "home":
                st.button(t("nav.quiz"), type="tertiary", key="nav_quiz",
                          on_click=go, args=("quiz", 0))
                st.html(f'<a class="nav-link" href="#how">{t("nav.how")}</a>'
                        f'<a class="nav-link" href="#model">{t("nav.about")}</a>',
                        width="content")
            elif page == "quiz":
                st.button(t("nav.exit"), type="tertiary", key="nav_exit",
                          on_click=go, args=("home",))
            else:
                st.button(t("nav.edit"), type="tertiary", key="nav_edit",
                          on_click=go, args=("quiz", 0))
            with st.container(key="lang_box", width="content"):
                st.segmented_control(
                    t("lang_label"), i18n.LANGUAGES, key="lang_switch",
                    format_func=str.upper, on_change=set_lang,
                    label_visibility="collapsed",
                )
            st.html(theme_button(), width="content", unsafe_allow_javascript=True)


def warning_box(title_html, text_html):
    title = f"<b>{title_html}</b><br>" if title_html else ""
    st.html(f'<div class="warn-box"><span class="warn-icon">{ICON_INFO}</span>'
            f'<div>{title}{text_html}</div></div>')
