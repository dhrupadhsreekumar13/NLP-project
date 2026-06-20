# PROJECT_SPEC.md
This file is read by the Antigravity agent before each session. Keep it updated as the project evolves — it is the single source of truth for project context.

## Project Name
Camera-Assisted Translator (working title)

## One-line description
A speech translator that uses the phone's camera to resolve ambiguous pointing
words ("this", "that", "there") into the actual object being referred to,
before translating the sentence — solving a real failure mode in audio-only
translators like Google Translate's conversation mode.

## Problem statement
Audio-only translation cannot disambiguate deictic/pointing language. "Put
that there" translates literally and uselessly because the translator has no
visual context. This project adds a camera-based object-detection layer that
resolves "that" -> the actual object name before translation happens.

## Architecture (high level)
Phone (Flutter app) --WiFi--> Laptop (FastAPI backend) --> Translated text/audio back to phone

The phone NEVER runs the AI models. It only captures camera frames + audio
and renders results. All heavy ML (Whisper, YOLO, MediaPipe, translation)
runs on the backend.

## Tech stack
- Mobile: Flutter (Dart), camera + microphone capture, WebSocket client
- Backend: Python 3.11, FastAPI, WebSockets
- Speech-to-text: faster-whisper
- Object detection: Ultralytics YOLOv8n
- Pointing/gesture (stretch goal): MediaPipe Hands
- Translation: AI4Bharat IndicTrans2 (preferred for English->Malayalam) or
  NLLB-200 as fallback. MarianMT is NOT reliable for English->Malayalam —
  do not use it for this language pair without verifying the checkpoint
  exists.
- Communication protocol: WebSocket (phone <-> backend), JSON messages +
  binary frames for audio/image

## Folder ownership (team of 2)
- Person A: backend/app/services/ (Whisper, YOLO, resolver, translation logic)
- Person B: backend/app/api/ + mobile_app/ (WebSocket endpoints, Flutter app)
- Shared, edit carefully: backend/app/models/ (data schemas both sides depend on)

## Coding conventions
- Python: type hints everywhere, Pydantic models for all API request/response
  shapes, black formatting, docstrings on every public function
- Dart: standard Flutter lint rules
- Commit messages: short imperative sentences ("Add YOLO detection service",
  not "added stuff")
- No secrets/API keys committed. Use backend/.env (gitignored)

## Current milestone
MVP: laptop webcam + local mic test harness working end-to-end
(speech -> resolved text -> translation), BEFORE wiring up the phone.
Mobile integration is phase 2.

## Out of scope for MVP
- Full pointing-gesture detection (MediaPipe) — stretch goal only
- Multi-language support beyond English -> Malayalam
- Offline/on-device inference
