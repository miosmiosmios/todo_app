"""Datenbankmodelle fuer Benutzer und Tasks."""

import secrets
from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash


db = SQLAlchemy()


class User(UserMixin, db.Model):
    """Benutzermodell mit Authentifizierung und API-Token."""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    api_token = db.Column(db.String(128), unique=True, nullable=False)

    tasks = db.relationship("Task", backref="user", lazy=True)

    def set_password(self, password: str) -> None:
        """Passwort des Benutzers hashen und speichern."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        """Passwort gegen den gespeicherten Hash pruefen."""
        return check_password_hash(self.password_hash, password)

    def ensure_api_token(self) -> None:
        """Sicherstellen, dass der Benutzer ein API-Token hat."""
        if not self.api_token:
            self.api_token = secrets.token_hex(32)


class Task(db.Model):
    """Task-Modell, das zu einem Benutzer gehoert."""
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(50), nullable=False)
    is_done = db.Column(db.Boolean, default=False, nullable=False)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)






