"""
Shared data schemas for the translation pipeline.

These define the "shape" of data passed between services and over the
WebSocket connection to the phone. Both team members should treat this file
as a contract — discuss changes here before editing, since both api/ and
services/ depend on it.
"""
from pydantic import BaseModel


class DetectedObject(BaseModel):
    """A single object detected by YOLO in one camera frame."""
    label: str
    confidence: float
    bbox: tuple[float, float, float, float]  # x1, y1, x2, y2 (pixels)


class FrameDetectionResult(BaseModel):
    """All objects detected in one camera frame."""
    objects: list[DetectedObject]
    frame_width: int
    frame_height: int


class TranscriptionResult(BaseModel):
    """Output of speech-to-text."""
    text: str
    language: str
    confidence: float | None = None


class ResolvedSentence(BaseModel):
    """Result after replacing ambiguous pronouns with detected object names."""
    original_text: str
    resolved_text: str
    replacements: dict[str, str]  # e.g. {"that": "bottle"}


class TranslationResult(BaseModel):
    """Final translated output."""
    source_text: str
    translated_text: str
    source_lang: str
    target_lang: str


class PipelineResult(BaseModel):
    """The full end-to-end result sent back to the phone."""
    transcription: TranscriptionResult
    detections: FrameDetectionResult
    resolved: ResolvedSentence
    translation: TranslationResult
