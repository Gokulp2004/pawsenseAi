"""
Speech Service — Text-to-Speech (gTTS) and Speech-to-Text (SpeechRecognition)
with graceful fallbacks.
"""
import io
import os
import tempfile
import streamlit as st

try:
    from streamlit_mic_recorder import mic_recorder
except Exception:  # pragma: no cover - component may be unavailable in some environments
    mic_recorder = None


def text_to_speech(text: str, lang: str = "en") -> bytes:
    """Convert text to speech audio bytes using gTTS."""
    try:
        from gtts import gTTS
        tts = gTTS(text=text, lang=lang, slow=False)
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)
        return fp.read()
    except Exception as e:
        st.warning(f"TTS error: {e}")
        return None


def _transcribe_audio_file_like(audio_source) -> str:
    """Convert an audio file-like object to text using SpeechRecognition."""
    try:
        import speech_recognition as sr

        recognizer = sr.Recognizer()

        with sr.AudioFile(audio_source) as source:
            audio_data = recognizer.record(source)
            text = recognizer.recognize_google(audio_data)
        return text
    except ImportError:
        st.warning("SpeechRecognition library not installed. Install with: pip install SpeechRecognition")
        return ""


def _transcribe_audio_bytes(audio_bytes: bytes) -> str:
    """Write audio bytes to a temporary WAV file and transcribe them."""
    if not audio_bytes:
        return ""

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_file:
            temp_file.write(audio_bytes)
            temp_path = temp_file.name

        try:
            return _transcribe_audio_file_like(temp_path)
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)
    except Exception as e:
        st.warning(f"Speech recognition error: {e}")
        return ""
    except Exception as e:
        st.warning(f"Speech recognition error: {e}")
        return ""


def speech_to_text_from_file(audio_file) -> str:
    """Convert uploaded audio file to text using SpeechRecognition."""
    try:
        audio_bytes = audio_file.read()
        return _transcribe_audio_bytes(audio_bytes)
    except Exception as e:
        st.warning(f"Speech recognition error: {e}")
        return ""


def speech_to_text_from_audio_input(audio_input) -> str:
    """Convert browser microphone input to text using SpeechRecognition."""
    try:
        if audio_input is None:
            return ""

        if isinstance(audio_input, dict):
            audio_bytes = audio_input.get("bytes", b"")
        elif hasattr(audio_input, "read"):
            audio_bytes = audio_input.read()
        else:
            audio_bytes = audio_input.getvalue()

        return _transcribe_audio_bytes(audio_bytes)
    except Exception as e:
        st.warning(f"Microphone input error: {e}")
        return ""


def render_audio_player(audio_bytes: bytes, label: str = "🔊 Listen to answer"):
    """Render an audio player in Streamlit."""
    if audio_bytes:
        with st.expander(label):
            st.audio(audio_bytes, format="audio/mp3")


def render_speech_input() -> str:
    """Render voice input with microphone capture and file upload fallback."""
    st.caption("Use your microphone to speak the question, or upload an audio file.")

    voice_input = None
    if mic_recorder is not None:
        voice_input = mic_recorder(
            start_prompt="🎙️ Start recording",
            stop_prompt="⏹ Stop recording",
            just_once=True,
            use_container_width=True,
            format="wav",
            key=f"mic_recorder_{st.session_state.get('audio_key', 0)}",
        )
    elif hasattr(st, "audio_input"):
        voice_input = st.audio_input(
            "🎙️ Speak your question",
            key=f"audio_input_{st.session_state.get('audio_key', 0)}",
            help="Click and record your question from the browser microphone",
        )

    if voice_input is not None:
        with st.spinner("Converting speech to text..."):
            text = speech_to_text_from_audio_input(voice_input)
            if text:
                st.success(f"Recognized: *{text}*")
                return text

    uploaded_audio = st.file_uploader(
        "🎧 Or upload audio",
        type=["wav", "mp3", "ogg", "flac"],
        key=f"audio_upload_{st.session_state.get('audio_key', 0)}",
        help="Upload an audio file to convert to text",
    )
    if uploaded_audio is not None:
        with st.spinner("Converting speech to text..."):
            text = speech_to_text_from_file(uploaded_audio)
            if text:
                st.success(f"Recognized: *{text}*")
                return text
    return ""
