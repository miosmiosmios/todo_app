"""App-Factory, Erweiterungs-Setup, Blueprint-Registrierung und CLI-Befehle."""

from flask import Flask
from flask_login import LoginManager

from .config import Config
from .models import db, User


login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message = ""


def create_app() -> Flask:
    """Flask-Anwendungsinstanz erstellen und konfigurieren."""
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    from .auth_routes import auth_bp
    from .task_routes import task_bp
    from .api_routes import api_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(task_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    @app.cli.command("init-db")
    def init_db_command() -> None:
        """Datenbanktabellen initialisieren."""
        db.create_all()
        print("Database tables created.")

    return app


@login_manager.user_loader
def load_user(user_id: str):
    """Flask-Login-User-Loader anhand der ID."""
    return User.query.get(int(user_id))




