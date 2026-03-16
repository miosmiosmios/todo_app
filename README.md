<!-- README with setup and usage instructions. -->

# Todo App (DBWE Praxisarbeit)

## Voraussetzungen
- Python 3.9+
- MySQL Server

## Setup
1. Virtuelle Umgebung erstellen und aktivieren.
2. Abhaengigkeiten installieren:
   ```
   pip install -r requirements.txt
   ```
3. `.env` aus `.env.example` erstellen und Werte anpassen.
4. Datenbank erstellen (MySQL):
   ```
   CREATE DATABASE todo_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```
5. Tabellen initialisieren:
   ```
   flask --app run.py init-db
   ```
6. App starten:
   ```
   flask --app run.py run
   ```

## Nutzung
- Registrierung unter `/register`
- Login unter `/login`
- Tasks verwalten auf `/`
- API: `GET /api/tasks` mit Header:
  ```
  Authorization: Bearer <token>
  ```

## Sicherheit/Validierung
- Serverseitige Pruefung der Eingaben
- Zugriffsschutz ueber Flask-Login
- API nur lesend und tokenbasiert
