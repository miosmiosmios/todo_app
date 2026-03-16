"""Schreibgeschuetzte REST-API fuer Tasks mit Bearer-Token-Authentifizierung."""

from flask import Blueprint, jsonify, request

from .models import User, Task


api_bp = Blueprint("api", __name__)


def _get_user_from_bearer_token() -> User | None:
    """Bearer-Token aus dem Authorization-Header extrahieren und validieren."""
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return None
    token = auth.replace("Bearer ", "", 1).strip()
    if not token:
        return None
    return User.query.filter_by(api_token=token).first()


@api_bp.route("/tasks", methods=["GET"])
def api_tasks():
    """JSON-Liste der Tasks fuer den Token-Benutzer zurueckgeben."""
    user = _get_user_from_bearer_token()
    if not user:
        return jsonify({"error": "Unauthorized"}), 401

    tasks = Task.query.filter_by(user_id=user.id).all()
    data = [{"id": t.id, "title": t.title, "is_done": t.is_done} for t in tasks]
    return jsonify(data)



