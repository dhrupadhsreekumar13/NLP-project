"""
Centralized configuration for the backend.

Reads from environment variables / .env file. Never hardcode settings
elsewhere in the codebase — import `settings` from here instead.
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Server
    host: str = "0.0.0.0"  # 0.0.0.0 so the phone on the same WiFi can reach it
    port: int = 8000

    # Whisper
    whisper_model_size: str = "base"  # tiny / base / small / medium / large-v3
    whisper_device: str = "cpu"  # "cuda" if you have an NVIDIA GPU
    whisper_compute_type: str = "int8"  # int8 is fastest on CPU

    # YOLO
    yolo_model_path: str = "yolov8n.pt"  # auto-downloads on first run
    yolo_confidence_threshold: float = 0.5

    # Translation
    translation_model_name: str = "ai4bharat/indictrans2-en-indic-1B"
    source_lang: str = "eng_Latn"
    target_lang: str = "mal_Mlym"  # Malayalam

    class Config:
        env_file = ".env"


settings = Settings()
