"""
frontend/home.py
Landing page: navbar, status pill, hero banner, feature cards,
how-it-works stepper, and model status indicator.
"""
# pyrefly: ignore [missing-import]
import streamlit as st

import config
from backend.model import check_model_available


def render_home() -> None:
    # ── Navigation bar ──
    st.markdown(
        """
        <div class="navbar">
            <div class="navbar-brand">
                <div class="navbar-logo">🧠</div>
                <div class="navbar-title">AI Interview Assistant</div>
            </div>
            <div class="navbar-links">
                <span class="navbar-link navbar-link-active">Home</span>
                <span class="navbar-link">Interview</span>
                <span class="navbar-link">Results</span>
                <span class="navbar-link">About</span>
            </div>
            <div class="navbar-right">
                <span style="font-size:1.2rem; cursor:pointer;">👤</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Model status pill ──
    _render_model_status()

    # ── Hero section ──
    st.markdown(
        """
        <div class="hero">
            <div class="hero-icon-wrap">✨</div>
            <div class="hero-title">AI-Powered Interview Preparation</div>
            <div class="hero-subtitle">
                Upload your resume and configure your session to generate a highly tailored, realistic interview experience.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Feature highlight cards (4 columns) ──
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-icon feature-icon-resume">📄</div>
                <div class="feature-title">Resume Based</div>
                <div class="feature-desc">Questions generated from your resume</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-icon feature-icon-ai">🤖</div>
                <div class="feature-title">AI Questions</div>
                <div class="feature-desc">Personalized technical and behavioral questions</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-icon feature-icon-voice">🎤</div>
                <div class="feature-title">Voice Answers</div>
                <div class="feature-desc">Practice answering questions naturally</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col4:
        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-icon feature-icon-report">📊</div>
                <div class="feature-title">Smart Reports</div>
                <div class="feature-desc">Review and download your interview results</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ── How It Works (collapsible) ──
    with st.expander("How It Works", expanded=False):
        st.markdown(
            """
            <div class="how-it-works-steps">
                <div class="how-step">
                    <div class="how-step-num">1</div>
                    <div class="how-step-label">Upload Resume</div>
                </div>
                <div class="how-step">
                    <div class="how-step-num">2</div>
                    <div class="how-step-label">AI Analyzes Resume</div>
                </div>
                <div class="how-step">
                    <div class="how-step-num">3</div>
                    <div class="how-step-label">Select Settings</div>
                </div>
                <div class="how-step">
                    <div class="how-step-num">4</div>
                    <div class="how-step-label">Generate Questions</div>
                </div>
                <div class="how-step">
                    <div class="how-step-num">5</div>
                    <div class="how-step-label">Answer Questions</div>
                </div>
                <div class="how-step">
                    <div class="how-step-num">6</div>
                    <div class="how-step-label">Review Answers</div>
                </div>
                <div class="how-step">
                    <div class="how-step-num">7</div>
                    <div class="how-step-label">Retry Weak Answers</div>
                </div>
                <div class="how-step">
                    <div class="how-step-num">8</div>
                    <div class="how-step-label">Download Report</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def _render_model_status() -> None:
    is_available = check_model_available()
    if is_available:
        st.markdown(
            """
            <div class="status-pill-wrap">
                <div class="status-pill status-pill-online">
                    <div class="status-dot status-dot-online"></div>
                    AI Model Online
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div class="status-pill-wrap">
                <div class="status-pill status-pill-offline">
                    <div class="status-dot status-dot-offline"></div>
                    AI Model Offline — {config.MODEL_NAME}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.caption(
            f"If generation fails, run `ollama pull {config.MODEL_NAME}` "
            f"(or confirm your Ollama cloud auth) and refresh."
        )
