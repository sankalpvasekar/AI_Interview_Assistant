"""
frontend/home.py
Landing page: title, description, and model status indicator.
"""

import streamlit as st

import config
from backend.model import check_model_available


def render_home() -> None:
    st.markdown(
        f'<div class="app-hero-title">{config.APP_ICON} {config.APP_TITLE}</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="app-hero-subtitle">Upload a resume and get a personalized '
        'mock interview — real questions and ideal answers, grounded entirely in '
        'what\'s actually on the resume.</div>',
        unsafe_allow_html=True,
    )

    with st.expander("How it works", expanded=False):
        st.markdown(
            """
1. **Upload your resume** (PDF or DOCX).
2. **Choose interview settings** — difficulty, type, experience level, and question count.
3. Click **Start Interview** and the app parses your resume, builds a role-based
   prompt, and sends it to the configured AI model.
4. Get back **personalized questions with ideal answers**, ready to review or download.
            """
        )

    _render_model_status()


def _render_model_status() -> None:
    is_available = check_model_available()
    if is_available:
        st.markdown(
            f'<span class="status-pill status-pill-ok">● Model ready: {config.MODEL_NAME}</span>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f'<span class="status-pill status-pill-warn">● Model not detected: '
            f'{config.MODEL_NAME}</span>',
            unsafe_allow_html=True,
        )
        st.caption(
            f"If generation fails, run `ollama pull {config.MODEL_NAME}` "
            f"(or confirm your Ollama cloud auth) and refresh."
        )
