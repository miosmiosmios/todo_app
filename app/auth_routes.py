"""Hier sind die Routen für Registrierung, Login und Logout.

Dieses Modul ist für alles rund um die Anmeldung zuständig. Es verarbeitet
die Formulare, greift auf die Datenbank zu und nutzt Flask-Login für die
Session-Verwaltung.
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, current_user

from .models import db, User


auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Registriert einen neuen Benutzer.

    Hier werden die Eingaben aus dem Formular gelesen und geprüft. Wenn alles
    passt, wird der Benutzer gespeichert, das Passwort gehasht und ein
    API-Token erstellt.

    Returns:
        Response: Die Registrierungsseite oder ein Redirect zum Login.
    """
    if current_user.is_authenticated:
        return redirect(url_for("task.tasks"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        # Die Pflichtfelder werden auch auf dem Server geprüft und nicht nur
        # im Browser.
        if not username or not email or not password:
            flash("Alle Felder sind Pflichtfelder.", "error")
            return render_template("register.html")

        # Benutzername und E-Mail sollen nur einmal vorkommen, damit es später
        # keine Probleme beim Login gibt.
        if User.query.filter_by(username=username).first():
            flash("Username ist bereits vergeben.", "error")
            return render_template("register.html")

        if User.query.filter_by(email=email).first():
            flash("E-Mail ist bereits vergeben.", "error")
            return render_template("register.html")

        user = User(username=username, email=email, api_token="")
        user.set_password(password)
        user.ensure_api_token()

        db.session.add(user)
        db.session.commit()

        flash("Registrierung erfolgreich. Bitte einloggen.", "success")
        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Loggt einen bestehenden Benutzer ein.

    Die Route liest Username und Passwort aus dem Formular. Danach wird der
    Benutzer gesucht und das Passwort sicher über den gespeicherten Hash
    geprüft.

    Returns:
        Response: Die Login-Seite oder ein Redirect zur Task-Übersicht.
    """
    if current_user.is_authenticated:
        return redirect(url_for("task.tasks"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        # Zuerst wird der Benutzer aus der Datenbank geladen. Danach wird das
        # Passwort gegen den Hash geprüft.
        user = User.query.filter_by(username=username).first()
        if not user or not user.check_password(password):
            flash("Ungültige Login-Daten.", "error")
            return render_template("login.html")

        # Falls noch kein API-Token vorhanden ist, wird hier eines erzeugt.
        if not user.api_token:
            user.ensure_api_token()
            db.session.commit()

        login_user(user)
        return redirect(url_for("task.tasks"))

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    """Loggt den aktuellen Benutzer aus.

    Dabei wird nur die Session beendet. Die Daten in der Datenbank bleiben
    natürlich erhalten.

    Returns:
        Response: Ein Redirect zur Login-Seite.
    """
    logout_user()
    return redirect(url_for("auth.login"))
