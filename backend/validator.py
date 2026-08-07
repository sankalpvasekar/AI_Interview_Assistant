"""
backend/validator.py
Validates uploaded files and interview configuration before any
parsing or model call happens, so errors surface early and clearly.
"""

from pathlib import Path

import config


class ValidationError(Exception):
    """Raised when user input fails validation. Message is user-facing."""
    pass


def validate_uploaded_file(uploaded_file) -> None:
    """
    Validate a Streamlit UploadedFile: extension and size.
    Raises ValidationError with a friendly message on failure.
    """
    if uploaded_file is None:
        raise ValidationError("Please upload a resume before starting the interview.")

    suffix = Path(uploaded_file.name).suffix.lower()
    if suffix not in config.ALLOWED_EXTENSIONS:
        allowed = ", ".join(sorted(config.ALLOWED_EXTENSIONS))
        raise ValidationError(f"Unsupported file type '{suffix}'. Allowed types: {allowed}")

    size_mb = uploaded_file.size / (1024 * 1024)
    if size_mb > config.MAX_FILE_SIZE_MB:
        raise ValidationError(
            f"File is too large ({size_mb:.1f} MB). Max allowed size is "
            f"{config.MAX_FILE_SIZE_MB} MB."
        )


def validate_resume_text(resume_text: str) -> None:
    """
    Make sure parsing actually produced usable text (guards against
    scanned/image-only PDFs or empty/corrupted DOCX files).
    """
    if not resume_text or not resume_text.strip():
        raise ValidationError(
            "Could not extract any readable text from the resume. "
            "If this is a scanned/image-based PDF, please upload a text-based file."
        )

    if len(resume_text.strip()) < 50:
        raise ValidationError(
            "Extracted resume text looks too short to be meaningful. "
            "Please check the file and try again."
        )


def validate_interview_config(
    difficulty: str,
    interview_type: str,
    experience: str,
    question_count,
) -> int:
    """
    Validate the interview configuration and return a normalized,
    guaranteed-integer question_count (handles the 'Custom' option).
    """
    if difficulty not in config.DIFFICULTY_OPTIONS:
        raise ValidationError(f"Invalid difficulty selection: {difficulty}")

    if interview_type not in config.INTERVIEW_TYPE_OPTIONS:
        raise ValidationError(f"Invalid interview type selection: {interview_type}")

    if experience not in config.EXPERIENCE_OPTIONS:
        raise ValidationError(f"Invalid experience level selection: {experience}")

    try:
        count = int(question_count)
    except (TypeError, ValueError):
        raise ValidationError("Please provide a valid number of questions.")

    if not (config.CUSTOM_QUESTION_MIN <= count <= config.CUSTOM_QUESTION_MAX):
        raise ValidationError(
            f"Number of questions must be between {config.CUSTOM_QUESTION_MIN} "
            f"and {config.CUSTOM_QUESTION_MAX}."
        )

    return count
