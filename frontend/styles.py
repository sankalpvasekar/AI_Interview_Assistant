"""
frontend/styles.py
Custom CSS injected once at app startup for a cleaner look than
Streamlit's defaults. Kept isolated so visual tweaks never touch logic.
"""

import streamlit as st

CUSTOM_CSS = """
<style>
    .main .block-container {
        max-width: 900px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .app-hero-title {
        font-size: 2.1rem;
        font-weight: 700;
        margin-bottom: 0.25rem;
    }

    .app-hero-subtitle {
        font-size: 1rem;
        color: rgba(120, 120, 120, 0.95);
        margin-bottom: 1.5rem;
    }

    .qa-card {
        border: 1px solid rgba(120, 120, 120, 0.25);
        border-radius: 10px;
        padding: 1.1rem 1.3rem;
        margin-bottom: 1rem;
    }

    .qa-question {
        font-weight: 600;
        margin-bottom: 0.5rem;
    }

    .stButton > button {
        border-radius: 8px;
        font-weight: 600;
        padding: 0.5rem 1.4rem;
    }

    .status-pill {
        display: inline-block;
        padding: 0.15rem 0.6rem;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 600;
    }
    .status-pill-ok {
        background-color: rgba(46, 160, 67, 0.15);
        color: #2ea043;
    }
    .status-pill-warn {
        background-color: rgba(219, 130, 15, 0.15);
        color: #db820f;
    }
</style>
"""


def inject_custom_css() -> None:
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
