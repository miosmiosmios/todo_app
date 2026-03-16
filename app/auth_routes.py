"""Authentifizierungsrouten: Registrierung, Login, Logout."""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, current_user

from .models import db, User


auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Neuen Benutzer mit Validierung registrieren."""
    if current_user.is_authenticated:
        return redirect(url_for("task.tasks"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not username or not email or not password:
            flash("Alle Felder sind Pflichtfelder.", "error")
            return render_template("register.html")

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
    """Einen vorhandenen Benutzer einloggen."""
    if current_user.is_authenticated:
        return redirect(url_for("task.tasks"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter_by(username=username).first()
        if not user or not user.check_password(password):
            flash("Ungültige Login-Daten.", "error")
            return render_template("login.html")

        if not user.api_token:
            user.ensure_api_token()
            db.session.commit()

        login_user(user)
        return redirect(url_for("task.tasks"))

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    """Aktuellen Benutzer ausloggen."""
    logout_user()
    return redirect(url_for("auth.login"))




