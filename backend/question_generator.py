"""
backend/question_generator.py
Top-level orchestration: given parsed resume text and an interview
configuration, builds prompts, calls the model, and returns structured
Q&A pairs. This is the single function the Streamlit frontend should
call — it shouldn't need to know about prompts/ or backend/model.py.
"""

from backend.formatter import parse_qa_response
from backend.model import call_model, ModelError
from backend.prompt_builder import build_full_prompt
from backend.validator import validate_interview_config


class QuestionGenerationError(Exception):
    """Raised when the end-to-end generation pipeline fails."""
    pass


def generate_interview(
    resume_text: str,
    difficulty: str,
    interview_type: str,
    experience: str,
    question_count,
) -> list[dict]:
    """
    Full pipeline: validate config -> build prompts -> call Kimi via
    Ollama -> parse response into structured Q&A pairs.
    """
    normalized_count = validate_interview_config(
        difficulty=difficulty,
        interview_type=interview_type,
        experience=experience,
        question_count=question_count,
    )

    prompts = build_full_prompt(
        resume_text=resume_text,
        difficulty=difficulty,
        interview_type=interview_type,
        experience=experience,
        question_count=normalized_count,
    )

    try:
        raw_response = call_model(
            system_prompt=prompts["system"],
            user_prompt=prompts["user"],
        )
    except ModelError as exc:
        raise QuestionGenerationError(str(exc)) from exc

    qa_pairs = parse_qa_response(raw_response)

    # If the model under- or over-generated, trust the response as-is
    # rather than silently dropping content — the UI can surface a
    # gentle notice if len(qa_pairs) != normalized_count.
    return qa_pairs
