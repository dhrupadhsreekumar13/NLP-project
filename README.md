# Camera-Assisted Translator

A speech translator that uses the phone's camera to resolve ambiguous
pointing words ("this", "that", "there") before translating — fixing a real
gap in audio-only translators like Google Translate's conversation mode.

> Final-year NLP project — built with a Flutter mobile app + Python FastAPI
> backend, developed using the Antigravity IDE.

## How it works

1. The **Flutter app** on your phone captures a short audio clip + a camera
   frame and sends both to the backend over WiFi.
2. The **FastAPI backend** (running on a laptop) runs:
   - `faster-whisper` to transcribe the audio
   - `YOLOv8` to detect objects in the camera frame
   - A resolver that swaps "that" -> the detected object's name
   - `IndicTrans2` to translate the resolved sentence into Malayalam
3. The translated result is sent back to the phone and displayed.

```
Phone (Flutter)  --WiFi-->  Laptop (FastAPI)
  camera + mic                Whisper -> YOLO -> Resolver -> Translator
                  <--WiFi--   translated text
```

## Project structure

```
backend/            Python FastAPI server (all the AI happens here)
  app/
    api/             WebSocket/HTTP endpoints
    core/            Settings/config
    models/          Shared data schemas (Pydantic)
    services/        Whisper, YOLO, resolver, translation logic
mobile_app/         Flutter app (camera/mic capture + UI)
docs/               Architecture notes, demo script, report material
.antigravity/       Project spec read by the Antigravity agent
```

## Getting started (backend)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Then visit `http://localhost:8000` — you should see a JSON health check
response.

## Getting started (mobile app)

See `mobile_app/README.md` (added once the Flutter app is scaffolded).

## Team

| Area | Owner |
|---|---|
| AI pipeline (`backend/app/services/`) | Person A |
| API + Mobile app (`backend/app/api/`, `mobile_app/`) | Person B |

## Status

🚧 MVP in progress. See `.antigravity/PROJECT_SPEC.md` for current milestone.
