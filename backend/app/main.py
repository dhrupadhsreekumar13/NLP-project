"""
FastAPI application entrypoint.

Run locally with:
    uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

The phone must be on the SAME WiFi network as this laptop. Find your
laptop's local IP with `ipconfig` (Windows) or `ifconfig` / `ip a` (Mac/Linux),
then point the Flutter app at ws://<that-ip>:8000/ws/translate
"""
from fastapi import FastAPI

from app.api.translate_ws import router as translate_router

app = FastAPI(title="Camera-Assisted Translator Backend")

app.include_router(translate_router)


@app.get("/")
def health_check() -> dict[str, str]:
    """Simple endpoint to confirm the server is up and reachable from the phone."""
    return {"status": "ok", "message": "Camera-Assisted Translator backend is running"}
