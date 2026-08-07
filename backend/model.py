"""
backend/model.py
Handles the actual connection to Ollama and the call to the Kimi model
(kimi-k2.7-code:cloud by default, configurable via config.py / .env).

This is the ONLY file that should ever import `ollama` — every other
module talks to this file, not to Ollama directly. That keeps a future
provider swap (e.g. back to a local-only model, or a different cloud
model) to a single-file change.
"""

import ollama

import config


class ModelError(Exception):
    """Raised when the model call fails or returns something unusable."""
    pass


def _get_client() -> ollama.Client:
    """
    Build an Ollama client pointed at the configured host. Using an
    explicit Client (rather than the module-level default) makes the
    host configurable without env-var surprises.
    """
    return ollama.Client(host=config.OLLAMA_HOST)


def call_model(system_prompt: str, user_prompt: str) -> str:
    """
    Send a single chat completion request to the configured Kimi model
    via Ollama and return the raw text response.

    Works with both local Ollama models and Ollama's hosted "cloud"
    models (e.g. tags ending in ':cloud') as long as `ollama pull
    <model>` / cloud auth has already been set up on this machine —
    the client call itself is identical either way.
    """
    client = _get_client()

    try:
        response = client.chat(
            model=config.MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            options={
                "temperature": config.MODEL_TEMPERATURE,
                "top_p": config.MODEL_TOP_P,
                "num_ctx": config.MODEL_NUM_CTX,
            },
        )
    except ollama.ResponseError as exc:
        # Common case: model not pulled locally yet.
        raise ModelError(
            f"Ollama returned an error calling '{config.MODEL_NAME}': {exc}. "
            f"If this model isn't pulled yet, run: ollama pull {config.MODEL_NAME}"
        ) from exc
    except Exception as exc:
        raise ModelError(
            f"Could not reach Ollama at {config.OLLAMA_HOST}. Is the Ollama "
            f"daemon running? Original error: {exc}"
        ) from exc

    content = (response or {}).get("message", {}).get("content", "").strip()

    if not content:
        raise ModelError("The model returned an empty response. Please try again.")

    return content


def check_model_available() -> bool:
    """
    Best-effort check that the configured model is visible to this
    Ollama instance. Useful for a startup health check / sidebar
    status indicator in the Streamlit app.
    """
    try:
        client = _get_client()
        models_response = client.list()
        available_names = {m.get("model") or m.get("name") for m in models_response.get("models", [])}
        return config.MODEL_NAME in available_names
    except Exception:
        return False
