"""Grade forecast app. Run: streamlit run app.py

Three screens (home -> quiz -> result) switched through st.session_state,
so the answers stay in memory while the user moves between them.
Languages: RU / KZ / EN (i18n.py). Light / dark theme: assets/theme.js.
"""

import streamlit as st

from i18n import DEFAULT_LANG, t
from ui import home, quiz, result
from ui.common import load_assets, scroll_to_top_if_needed
from ui.state import init_state

st.set_page_config(
    page_title=t("app_title", st.session_state.get("lang", DEFAULT_LANG)),
    page_icon=":material/school:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

init_state()
load_assets()
scroll_to_top_if_needed()

PAGES = {"home": home.render, "quiz": quiz.render, "result": result.render}
PAGES[st.session_state.page]()
