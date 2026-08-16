# AI Resume-Based Interview Question & Answer Generator

Video Demonstration :
## 🎥 Project Demo
[![Project Demo](https://img.youtube.com/vi/iTDws-yBzL8/maxresdefault.jpg)](https://www.youtube.com/watch?v=iTDws-yBzL8)

Upload a resume, pick difficulty / type / experience level / question count,
and get back personalized interview questions with ideal answers — generated
by **Kimi (`kimi-k2.7-code:cloud`)** through **Ollama**, using role-based
prompt engineering.

## 1. Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com) installed and running locally
- Access to the `kimi-k2.7-code:cloud` model tag (Ollama cloud) — or swap in
  any local model tag you have pulled (see "Changing the model" below)

## 2. Setup

```bash
# from the project root
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env            # then edit .env if needed
```

Make sure Ollama is running and the model is available:

```bash
ollama pull kimi-k2.7-code:cloud
```

(If `kimi-k2.7-code:cloud` is an Ollama **cloud** model in your setup rather
than a locally pulled one, make sure you're authenticated with
`ollama` for cloud models per your account setup — the app calls it exactly
like any other model tag, so nothing else changes.)

## 3. Run

```bash
streamlit run app.py
```

Then open the URL Streamlit prints (usually `http://localhost:8501`).

## 4. Changing the model

Everything model-related is centralized in **`config.py`**:

```python
MODEL_NAME = os.getenv("INTERVIEW_MODEL_NAME", "kimi-k2.7-code:cloud")
```

To switch models, either:
- Set `INTERVIEW_MODEL_NAME` in your `.env` file, **or**
- Edit the default directly in `config.py`

No other file hardcodes a model name — `backend/model.py` is the single
place that actually calls Ollama.

## 5. Project structure

```text
AI_Interview_Assistant/
├── app.py                     # Streamlit entry point
├── config.py                  # Model + app configuration
├── requirements.txt
├── .env.example
│
├── frontend/
│   ├── home.py                 # Landing page + model status
│   ├── upload.py                # Resume upload UI
│   ├── interview.py             # Interview settings UI
│   ├── animation.py             # Loading animation
│   ├── result.py                 # Display generated Q&A + download
│   └── styles.py                 # Custom CSS
│
├── backend/
│   ├── resume_parser.py         # PDF/DOCX text extraction
│   ├── prompt_builder.py         # Combines system + user prompts
│   ├── model.py                   # Ollama / Kimi model calling
│   ├── question_generator.py      # End-to-end generation pipeline
│   ├── formatter.py                # Parses + formats Q&A output
│   ├── validator.py                # Input validation
│   └── utils.py                     # File/text helpers
│
├── prompts/
│   ├── system_prompt.py         # Role/system prompt (dynamic)
│   └── user_prompt.py            # Resume + config user prompt
│
├── uploads/                    # Saved resume uploads (gitignored)
├── outputs/                    # Generated reports (gitignored)
└── temp/
```

## 6. How the prompting works

- **`prompts/system_prompt.py`** builds the *role* prompt dynamically —
  persona (Technical / HR / Mixed), difficulty calibration, experience
  calibration, and a strict output-format contract (`Q1: ... A1: ...`).
- **`prompts/user_prompt.py`** builds the *data* prompt — the parsed resume
  text plus the chosen configuration.
- **`backend/prompt_builder.py`** just combines the two.
- **`backend/model.py`** sends both as `system` / `user` chat messages to
  Ollama and returns the raw text.
- **`backend/formatter.py`** parses that raw text into structured
  `{question, answer}` pairs using a regex matched against the
  `Qn: / An:` contract, with a graceful fallback if the model ever
  deviates from the format.

## 7. Notes / known limitations

- Scanned/image-only PDFs won't extract text (no OCR step is included).
  `backend/validator.py` catches this and shows a friendly error.
- Very long resumes are truncated to `MAX_RESUME_CHARACTERS` in
  `config.py` before prompting, to stay within context limits.
- If the model output doesn't perfectly match the `Qn:/An:` format,
  `backend/formatter.py` falls back to showing the raw response as a
  single block rather than crashing.
