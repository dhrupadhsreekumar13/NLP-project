"""
Reference resolution: replaces ambiguous pointing words ("this", "that",
"these", "those") with the name of the most likely object detected by the
camera.

This is the "secret sauce" of the project — the MVP version just picks the
highest-confidence detected object. The stretch goal (MediaPipe pointing
detection) will replace this with finger-direction -> bounding-box matching.

Owned by: Person A (AI pipeline)
"""
import re

from app.models.schemas import FrameDetectionResult, ResolvedSentence

AMBIGUOUS_WORDS = ["this", "that", "these", "those"]


def resolve_references(text: str, detections: FrameDetectionResult) -> ResolvedSentence:
    """
    Replace ambiguous pointing words in `text` with the most likely object
    name from `detections`.

    MVP strategy: pick the single highest-confidence detected object and use
    it for every ambiguous word found. This is intentionally simple —
    upgrade to pointing-direction matching once MediaPipe is wired in.

    Args:
        text: transcribed sentence, e.g. "put that on the table"
        detections: objects detected in the current camera frame

    Returns:
        ResolvedSentence with the original text, the resolved text, and a
        record of which words were replaced with what.
    """
    if not detections.objects:
        return ResolvedSentence(original_text=text, resolved_text=text, replacements={})

    best_object = max(detections.objects, key=lambda obj: obj.confidence)
    replacements: dict[str, str] = {}
    resolved_text = text

    for word in AMBIGUOUS_WORDS:
        pattern = re.compile(rf"\b{word}\b", flags=re.IGNORECASE)
        if pattern.search(resolved_text):
            replacements[word] = best_object.label
            resolved_text = pattern.sub(f"the {best_object.label}", resolved_text, count=1)
            break  # MVP: resolve only the first ambiguous word found

    return ResolvedSentence(
        original_text=text,
        resolved_text=resolved_text,
        replacements=replacements,
    )
