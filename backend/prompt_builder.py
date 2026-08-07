"""
backend/prompt_builder.py
Thin orchestration layer that pulls together the system + user prompts
from the prompts/ package based on resume text and interview config.
Keeping this separate from prompts/ itself means the prompt *templates*
stay isolated from the *wiring* that assembles them.
"""

from prompts.system_prompt import build_system_prompt
from prompts.user_prompt import build_user_prompt


def build_full_prompt(
    resume_text: str,
    difficulty: str,
    interview_type: str,
    experience: str,
    question_count: int,
) -> dict:
    """
    Returns a dict with 'system' and 'user' keys, ready to be passed
    straight into backend.model.generate_interview().
    """
    system_prompt = build_system_prompt(
        difficulty=difficulty,
        interview_type=interview_type,
        experience=experience,
        question_count=question_count,
    )
    user_prompt = build_user_prompt(
        resume_text=resume_text,
        difficulty=difficulty,
        interview_type=interview_type,
        experience=experience,
        question_count=question_count,
    )
    return {"system": system_prompt, "user": user_prompt}
