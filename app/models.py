"""In diesem Modul sind die Datenbankmodelle definiert.

Hier wird festgelegt, welche Daten in der Datenbank gespeichert werden und wie
Benutzer und Tasks zusammenhängen. Außerdem liegen hier Hilfsmethoden für
Login, Passwort-Hashing und API-Token.
"""

import secrets
from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash


# Diese SQLAlchemy-Instanz wird später in der App-Factory mit der App
# verbunden.
db = SQLAlchemy()


class User(UserMixin, db.Model):
    """Stellt einen Benutzer der Anwendung dar.

    Ein Benutzer kann sich über die Weboberfläche einloggen und hat
    zusätzlich ein API-Token für den Zugriff auf die API.
    """

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    api_token = db.Column(db.String(128), unique=True, nullable=False)

    # Über diese Beziehung kann man die Tasks von einem Benutzer direkt
    # zuordnen und abfragen.
    tasks = db.relationship("Task", backref="user", lazy=True)

    def set_password(self, password: str) -> None:
        """Speichert ein Passwort nicht direkt, sondern als Hash.

        Das ist wichtig für die Sicherheit. Falls jemand Zugriff auf die
        Datenbank bekommen sollte, stehen dort nicht die echten Passwörter,
        sondern nur die Hashwerte.

        Args:
            password (str): Das Passwort im Klartext.

        Returns:
            None: Die Funktion setzt nur den Passwort-Hash.
        """
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        """Prüft ein eingegebenes Passwort gegen den gespeicherten Hash.

        Diese Methode wird beim Login gebraucht. So kann geprüft werden, ob
        das Passwort stimmt, ohne dass das echte Passwort gespeichert wird.

        Args:
            password (str): Das eingegebene Passwort.

        Returns:
            bool: ``True`` wenn das Passwort passt, sonst ``False``.
        """
        return check_password_hash(self.password_hash, password)

    def ensure_api_token(self) -> None:
        """Erzeugt ein API-Token, falls noch keines vorhanden ist.

        Das Token wird für die Token-Authentifizierung in der API gebraucht.
        Es wird nur neu erstellt, wenn das Feld noch leer ist.

        Returns:
            None: Die Funktion setzt bei Bedarf das API-Token.
        """
        if not self.api_token:
            self.api_token = secrets.token_hex(32)


class Task(db.Model):
    """Stellt eine einzelne Aufgabe dar.

    Jede Task gehört genau zu einem Benutzer. Darauf bauen die
    Weboberfläche und auch die API auf.
    """

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(50), nullable=False)
    is_done = db.Column(db.Boolean, default=False, nullable=False)

    # Über den Fremdschlüssel ist klar, zu welchem Benutzer die Task gehört.
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
