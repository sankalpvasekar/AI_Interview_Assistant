"""
backend/resume_parser.py
Extracts raw text from uploaded resumes (.pdf via PyMuPDF, .docx via
python-docx). Returns cleaned plain text ready for prompting.
"""

from pathlib import Path

import fitz  # PyMuPDF
from docx import Document

from backend.utils import clean_text, truncate_resume_text


class ResumeParsingError(Exception):
    """Raised when a resume file cannot be parsed."""
    pass


def _parse_pdf(file_path: Path) -> str:
    try:
        text_parts = []
        with fitz.open(file_path) as doc:
            for page in doc:
                text_parts.append(page.get_text("text"))
        return "\n".join(text_parts)
    except Exception as exc:
        raise ResumeParsingError(f"Failed to parse PDF resume: {exc}") from exc


def _parse_docx(file_path: Path) -> str:
    try:
        document = Document(file_path)
        parts = [p.text for p in document.paragraphs if p.text.strip()]

        # Also pull text out of tables (many resumes use table layouts)
        for table in document.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        parts.append(cell.text)

        return "\n".join(parts)
    except Exception as exc:
        raise ResumeParsingError(f"Failed to parse DOCX resume: {exc}") from exc


def parse_resume(file_path: Path) -> str:
    """
    Dispatch to the correct parser based on file extension, clean the
    result, and truncate if necessary. Returns final resume text.
    """
    file_path = Path(file_path)
    suffix = file_path.suffix.lower()

    if suffix == ".pdf":
        raw_text = _parse_pdf(file_path)
    elif suffix == ".docx":
        raw_text = _parse_docx(file_path)
    else:
        raise ResumeParsingError(f"Unsupported resume file type: {suffix}")

    cleaned = clean_text(raw_text)
    return truncate_resume_text(cleaned)
