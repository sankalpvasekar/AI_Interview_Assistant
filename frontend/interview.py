"""
frontend/interview.py
Interview configuration form aligned 100% with backend config and validator options.
"""
# pyrefly: ignore [missing-import]
import streamlit as st
import config


def render_interview_config() -> dict:
    # Ensure default difficulty is in config.DIFFICULTY_OPTIONS ("Easy", "Medium", "Hard")
    if "difficulty" not in st.session_state or st.session_state["difficulty"] not in config.DIFFICULTY_OPTIONS:
        st.session_state["difficulty"] = "Medium"

    st.markdown(
        """
        <div class="glass-panel" style="border-radius: 16px; padding: 1.5rem; display: flex; flex-direction: column; gap: 1.25rem;">
        """,
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns(2)

    with c1:
        st.markdown('<label style="font-size:0.85rem; font-weight:600; color:#a098b0;">Interview Type</label>', unsafe_allow_html=True)
        interview_type = st.selectbox(
            "Interview Type",
            config.INTERVIEW_TYPE_OPTIONS,
            index=0,
            label_visibility="collapsed",
            key="config_type_select",
        )

    with c2:
        st.markdown('<label style="font-size:0.85rem; font-weight:600; color:#a098b0;">Experience Level</label>', unsafe_allow_html=True)
        experience = st.selectbox(
            "Experience Level",
            config.EXPERIENCE_OPTIONS,
            index=0,
            label_visibility="collapsed",
            key="config_exp_select",
        )

    c3, c4 = st.columns(2)

    with c3:
        st.markdown('<label style="font-size:0.85rem; font-weight:600; color:#a098b0;">Difficulty</label>', unsafe_allow_html=True)
        d_col1, d_col2, d_col3 = st.columns(3)
        with d_col1:
            is_easy = st.session_state["difficulty"] == "Easy"
            if st.button("Easy", key="btn_diff_easy", type="primary" if is_easy else "secondary", use_container_width=True):
                st.session_state["difficulty"] = "Easy"
                st.rerun()
        with d_col2:
            is_med = st.session_state["difficulty"] == "Medium"
            if st.button("Medium", key="btn_diff_med", type="primary" if is_med else "secondary", use_container_width=True):
                st.session_state["difficulty"] = "Medium"
                st.rerun()
        with d_col3:
            is_hard = st.session_state["difficulty"] == "Hard"
            if st.button("Hard", key="btn_diff_hard", type="primary" if is_hard else "secondary", use_container_width=True):
                st.session_state["difficulty"] = "Hard"
                st.rerun()

    with c4:
        st.markdown(
            f'<div style="display:flex; justify-content:space-between;"><label style="font-size:0.85rem; font-weight:600; color:#a098b0;">Question Count</label><span style="color:#ff2d78; font-size:0.85rem; font-weight:600;">{st.session_state.get("config_qcount", 5)} (Selected)</span></div>',
            unsafe_allow_html=True,
        )
        question_count = st.slider(
            "Question Count",
            min_value=config.CUSTOM_QUESTION_MIN,
            max_value=config.CUSTOM_QUESTION_MAX,
            value=5,
            label_visibility="collapsed",
            key="config_qcount",
        )

    st.markdown("</div>", unsafe_allow_html=True)

    return {
        "difficulty": st.session_state["difficulty"],
        "interview_type": interview_type,
        "experience": experience,
        "question_count": question_count,
    }
