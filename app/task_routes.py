"""Hier sind die Routen für die Task-Verwaltung.

Das Modul ist für die normale Weboberfläche da. Ein Benutzer kann hier seine
eigenen Tasks anschauen, erstellen, bearbeiten, löschen und als erledigt
markieren.
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from .models import db, Task


task_bp = Blueprint("task", __name__)


def _validate_title(title: str) -> bool:
    """Prüft, ob ein Task-Titel erlaubt ist.

    Die Regel ist hier extra ausgelagert, damit beim Erstellen und Bearbeiten
    dieselbe Prüfung verwendet wird.

    Args:
        title (str): Der Titel der Task.

    Returns:
        bool: ``True`` wenn der Titel zwischen 1 und 50 Zeichen lang ist.
    """
    return 1 <= len(title) <= 50


@task_bp.route("/")
@login_required
def tasks():
    """Zeigt die Task-Übersicht vom eingeloggten Benutzer.

    Die Route ist durch ``login_required`` geschützt. Dadurch kann man die
    Seite nur sehen, wenn man angemeldet ist. In der Datenbank werden auch nur
    die eigenen Tasks geladen.

    Returns:
        Response: Die gerenderte Task-Seite.
    """
    user_tasks = Task.query.filter_by(user_id=current_user.id).all()
    return render_template("tasks.html", tasks=user_tasks, api_token=current_user.api_token)


@task_bp.route("/tasks/create", methods=["POST"])
@login_required
def create_task():
    """Erstellt eine neue Task für den aktuellen Benutzer.

    Die Route verarbeitet nur POST-Anfragen. Der Titel wird geprüft und die
    neue Task danach in der Datenbank gespeichert.

    Returns:
        Response: Ein Redirect zur Task-Übersicht.
    """
    title = request.form.get("title", "").strip()
    if not _validate_title(title):
        flash("Titel muss 1–50 Zeichen lang sein.", "error")
        return redirect(url_for("task.tasks"))

    task = Task(title=title, user_id=current_user.id)
    db.session.add(task)
    db.session.commit()
    return redirect(url_for("task.tasks"))


@task_bp.route("/tasks/<int:task_id>/edit", methods=["GET", "POST"])
@login_required
def edit_task(task_id: int):
    """Bearbeitet eine vorhandene Task.

    Hier wird zuerst geprüft, ob die Task wirklich zum eingeloggten Benutzer
    gehört. So kann niemand über eine veränderte URL fremde Tasks
    bearbeiten.

    Args:
        task_id (int): Die ID der Task.

    Returns:
        Response: Das Bearbeitungsformular oder ein Redirect.
    """
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if not _validate_title(title):
            flash("Titel muss 1–50 Zeichen lang sein.", "error")
            return render_template("task_edit.html", task=task)

        task.title = title
        db.session.commit()
        return redirect(url_for("task.tasks"))

    return render_template("task_edit.html", task=task)


@task_bp.route("/tasks/<int:task_id>/delete", methods=["POST"])
@login_required
def delete_task(task_id: int):
    """Löscht eine Task vom aktuellen Benutzer.

    Auch hier wird wieder überprüft, ob die Task wirklich dem Benutzer
    gehört. Damit können keine fremden Einträge gelöscht werden.

    Args:
        task_id (int): Die ID der Task.

    Returns:
        Response: Ein Redirect zur Task-Übersicht.
    """
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for("task.tasks"))


@task_bp.route("/tasks/<int:task_id>/toggle", methods=["POST"])
@login_required
def toggle_task(task_id: int):
    """Ändert den Erledigt-Status einer Task.

    Die Route ist absichtlich nur per POST erreichbar. Außerdem wird wieder
    geprüft, ob die Task zum eingeloggten Benutzer gehört.

    Args:
        task_id (int): Die ID der Task.

    Returns:
        Response: Ein Redirect zur Task-Übersicht.
    """
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    task.is_done = not task.is_done
    db.session.commit()
    return redirect(url_for("task.tasks"))
