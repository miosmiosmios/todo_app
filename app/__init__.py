"""Hier wird die Flask-App zentral aufgebaut.

In diesem Modul wird die Anwendung zusammengesetzt. Die Konfiguration,
die Erweiterungen und die einzelnen Blueprints werden hier verbunden,
damit die Weboberfläche und die API mit derselben App laufen.
"""

from flask import Flask
from flask_login import LoginManager

from .config import Config
from .models import db, User


login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message = ""


def create_app() -> Flask:
    """Erstellt die komplette Flask-App.

    In dieser Funktion werden alle wichtigen Teile der Anwendung verbunden.
    Dazu gehören die Konfiguration, die Datenbank, Flask-Login und die
    verschiedenen Blueprints für Login, Tasks und API.

    Returns:
        Flask: Die fertig konfigurierte Flask-Anwendung.
    """
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    # Hier werden die drei Hauptteile der Anwendung eingebunden:
    # Authentifizierung, Task-Verwaltung und API.
    from .auth_routes import auth_bp
    from .task_routes import task_bp
    from .api_routes import api_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(task_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    @app.cli.command("init-db")
    def init_db_command() -> None:
        """Legt die Datenbanktabellen für das Projekt an.

        Der Befehl ist praktisch für das erste Setup, weil damit die
        Tabellen direkt aus den SQLAlchemy-Modellen erstellt werden.

        Returns:
            None: Die Funktion gibt nichts zurück.
        """
        db.create_all()
        print("Database tables created.")

    return app


@login_manager.user_loader
def load_user(user_id: str):
    """Lädt einen Benutzer aus der Session nach.

    Flask-Login speichert in der Session nur die ID vom Benutzer. Mit dieser
    Funktion wird bei einem Request der passende Benutzer aus der Datenbank
    geholt, damit geschützte Seiten wissen, wer gerade eingeloggt ist.

    Args:
        user_id (str): Die Benutzer-ID aus der Session.

    Returns:
        User | None: Der gefundene Benutzer oder ``None``.
    """
    return User.query.get(int(user_id))
