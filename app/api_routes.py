"""Hier sind die API-Routen für die Tasks.

Die API ist bewusst einfach gehalten und gibt Daten als JSON zurück. Der
Zugriff läuft nicht über die normale Login-Session, sondern über ein
Bearer-Token im Header.
"""

from flask import Blueprint, jsonify, request

from .models import User, Task


api_bp = Blueprint("api", __name__)


def _get_user_from_bearer_token() -> User | None:
    """Sucht den Benutzer passend zum Bearer-Token.

    Diese Funktion liest den ``Authorization``-Header aus und prüft, ob dort
    ein gültiges Bearer-Token steht. Wenn das Token passt, wird der Benutzer
    aus der Datenbank geladen.

    Returns:
        User | None: Der passende Benutzer oder ``None``.
    """
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return None
    token = auth.replace("Bearer ", "", 1).strip()
    if not token:
        return None
    return User.query.filter_by(api_token=token).first()


@api_bp.route("/tasks", methods=["GET"])
def api_tasks():
    """Gibt die Tasks vom Benutzer als JSON zurück.

    Der Endpunkt ist nur lesend. Wenn kein gültiger Token mitgeschickt wird,
    kommt eine ``401 Unauthorized`` Antwort zurück.

    Returns:
        Response: JSON mit Tasks oder eine Fehlermeldung.
    """
    user = _get_user_from_bearer_token()
    if not user:
        return jsonify({"error": "Unauthorized"}), 401

    # Es werden nur die Tasks vom Benutzer geladen, der zum Token gehört.
    tasks = Task.query.filter_by(user_id=user.id).all()
    data = [{"id": t.id, "title": t.title, "is_done": t.is_done} for t in tasks]
    return jsonify(data)
