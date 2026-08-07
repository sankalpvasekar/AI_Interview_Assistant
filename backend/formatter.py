"""
backend/formatter.py
Converts the raw "Q1: ... A1: ..." text returned by the model into a
structured list of {question, answer} dicts, and provides renderers
for both the on-screen result view and the downloadable report file.
"""

import re

QA_PATTERN = re.compile(
    r"Q(\d+):\s*(.*?)\s*A\1:\s*(.*?)(?=(?:Q\d+:)|\Z)",
    re.DOTALL,
)


def parse_qa_response(raw_text: str) -> list[dict]:
    """
    Parse model output following the 'Q<n>: ... A<n>: ...' contract
    defined in prompts/system_prompt.py. Falls back to a single
    unparsed block if the model didn't follow the format, so the user
    still sees *something* useful instead of a hard failure.
    """
    matches = QA_PATTERN.findall(raw_text)

    if not matches:
        return [{
            "number": 1,
            "question": "Generated Interview Content",
            "answer": raw_text.strip(),
        }]

    qa_pairs = []
    for number_str, question, answer in matches:
        qa_pairs.append({
            "number": int(number_str),
            "question": question.strip(),
            "answer": answer.strip(),
        })

    qa_pairs.sort(key=lambda item: item["number"])
    return qa_pairs


def format_for_display(qa_pairs: list[dict]) -> str:
    """
    Markdown-friendly rendering used inside the Streamlit result page.
    """
    blocks = []
    for item in qa_pairs:
        blocks.append(
            f"### Question {item['number']}\n\n"
            f"{item['question']}\n\n"
            f"**Ideal Answer:**\n\n{item['answer']}"
        )
    return "\n\n---\n\n".join(blocks)


def format_for_download(qa_pairs: list[dict], candidate_meta: dict | None = None) -> str:
    """
    Plain-text rendering used for the downloadable report saved via
    backend/utils.save_report().
    """
    lines = []
    if candidate_meta:
        lines.append("AI-GENERATED INTERVIEW REPORT")
        lines.append("=" * 40)
        for key, value in candidate_meta.items():
            lines.append(f"{key}: {value}")
        lines.append("=" * 40)
        lines.append("")

    for item in qa_pairs:
        lines.append(f"Question {item['number']}")
        lines.append(item["question"])
        lines.append("")
        lines.append("Ideal Answer")
        lines.append(item["answer"])
        lines.append("")
        lines.append("-" * 40)
        lines.append("")

    return "\n".join(lines).strip()
