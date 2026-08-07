"""
frontend/interview.py
Interview configuration widgets: difficulty, type, experience level,
and number of questions. Returns a plain dict the rest of the app can
pass straight into backend.question_generator.generate_interview().
"""

import streamlit as st

import config


def render_interview_config() -> dict:
    st.subheader("2. Configure Your Interview")

    col1, col2 = st.columns(2)

    with col1:
        difficulty = st.selectbox("Difficulty", config.DIFFICULTY_OPTIONS, index=1)
        experience = st.selectbox("Experience Level", config.EXPERIENCE_OPTIONS, index=0)

    with col2:
        interview_type = st.selectbox("Interview Type", config.INTERVIEW_TYPE_OPTIONS, index=0)
        question_count_choice = st.selectbox(
            "Number of Questions", config.QUESTION_COUNT_OPTIONS, index=0
        )

    if question_count_choice == "Custom":
        question_count = st.slider(
            "Custom question count",
            min_value=config.CUSTOM_QUESTION_MIN,
            max_value=config.CUSTOM_QUESTION_MAX,
            value=8,
        )
    else:
        question_count = int(question_count_choice)

    return {
        "difficulty": difficulty,
        "interview_type": interview_type,
        "experience": experience,
        "question_count": question_count,
    }
