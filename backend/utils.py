"""
backend/utils.py
Small shared helper functions used across the backend: saving uploads,
cleaning text, and writing generated reports to disk.
"""

import re
import uuid
from datetime import datetime
from pathlib import Path

import config


def save_uploaded_file(uploaded_file) -> Path:
    """
    Persist a Streamlit UploadedFile object to the uploads/ directory
    with a collision-safe filename. Returns the saved path.
    """
    original_name = Path(uploaded_file.name)
    safe_stem = re.sub(r"[^a-zA-Z0-9_-]", "_", original_name.stem)
    unique_name = f"{safe_stem}_{uuid.uuid4().hex[:8]}{original_name.suffix.lower()}"
    dest_path = config.UPLOADS_DIR / unique_name

    with open(dest_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return dest_path


def clean_text(text: str) -> str:
    """
    Normalize whitespace and strip odd control characters that PDF/DOCX
    extraction sometimes leaves behind (form feeds, repeated blank lines).
    """
    if not text:
        return ""

    text = text.replace("\x0c", "\n")  # form feed -> newline
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def truncate_resume_text(text: str, max_chars: int = None) -> str:
    """
    Guard against extremely long resumes blowing up the prompt/context
    window. Truncates cleanly at a paragraph boundary when possible.
    """
    max_chars = max_chars or config.MAX_RESUME_CHARACTERS
    if len(text) <= max_chars:
        return text

    truncated = text[:max_chars]
    last_break = truncated.rfind("\n\n")
    if last_break > max_chars * 0.5:
        truncated = truncated[:last_break]

    return truncated.strip() + "\n\n[...resume truncated for length...]"


def generate_report_filename(extension: str = "txt") -> str:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"interview_report_{timestamp}.{extension}"


def save_report(content: str, extension: str = "txt") -> Path:
    """
    Write generated interview content to the outputs/ directory and
    return the path, so it can be offered as a Streamlit download.
    """
    filename = generate_report_filename(extension)
    dest_path = config.OUTPUTS_DIR / filename
    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(content)
    return dest_path
