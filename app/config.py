"""Anwendungskonfiguration aus Umgebungsvariablen laden."""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Konfigurationswerte fuer Flask und Erweiterungen."""
    SECRET_KEY = os.getenv("SECRET_KEY", "change-me-in-env")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "")
    SQLALCHEMY_TRACK_MODIFICATIONS = False


