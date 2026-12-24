"""Конфигурация приложения Notes Manager."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "notes.db"
EXPORT_DIR = BASE_DIR / "exports"

APP_NAME = "Notes Manager"

APP_VERSION = "1.0.0"