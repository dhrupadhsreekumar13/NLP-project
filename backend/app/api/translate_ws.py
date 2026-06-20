"""
WebSocket endpoint that the Flutter app connects to.

Protocol (MVP, simple version):
1. Phone connects via WebSocket to ws://<laptop-ip>:8000/ws/translate
2. Phone sends one binary audio chunk (wav) then one binary image (jpg)
   as two consecutive binary frames, prefixed by a small JSON header
   message indicating what's coming (see message contract below).
3. Server runs the full pipeline and sends back a single JSON message
   matching PipelineResult.

This is intentionally simple for the MVP. Owned by: Person B (API + mobile).
"""
import json
import tempfile
from pathlib import Path

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.models.schemas import PipelineResult
from app.services import resolver_service, whisper_service, yolo_service

router = APIRouter()


@router.websocket("/ws/translate")
async def translate_websocket(websocket: WebSocket) -> None:
    await websocket.accept()
    try:
        while True:
            # Expect: 1) JSON header, 2) audio bytes, 3) image bytes
            header_raw = await websocket.receive_text()
            header = json.loads(header_raw)

            audio_bytes = await websocket.receive_bytes()
            image_bytes = await websocket.receive_bytes()

            with tempfile.TemporaryDirectory() as tmp:
                audio_path = Path(tmp) / "audio.wav"
                image_path = Path(tmp) / "frame.jpg"
                audio_path.write_bytes(audio_bytes)
                image_path.write_bytes(image_bytes)

                transcription = whisper_service.transcribe_audio(str(audio_path))
                detections = yolo_service.detect_objects(str(image_path))
                resolved = resolver_service.resolve_references(transcription.text, detections)

                # NOTE: translation_service.translate_text is still a stub —
                # wire this up once IndicTrans2 inference is implemented.
                translation = None  # placeholder until translate_text is implemented

            result = {
                "transcription": transcription.model_dump(),
                "detections": detections.model_dump(),
                "resolved": resolved.model_dump(),
                "translation": translation,
            }
            await websocket.send_json(result)

    except WebSocketDisconnect:
        pass
