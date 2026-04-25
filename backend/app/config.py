"""Configuration for the backend application."""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env if present (for OpenAI key, etc.)
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent.parent  # repo root
DATA_DIR = BASE_DIR / "data"

TEMPLATE_DIR = DATA_DIR / "templates"
UPLOAD_DIR = DATA_DIR / "uploads"
TMP_DIR = DATA_DIR / "tmp"

# Ensure directories exist
for d in (TEMPLATE_DIR, UPLOAD_DIR, TMP_DIR):
    d.mkdir(parents=True, exist_ok=True)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
