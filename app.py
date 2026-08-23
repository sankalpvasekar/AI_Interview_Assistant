"""
app.py
Interactive AI Interview Assistant matching exact Stitch Lumina design 1:1.
"""

import streamlit as st
import config
from dotenv import load_dotenv

from frontend.styles import inject_custom_css
from frontend.upload import render_upload
from frontend.interview import render_interview_config
from frontend.result import render_results
from backend.question_generator import generate_interview, QuestionGenerationError
from backend.formatter import format_for_download
from backend.model import check_model_available

load_dotenv()

st.set_page_config(
    page_title=config.APP_TITLE,
    page_icon=config.APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

# 1. Inject Lumina Glassmorphic Design Token Styles
inject_custom_css()

# 2. Render Left Sidebar matching Stitch Design
with st.sidebar:
    st.markdown(
        """
        <div style="padding: 0.5rem 0 1.5rem 0;">
            <h2 style="color: #ff2d78; font-size: 1.6rem; font-weight: 700; margin: 0;">Interview Pro</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("+ New Session", type="primary", use_container_width=True, key="side_new_session_btn"):
        st.session_state.pop("last_qa_pairs", None)
        st.session_state.pop("resume_text", None)
        st.session_state.pop("resume_filename", None)
        st.rerun()

    st.markdown(
        """
        <div style="display: flex; flex-direction: column; gap: 0.6rem; margin-top: 1.5rem;">
            <div style="background: rgba(255, 45, 120, 0.15); border-left: 4px solid #ff2d78; color: #ff2d78; padding: 0.75rem 1rem; border-radius: 12px; font-weight: 700; display: flex; align-items: center; gap: 0.75rem;">
                📊 <span>Dashboard</span>
            </div>
            <div style="color: #a098b0; padding: 0.75rem 1rem; border-radius: 12px; font-weight: 500; display: flex; align-items: center; gap: 0.75rem;">
                🎙️ <span>Interviews</span>
            </div>
            <div style="color: #a098b0; padding: 0.75rem 1rem; border-radius: 12px; font-weight: 500; display: flex; align-items: center; gap: 0.75rem;">
                📹 <span>Recordings</span>
            </div>
            <div style="color: #a098b0; padding: 0.75rem 1rem; border-radius: 12px; font-weight: 500; display: flex; align-items: center; gap: 0.75rem; margin-top: 8rem;">
                ⚙️ <span>Settings</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# 3. Top Header Bar
is_online = check_model_available()
status_color = "#86efac" if is_online else "#fca5a5"
status_bg = "rgba(22, 163, 74, 0.15)" if is_online else "rgba(239, 68, 68, 0.15)"
status_text = "AI Model Online" if is_online else "AI Model Offline"

st.markdown(
    f"""
    <div style="display:flex; justify-content:space-between; align-items:center; padding: 0.5rem 0 1.5rem 0;">
        <div style="display:flex; align-items:center; gap:0.75rem;">
            <div style="width:40px; height:40px; background:rgba(255,45,120,0.2); border:1px solid rgba(255,45,120,0.4); border-radius:10px; display:flex; align-items:center; justify-content:center; font-size:1.4rem;">🤖</div>
            <span style="font-size:1.4rem; font-weight:700; color:#e8e0f0;">AI Interview Assistant</span>
        </div>
        <div style="background:{status_bg}; border:1px solid {status_color}55; color:{status_color}; padding:0.4rem 1rem; border-radius:9999px; font-size:0.8rem; font-weight:600; display:flex; align-items:center; gap:0.5rem;">
            <div style="width:8px; height:8px; border-radius:50%; background:{status_color};"></div>
            {status_text}
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# 4. Hero Section
st.markdown(
    """
    <div style="text-align: center; margin: 1rem 0 2rem 0;">
        <h1 style="font-size: 2.4rem; font-weight: 800; background: linear-gradient(135deg, #d0bcff, #a078ff, #ff2d78); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 0.5rem;">
            AI-Powered Interview Preparation
        </h1>
        <p style="font-size: 1rem; color: #a098b0; max-width: 650px; margin: 0 auto; line-height: 1.5;">
            Upload your resume and configure your session to generate a highly tailored, realistic interview experience.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# 5. Dashboard Setup Grid (Upload + Configuration)
c_upload, c_config = st.columns([5, 7], gap="large")

with c_upload:
    resume_uploaded = render_upload()

with c_config:
    config_data = render_interview_config()

    st.markdown("<br>", unsafe_allow_html=True)
    btn_col1, btn_col2 = st.columns([1, 1])

    with btn_col1:
        has_qa = bool(st.session_state.get("last_qa_pairs"))
        report_data = format_for_download(st.session_state["last_qa_pairs"]) if has_qa else ""
        st.download_button(
            "📥 Download Report",
            data=report_data,
            file_name="interview_report.txt",
            mime="text/plain",
            disabled=not has_qa,
            use_container_width=True,
            key="action_dl_report",
        )

    with btn_col2:
        gen_clicked = st.button(
            "▶ Start Interview",
            type="primary",
            use_container_width=True,
            key="action_start_interview",
        )

# 6. Question Generation Trigger
if gen_clicked:
    if not st.session_state.get("resume_text"):
        st.error("⚠️ Please upload a resume first to start the interview!")
    else:
        with st.spinner("🤖 AI is analyzing your resume and generating interview questions..."):
            try:
                qa_pairs = generate_interview(
                    resume_text=st.session_state["resume_text"],
                    difficulty=config_data["difficulty"],
                    interview_type=config_data["interview_type"],
                    experience=config_data["experience"],
                    question_count=config_data["question_count"],
                )
                st.session_state["last_qa_pairs"] = qa_pairs
                st.session_state["last_meta"] = config_data
                st.success("✅ Questions generated successfully!")
                st.rerun()
            except QuestionGenerationError as exc:
                st.error(f"Generation failed: {exc}")
            except Exception as exc:
                st.error(f"Unexpected error: {exc}")

# 7. Live Q&A Section (Preview or Real Session)
st.markdown("<br>", unsafe_allow_html=True)

if st.session_state.get("last_qa_pairs"):
    st.markdown(
        """
        <div style="display:flex; align-items:center; gap:0.75rem; margin-bottom: 1rem;">
            <h2 style="font-size:1.6rem; font-weight:700; color:#e8e0f0; margin:0;">Live Q&A Module</h2>
            <span style="background:rgba(255,45,120,0.15); color:#ff2d78; border:1px solid rgba(255,45,120,0.3); font-size:0.75rem; font-weight:600; padding:0.25rem 0.6rem; border-radius:9999px;">Active Session</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_results(
        st.session_state["last_qa_pairs"],
        st.session_state.get("last_meta", config_data),
    )
else:
    st.markdown(
        """
        <div style="display:flex; align-items:center; gap:0.75rem; margin-bottom: 1rem;">
            <h2 style="font-size:1.6rem; font-weight:700; color:#e8e0f0; margin:0;">Live Q&A Module</h2>
            <span style="background:rgba(255,255,255,0.1); color:#a098b0; font-size:0.75rem; font-weight:600; padding:0.25rem 0.6rem; border-radius:9999px;">Preview</span>
        </div>
        <div class="glass-panel pulse-border" style="border-radius: 16px; padding: 2rem; display: flex; flex-direction: column; gap: 1.5rem;">
            <div style="display: flex; gap: 1rem; align-items: flex-start;">
                <div style="width: 40px; height: 40px; border-radius: 50%; background: rgba(255,45,120,0.2); border: 1px solid rgba(255,45,120,0.5); display: flex; align-items: center; justify-content: center; color: #ff2d78; font-size: 1.2rem; shrink: 0;">🤖</div>
                <div style="background: rgba(17, 17, 24, 0.8); border: 1px solid rgba(255,255,255,0.05); padding: 1rem 1.25rem; border-radius: 0 16px 16px 16px; flex: 1;">
                    <p style="color: #e8e0f0; font-size: 1.05rem; line-height: 1.5; margin: 0;">
                        "Tell me about a time you had to make a difficult technical decision with incomplete information. How did you approach the problem, and what was the outcome?"
                    </p>
                </div>
            </div>
            <div style="display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 1.5rem 0; gap: 0.75rem;">
                <div style="width: 64px; height: 64px; border-radius: 50%; background: rgba(255,68,68,0.2); border: 2px solid #ff4444; color: #ff4444; display: flex; align-items: center; justify-content: center; font-size: 1.8rem; box-shadow: 0 0 25px rgba(255,68,68,0.3);">
                    🎙️
                </div>
                <div style="color: #ff4444; font-size: 0.85rem; font-weight: 600; display: flex; align-items: center; gap: 0.4rem;">
                    <div style="width: 8px; height: 8px; border-radius: 50%; background: #ff4444;"></div>
                    Upload your resume & click 'Start Interview' to practice live!
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# 8. Footer
st.markdown(
    """
    <div style="text-align: center; padding: 2.5rem 0 1rem 0; color: #a098b0; font-size: 0.85rem; border-top: 1px solid rgba(255,255,255,0.1); margin-top: 3rem;">
        © 2024 AI Interview Assistant. All rights reserved.
    </div>
    """,
    unsafe_allow_html=True,
)
