"""
app.py
Streamlit entry point for the AI Resume-Based Interview Question &
Answer Generator. Wires together frontend widgets and backend logic.

Run with:
    streamlit run app.py
"""

from dotenv import load_dotenv
load_dotenv()  # must run before config.py reads any env vars

import streamlit as st

import config
from backend.question_generator import generate_interview, QuestionGenerationError
from frontend.animation import LoadingAnimation
from frontend.home import render_home
from frontend.interview import render_interview_config
from frontend.result import render_results
from frontend.styles import inject_custom_css
from frontend.upload import render_upload

st.set_page_config(
    page_title=config.APP_TITLE,
    page_icon=config.APP_ICON,
    layout="centered",
)

inject_custom_css()
render_home()

st.divider()

resume_ready = render_upload()

st.divider()

interview_settings = render_interview_config()

st.divider()

start_disabled = not resume_ready

if st.button("🚀 Start Interview", disabled=start_disabled, use_container_width=True):
    resume_text = st.session_state.get("resume_text", "")

    with LoadingAnimation() as anim:
        anim.play_once()
        try:
            qa_pairs = generate_interview(
                resume_text=resume_text,
                difficulty=interview_settings["difficulty"],
                interview_type=interview_settings["interview_type"],
                experience=interview_settings["experience"],
                question_count=interview_settings["question_count"],
            )
            anim.finish()
        except QuestionGenerationError as exc:
            anim.finish()
            st.error(f"Interview generation failed: {exc}")
            qa_pairs = None
        except Exception as exc:  # noqa: BLE001
            anim.finish()
            st.error(f"Unexpected error: {exc}")
            qa_pairs = None

    if qa_pairs:
        st.session_state["last_qa_pairs"] = qa_pairs
        st.session_state["last_meta"] = interview_settings

elif start_disabled:
    st.info("Upload a resume above to enable the Start Interview button.")

if st.session_state.get("last_qa_pairs"):
    st.divider()
    render_results(st.session_state["last_qa_pairs"], st.session_state.get("last_meta", {}))
