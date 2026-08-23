"""
backend/model.py
Handles the actual connection to Ollama and model calls.
Automatically attempts to start `ollama serve` daemon if offline.
"""

import subprocess
import time
import ollama

import config


class ModelError(Exception):
    """Raised when the model call fails or returns something unusable."""
    pass


def _ensure_ollama_running() -> None:
    """Attempts to auto-launch 'ollama serve' in background if not reachable."""
    try:
        client = ollama.Client(host=config.OLLAMA_HOST)
        client.list()
    except Exception:
        try:
            subprocess.Popen(
                ["ollama", "serve"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=subprocess.CREATE_NO_WINDOW if hasattr(subprocess, "CREATE_NO_WINDOW") else 0,
            )
            time.sleep(2.5)
        except Exception:
            pass


def _get_client() -> ollama.Client:
    return ollama.Client(host=config.OLLAMA_HOST)


def call_model(system_prompt: str, user_prompt: str) -> str:
    """
    Send a single chat completion request to the configured model via Ollama.
    """
    _ensure_ollama_running()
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
        raise ModelError(
            f"Ollama returned an error calling '{config.MODEL_NAME}': {exc}. "
            f"If this model isn't pulled yet, run: ollama pull {config.MODEL_NAME}"
        ) from exc
    except Exception as exc:
        # Try running process once more
        _ensure_ollama_running()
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
        except Exception as retry_exc:
            raise ModelError(
                f"Could not reach Ollama at {config.OLLAMA_HOST}. Is the Ollama "
                f"daemon running? Original error: {retry_exc}"
            ) from retry_exc

    content = (response or {}).get("message", {}).get("content", "").strip()

    if not content:
        raise ModelError("The model returned an empty response. Please try again.")

    return content


def check_model_available() -> bool:
    """
    Best-effort check that the configured model is visible to this Ollama instance.
    """
    try:
        client = _get_client()
        models_response = client.list()
        available_names = {
            m.get("model") or m.get("name")
            for m in models_response.get("models", [])
        }
        return config.MODEL_NAME in available_names
    except Exception:
        _ensure_ollama_running()
        try:
            client = _get_client()
            models_response = client.list()
            available_names = {
                m.get("model") or m.get("name")
                for m in models_response.get("models", [])
            }
            return config.MODEL_NAME in available_names
        except Exception:
            return False
