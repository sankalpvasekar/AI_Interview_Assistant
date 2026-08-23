"""
frontend/microphone.py
Speech-to-text component using Streamlit's audio_input widget
combined with SpeechRecognition for robust audio transcription.
"""

import io
import wave
import streamlit as st

try:
    import speech_recognition as sr
    SPEECH_RECOGNITION_AVAILABLE = True
except ImportError:
    SPEECH_RECOGNITION_AVAILABLE = False


def render_microphone(question_idx: int) -> str | None:
    """
    Renders a microphone input widget for a specific question.
    Transcribes audio recorded by the user.
    """
    if not SPEECH_RECOGNITION_AVAILABLE:
        st.warning(
            "Speech recognition is not available. Install the `speechrecognition` "
            "package to enable voice input: `pip install speechrecognition`"
        )
        return None

    audio_key = f"audio_input_{question_idx}"
    transcribe_key = f"transcribe_btn_{question_idx}"

    col1, col2 = st.columns([3, 1])

    with col1:
        audio_data = st.audio_input(
            "Record your answer",
            key=audio_key,
            label_visibility="collapsed",
        )

    with col2:
        transcribe_clicked = st.button(
            "Transcribe",
            key=transcribe_key,
            use_container_width=True,
            help="Convert your recorded speech to text",
        )

    # Auto-transcribe if audio_data is recorded OR if Transcribe button clicked
    if audio_data is not None:
        if transcribe_clicked or st.session_state.get(f"auto_transcribe_{question_idx}") != audio_data:
            with st.spinner("Transcribing speech to text..."):
                transcribed = _transcribe_audio(audio_data)
                st.session_state[f"auto_transcribe_{question_idx}"] = audio_data
                if transcribed:
                    return transcribed
                else:
                    st.warning("Could not convert audio to text clearly. Please speak into microphone and try again.")
                    return None

    return None


def _transcribe_audio(audio_data) -> str | None:
    """
    Converts audio bytes from st.audio_input to text using SpeechRecognition.
    """
    try:
        recognizer = sr.Recognizer()
        audio_bytes = audio_data.read() if hasattr(audio_data, "read") else audio_data

        if not audio_bytes:
            return None

        # 1. Primary: Use SpeechRecognition's AudioFile helper
        try:
            with io.BytesIO(audio_bytes) as audio_file:
                with sr.AudioFile(audio_file) as source:
                    audio_data_sr = recognizer.record(source)
            text = recognizer.recognize_google(audio_data_sr)
            if text:
                return text
        except Exception:
            pass

        # 2. Fallback: Parse wave header explicitly
        try:
            with io.BytesIO(audio_bytes) as buf:
                with wave.open(buf, 'rb') as wf:
                    sample_rate = wf.getframerate()
                    sample_width = wf.getsampwidth()
                    pcm_data = wf.readframes(wf.getnframes())

            audio_data_sr = sr.AudioData(
                pcm_data,
                sample_rate=sample_rate if sample_rate else 44100,
                sample_width=sample_width if sample_width else 2,
            )
            return recognizer.recognize_google(audio_data_sr)
        except Exception:
            pass

        # 3. Final Fallback: Assume raw 16-bit PCM at 44100Hz
        audio_data_sr = sr.AudioData(audio_bytes, sample_rate=44100, sample_width=2)
        return recognizer.recognize_google(audio_data_sr)

    except sr.UnknownValueError:
        return None
    except sr.RequestError as e:
        st.error(f"Speech recognition service error: {e}")
        return None
    except Exception as e:
        st.error(f"Transcription error: {e}")
        return None
