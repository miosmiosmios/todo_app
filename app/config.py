"""Hier liegen die Grundeinstellungen der Anwendung.

Die Werte werden aus Umgebungsvariablen gelesen. So müssen sensible Daten wie
der Secret Key oder die Datenbankverbindung nicht direkt im Code stehen.
"""

import os
from dotenv import load_dotenv

# Lädt Werte aus der .env-Datei, damit man lokal einfacher arbeiten kann.
load_dotenv()


class Config:
    """Sammelt die wichtigsten Einstellungen für Flask und SQLAlchemy.

    Diese Klasse wird beim Start der App geladen. Danach stehen die Werte
    zentral zur Verfügung und müssen nicht an mehreren Stellen gepflegt
    werden.
    """

    SECRET_KEY = os.getenv("SECRET_KEY", "change-me-in-env")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
