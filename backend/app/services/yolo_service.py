"""
Object detection service using Ultralytics YOLOv8.

Owned by: Person A (AI pipeline)
"""
from ultralytics import YOLO

from app.core.config import settings
from app.models.schemas import DetectedObject, FrameDetectionResult

_model: YOLO | None = None


def get_model() -> YOLO:
    """Lazily load the YOLO model once and reuse it."""
    global _model
    if _model is None:
        _model = YOLO(settings.yolo_model_path)
    return _model


def detect_objects(image_path: str) -> FrameDetectionResult:
    """
    Run object detection on a single camera frame.

    Args:
        image_path: path to an image file on disk.

    Returns:
        FrameDetectionResult listing every object found above the
        confidence threshold.
    """
    model = get_model()
    results = model(image_path, conf=settings.yolo_confidence_threshold)
    result = results[0]

    objects = [
        DetectedObject(
            label=model.names[int(box.cls)],
            confidence=float(box.conf),
            bbox=tuple(float(v) for v in box.xyxy[0].tolist()),
        )
        for box in result.boxes
    ]

    height, width = result.orig_shape
    return FrameDetectionResult(objects=objects, frame_width=width, frame_height=height)
