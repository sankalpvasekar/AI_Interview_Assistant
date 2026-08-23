"""
config.py
Central configuration for the AI Resume-Based Interview Question & Answer Generator.
All model names, paths, and tunables live here so nothing is hardcoded elsewhere.
"""

import os
from pathlib import Path

# ------------------------------------------------------------------
# Base paths
# ------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
UPLOADS_DIR = BASE_DIR / "uploads"
OUTPUTS_DIR = BASE_DIR / "outputs"
TEMP_DIR = BASE_DIR / "temp"
ASSETS_DIR = BASE_DIR / "assets"

for _dir in (UPLOADS_DIR, OUTPUTS_DIR, TEMP_DIR):
    _dir.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------------
# Model configuration (Ollama)
# ------------------------------------------------------------------
# This is the Ollama model tag to call. Change here only — every other
# file imports MODEL_NAME from this config instead of hardcoding it.
MODEL_NAME = os.getenv("INTERVIEW_MODEL_NAME", "qwen2.5:7b-instruct")
# Ollama host (default local daemon). Override with OLLAMA_HOST env var
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

# Generation parameters
MODEL_TEMPERATURE = float(os.getenv("INTERVIEW_MODEL_TEMPERATURE", "0.4"))
MODEL_TOP_P = float(os.getenv("INTERVIEW_MODEL_TOP_P", "0.9"))
MODEL_NUM_CTX = int(os.getenv("INTERVIEW_MODEL_NUM_CTX", "8192"))
MODEL_TIMEOUT_SECONDS = int(os.getenv("INTERVIEW_MODEL_TIMEOUT", "180"))

# ------------------------------------------------------------------
# Upload constraints
# ------------------------------------------------------------------
ALLOWED_EXTENSIONS = {".pdf", ".docx"}
MAX_FILE_SIZE_MB = 10
MAX_RESUME_CHARACTERS = 20000  # truncate very long resumes before prompting

# ------------------------------------------------------------------
# Interview configuration options (used to populate Streamlit widgets)
# ------------------------------------------------------------------
DIFFICULTY_OPTIONS = ["Easy", "Medium", "Hard"]
INTERVIEW_TYPE_OPTIONS = ["Technical", "Behavioral",
                          "HR", "Mixed", "Coding", "System Design"]
EXPERIENCE_OPTIONS = ["Fresher", "0-1 Years",
                      "1-3 Years", "3-5 Years", "5+ Years"]
QUESTION_COUNT_OPTIONS = [5, 10, 15, 20, "Custom"]
CUSTOM_QUESTION_MIN = 1
CUSTOM_QUESTION_MAX = 30

# ------------------------------------------------------------------
# App metadata
# ------------------------------------------------------------------
APP_TITLE = "AI Resume-Based Interview Question & Answer Generator"
APP_ICON = "🧠"
