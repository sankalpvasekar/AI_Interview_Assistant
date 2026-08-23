"""
frontend/upload.py
Resume upload card matching exact Stitch Lumina design with full Streamlit interactivity.
"""
# pyrefly: ignore [missing-import]
import streamlit as st

from backend.resume_parser import parse_resume, ResumeParsingError
from backend.utils import save_uploaded_file
from backend.validator import validate_uploaded_file, validate_resume_text, ValidationError


def render_upload() -> bool:
    """
    Renders the upload widget inside a styled section card matching Stitch Lumina screen.
    Returns True once a resume has been successfully uploaded and parsed.
    """
    st.markdown(
        """
        <div class="glass-panel" style="border: 2px dashed rgba(255, 45, 120, 0.4); border-radius: 16px; padding: 1.5rem; text-align: center; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.75rem; min-height: 250px;">
            <div style="width: 56px; height: 56px; border-radius: 50%; background: rgba(30, 30, 48, 0.8); display: flex; align-items: center; justify-content: center; font-size: 1.6rem; color: #ff2d78; border: 1px solid rgba(255, 45, 120, 0.3);">
                📄
            </div>
            <div>
                <h3 style="font-size: 1.15rem; font-weight: 700; color: #e8e0f0; margin: 0 0 0.25rem 0;">Upload Resume</h3>
                <p style="font-size: 0.85rem; color: #a098b0; margin: 0;">PDF, DOCX up to 5MB</p>
            </div>
        """,
        unsafe_allow_html=True,
    )

    uploaded_file = st.file_uploader(
        "Upload a PDF or DOCX resume",
        type=["pdf", "docx"],
        accept_multiple_files=False,
        key="resume_uploader",
        label_visibility="collapsed",
    )

    if uploaded_file is None:
        st.session_state.pop("resume_text", None)
        st.session_state.pop("resume_filename", None)
        st.markdown('</div>', unsafe_allow_html=True)
        return False

    if st.session_state.get("resume_filename") == uploaded_file.name and st.session_state.get("resume_text"):
        st.success(f"✓ Active Resume: **{uploaded_file.name}**")
        st.markdown('</div>', unsafe_allow_html=True)
        return True

    try:
        validate_uploaded_file(uploaded_file)
        saved_path = save_uploaded_file(uploaded_file)
        resume_text = parse_resume(saved_path)
        validate_resume_text(resume_text)
    except (ValidationError, ResumeParsingError) as exc:
        st.error(str(exc))
        st.markdown('</div>', unsafe_allow_html=True)
        return False
    except Exception as exc:
        st.error(f"Unexpected error: {exc}")
        st.markdown('</div>', unsafe_allow_html=True)
        return False

    st.session_state["resume_text"] = resume_text
    st.session_state["resume_filename"] = uploaded_file.name

    st.success(f"✓ Parsed: **{uploaded_file.name}**")
    with st.expander("Preview Resume Text"):
        st.text(resume_text[:2000] + ("..." if len(resume_text) > 2000 else ""))

    st.markdown('</div>', unsafe_allow_html=True)
    return True
