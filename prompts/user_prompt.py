"""
prompts/user_prompt.py
Builds the dynamic user-role prompt: the parsed resume text plus the
selected interview configuration. Kept separate from system_prompt.py
so persona/rules and data/context never get tangled together.
"""


def build_user_prompt(
    resume_text: str,
    difficulty: str,
    interview_type: str,
    experience: str,
    question_count: int,
) -> str:
    """
    Compose the user message sent alongside the system prompt.
    """
    return f"""
CANDIDATE RESUME (verbatim, extracted from uploaded file):
------------------------------------------------------------
{resume_text.strip()}
------------------------------------------------------------

INTERVIEW CONFIGURATION:
- Difficulty: {difficulty}
- Interview Type: {interview_type}
- Candidate Experience Level: {experience}
- Number of Questions Required: {question_count}

TASK:
Using ONLY the resume content above, generate {question_count} personalized
interview questions with ideal answers, following the output format and
constraints defined in your system instructions.
""".strip()
