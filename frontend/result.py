"""
frontend/result.py
Interactive Q&A results page with persistent answer database,
Show/Hide answer toggle, voice recording, and Retry functionality.
"""

# pyrefly: ignore [missing-import]
import streamlit as st

from backend.formatter import format_for_download
from backend.utils import save_report
from frontend.microphone import render_microphone, SPEECH_RECOGNITION_AVAILABLE


def render_results(qa_pairs: list[dict], meta: dict) -> None:
    """
    Renders the interactive interview results page with progress
    tracking, metadata chips, and per-question action cards.
    """
    if "answers_db" not in st.session_state:
        st.session_state["answers_db"] = {}

    total = len(qa_pairs)
    answered = sum(
        1 for i in range(total)
        if st.session_state["answers_db"].get(i) is not None
    )

    # ── Interview header ──
    st.markdown(
        f"""
        <div style="margin-bottom:1.5rem;">
            <div style="font-size:1.5rem; font-weight:700; color:#e4e7eb; margin-bottom:0.3rem;">
                Your AI Interview
            </div>
            <div style="font-size:0.92rem; color:#9ca3af; margin-bottom:0.75rem;">
                {total} personalized questions generated from your profile
            </div>
            <div class="meta-chips">
                <span class="meta-chip">{meta.get('interview_type', 'Technical')}</span>
                <span class="meta-chip">{meta.get('difficulty', 'Medium')}</span>
                <span class="meta-chip">{meta.get('experience', 'Fresher')}</span>
                <span class="meta-chip">{total} Questions</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not qa_pairs:
        st.warning("No questions were generated. Please try again.")
        return

    # ── Progress header ──
    st.markdown(
        f"""
        <div class="progress-header">
            <span class="progress-label">Question progress</span>
            <div class="progress-stats">
                <span class="progress-stat-item">✅ Answered: {answered} / {total}</span>
                <span class="progress-stat-item">⏳ Remaining: {total - answered}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress(answered / total if total > 0 else 0)

    # ── Render each question card ──
    for idx, item in enumerate(qa_pairs):
        _render_question_card(idx, item)

    # Sync answers into qa_pairs for report export
    for idx, item in enumerate(qa_pairs):
        item["user_answer"] = st.session_state["answers_db"].get(idx, "")

    # ── Download report section ──
    st.markdown(
        """
        <div class="report-card" style="margin-top:2rem;">
            <div class="report-icon">📥</div>
            <div class="report-title">Interview Report</div>
            <div class="report-desc">
                Download a complete report containing your questions, ideal answers,
                your transcribed voice answers, and performance summary.
            </div>
        """,
        unsafe_allow_html=True,
    )

    report_text = format_for_download(qa_pairs, candidate_meta=meta)
    report_path = save_report(report_text)

    st.download_button(
        label="Download Report",
        data=report_text,
        file_name=report_path.name,
        mime="text/plain",
        use_container_width=True,
        key="results_dl_report_btn",
    )
    st.markdown('</div>', unsafe_allow_html=True)


def _render_question_card(idx: int, item: dict) -> None:
    """
    Renders a single question card with gradient top border,
    number badge, and Show Answer / Give Answer / Retry actions.
    Persists answers in st.session_state["answers_db"].
    """
    q_num = item["number"]
    question_text = item["question"]
    ideal_answer = item["answer"]

    # Session state keys
    show_answer_key = f"show_answer_{idx}"
    mic_active_key = f"mic_active_{idx}"

    if show_answer_key not in st.session_state:
        st.session_state[show_answer_key] = False
    if mic_active_key not in st.session_state:
        st.session_state[mic_active_key] = False

    saved_user_answer = st.session_state["answers_db"].get(idx)

    # ── Question card ──
    st.markdown(
        f"""
        <div class="qa-card">
            <div class="qa-header">
                <div class="qa-number">{q_num:02d}</div>
                <div class="qa-question-text">{question_text}</div>
            </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Action buttons ──
    btn_col1, btn_col2, btn_col3 = st.columns([1.2, 1.2, 1])

    with btn_col1:
        mic_label = "Close Mic" if st.session_state[mic_active_key] else "Give Answer"
        if st.button(
            f"🎤  {mic_label}",
            key=f"btn_mic_{idx}",
            use_container_width=True,
        ):
            st.session_state[mic_active_key] = not st.session_state[mic_active_key]
            st.rerun()

    with btn_col2:
        show_label = "Hide Answer" if st.session_state[show_answer_key] else "Show Answer"
        if st.button(
            f"👁  {show_label}",
            key=f"btn_show_{idx}",
            use_container_width=True,
        ):
            st.session_state[show_answer_key] = not st.session_state[show_answer_key]
            st.rerun()

    with btn_col3:
        if st.button(
            "↻  Retry",
            key=f"btn_retry_{idx}",
            use_container_width=True,
        ):
            # Open mic for re-recording while keeping existing answer stored until new recording is saved
            st.session_state[mic_active_key] = True
            st.rerun()

    # ── Microphone / Voice Recording section ──
    if st.session_state[mic_active_key]:
        st.markdown(
            '<div class="answer-label answer-label-user">🎤 Record Your Answer</div>',
            unsafe_allow_html=True,
        )

        if SPEECH_RECOGNITION_AVAILABLE:
            transcribed = render_microphone(idx)
            if transcribed:
                st.session_state["answers_db"][idx] = transcribed
                st.session_state[mic_active_key] = False
                st.rerun()
        else:
            st.info("Speech recognition unavailable. Type your answer below.")
            text_input = st.text_area(
                "Type your answer:",
                key=f"text_fallback_{idx}",
                height=80,
                placeholder="Type your answer here...",
                label_visibility="collapsed",
            )
            if st.button("Submit Answer", key=f"btn_submit_text_{idx}"):
                if text_input.strip():
                    st.session_state["answers_db"][idx] = text_input.strip()
                    st.session_state[mic_active_key] = False
                    st.rerun()

    # ── Ideal Answer (Show Answer toggled) ──
    if st.session_state[show_answer_key]:
        st.markdown(
            '<div class="answer-label answer-label-ideal">✓ Ideal Answer</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="ideal-answer-box">{ideal_answer}</div>',
            unsafe_allow_html=True,
        )

    # ── User's Transcribed Answer (Persistent in DB) ──
    if saved_user_answer is not None:
        st.markdown(
            '<div class="answer-label answer-label-user">📝 Your Transcribed Answer</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="user-answer-box">{saved_user_answer}</div>',
            unsafe_allow_html=True,
        )
    elif not st.session_state[mic_active_key]:
        st.markdown(
            """
            <div class="empty-answer-box">
                Click "Give Answer" or "Retry" to record your response...
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Close the qa-card div
    st.markdown('</div>', unsafe_allow_html=True)
