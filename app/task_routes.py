"""Task-CRUD-Routen mit Zugriffskontrolle und Validierung."""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from .models import db, Task


task_bp = Blueprint("task", __name__)


def _validate_title(title: str) -> bool:
    """Laenge des Task-Titels pruefen (1-50 Zeichen)."""
    return 1 <= len(title) <= 50


@task_bp.route("/")
@login_required
def tasks():
    """Tasks des aktuellen Benutzers auflisten."""
    user_tasks = Task.query.filter_by(user_id=current_user.id).all()
    return render_template("tasks.html", tasks=user_tasks, api_token=current_user.api_token)


@task_bp.route("/tasks/create", methods=["POST"])
@login_required
def create_task():
    """Neuen Task fuer den aktuellen Benutzer erstellen."""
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
    """Vorhandenen Task des aktuellen Benutzers bearbeiten."""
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
    """Task des aktuellen Benutzers loeschen."""
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for("task.tasks"))


@task_bp.route("/tasks/<int:task_id>/toggle", methods=["POST"])
@login_required
def toggle_task(task_id: int):
    """Erledigt-Status eines Tasks umschalten."""
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    task.is_done = not task.is_done
    db.session.commit()
    return redirect(url_for("task.tasks"))







