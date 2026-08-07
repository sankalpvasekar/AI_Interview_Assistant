"""
frontend/upload.py
Resume upload widget. Handles saving, parsing, and validating the
uploaded file, and stores the extracted text in session_state so the
rest of the app never has to touch the raw file again.
"""

import streamlit as st

from backend.resume_parser import parse_resume, ResumeParsingError
from backend.utils import save_uploaded_file
from backend.validator import validate_uploaded_file, validate_resume_text, ValidationError


def render_upload() -> bool:
    """
    Renders the upload widget. Returns True once a resume has been
    successfully uploaded and parsed (text stored in session_state).
    """
    st.subheader("1. Upload Your Resume")

    uploaded_file = st.file_uploader(
        "Upload a PDF or DOCX resume",
        type=["pdf", "docx"],
        accept_multiple_files=False,
        key="resume_uploader",
    )

    if uploaded_file is None:
        st.session_state.pop("resume_text", None)
        st.session_state.pop("resume_filename", None)
        return False

    # Avoid re-parsing on every rerun if it's the same file
    if st.session_state.get("resume_filename") == uploaded_file.name and st.session_state.get("resume_text"):
        st.success(f"Using previously parsed resume: **{uploaded_file.name}**")
        return True

    try:
        validate_uploaded_file(uploaded_file)
        saved_path = save_uploaded_file(uploaded_file)
        resume_text = parse_resume(saved_path)
        validate_resume_text(resume_text)
    except (ValidationError, ResumeParsingError) as exc:
        st.error(str(exc))
        return False
    except Exception as exc:  # noqa: BLE001 - surface unexpected errors to the user
        st.error(f"Unexpected error while processing resume: {exc}")
        return False

    st.session_state["resume_text"] = resume_text
    st.session_state["resume_filename"] = uploaded_file.name

    st.success(f"Resume parsed successfully: **{uploaded_file.name}**")
    with st.expander("Preview extracted resume text"):
        st.text(resume_text[:3000] + ("..." if len(resume_text) > 3000 else ""))

    return True
