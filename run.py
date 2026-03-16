"""Einfacher Startpunkt für die lokale Entwicklung.

Diese Datei ist praktisch, um die Anwendung lokal zu starten. Die eigentliche
Konfiguration passiert aber weiterhin in der App-Factory.
"""

from app import create_app

app = create_app()

if __name__ == "__main__":
    # Der Debug-Modus ist nur für die lokale Entwicklung gedacht.
    app.run(debug=True)
