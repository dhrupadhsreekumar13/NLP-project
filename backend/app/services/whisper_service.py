"""
Speech-to-text service using faster-whisper.

Owned by: Person A (AI pipeline)
"""
from faster_whisper import WhisperModel

from app.core.config import settings
from app.models.schemas import TranscriptionResult

_model: WhisperModel | None = None


def get_model() -> WhisperModel:
    """Lazily load the Whisper model once and reuse it (loading is slow)."""
    global _model
    if _model is None:
        _model = WhisperModel(
            settings.whisper_model_size,
            device=settings.whisper_device,
            compute_type=settings.whisper_compute_type,
        )
    return _model


def transcribe_audio(audio_path: str) -> TranscriptionResult:
    """
    Transcribe an audio file to text.

    Args:
        audio_path: path to a .wav file on disk.

    Returns:
        TranscriptionResult with the recognized text.
    """
    model = get_model()
    segments, info = model.transcribe(audio_path, beam_size=5)
    text = " ".join(segment.text.strip() for segment in segments)
    return TranscriptionResult(
        text=text,
        language=info.language,
        confidence=info.language_probability,
    )
