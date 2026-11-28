"""Passwords, admin sessions and the checks every admin request passes through."""
import datetime
import hashlib
import hmac
import secrets
import time

from fastapi import Depends, HTTPException, Request, Response

from app.core.config import get_settings
from app.db.mongo import get_db

COOKIE = "pt_admin"
ITERATIONS = 600_000


def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)


# ------------------------------------------------------------------ passwords
def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), ITERATIONS).hex()
    return "pbkdf2_sha256$%d$%s$%s" % (ITERATIONS, salt, digest)


def verify_password(password: str, stored: str) -> bool:
    try:
        _algo, rounds, salt, digest = stored.split("$")
        check = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), int(rounds)).hex()
    except (ValueError, TypeError):
        return False
    return hmac.compare_digest(check, digest)


# ------------------------------------------------------------------ app secrets kept in the database
def _internal(key: str, make):
    db = get_db()
    doc = db.settings.find_one({"_id": "internal"}) or {}
    if not doc.get(key):
        doc[key] = make()
        db.settings.update_one({"_id": "internal"}, {"$set": {key: doc[key]}}, upsert=True)
    return doc[key]


def secret_key() -> str:
    return get_settings().secret_key or _internal("secret_key", lambda: secrets.token_hex(32))


def setup_code() -> str:
    return get_settings().setup_code or _internal("setup_code", lambda: secrets.token_urlsafe(18))


def clear_setup_code():
    get_db().settings.update_one({"_id": "internal"}, {"$unset": {"setup_code": ""}})


def client_hash(request: Request) -> str:
    ip = request.client.host if request.client else ""
    return hashlib.sha256((secret_key() + ip).encode()).hexdigest()[:32]


# ------------------------------------------------------------------ wrong-attempt limiter (per process)
_failures: dict[str, list[float]] = {}


def too_many_failures(key: str) -> bool:
    recent = [t for t in _failures.get(key, []) if time.time() - t < 900]
    _failures[key] = recent
    return len(recent) >= 5


def note_failure(key: str):
    _failures.setdefault(key, []).append(time.time())


# ------------------------------------------------------------------ sessions
def _token_id(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def start_session(response: Response, admin_id) -> None:
    settings = get_settings()
    token = secrets.token_urlsafe(32)
    get_db().sessions.insert_one({"_id": _token_id(token), "admin_id": admin_id,
                                  "expires_at": now() + datetime.timedelta(hours=settings.session_hours)})
    response.set_cookie(COOKIE, token, max_age=settings.session_hours * 3600, httponly=True, samesite="lax",
                        secure=settings.cookie_secure, path="/")


def end_session(request: Request, response: Response) -> None:
    token = request.cookies.get(COOKIE)
    if token:
        get_db().sessions.delete_one({"_id": _token_id(token)})
    response.delete_cookie(COOKIE, path="/")


def end_other_sessions(admin_id, keep_token: str | None) -> None:
    query = {"admin_id": admin_id}
    if keep_token:
        query["_id"] = {"$ne": _token_id(keep_token)}
    get_db().sessions.delete_many(query)


def current_admin(request: Request):
    token = request.cookies.get(COOKIE)
    if not token:
        return None
    db = get_db()
    session = db.sessions.find_one({"_id": _token_id(token)})
    if not session or session["expires_at"] < now():
        return None
    return db.admins.find_one({"_id": session["admin_id"]})


def from_this_site(request: Request) -> None:
    """Changes must come from our own pages: a form on another website cannot add this header."""
    if request.method in ("POST", "PUT", "PATCH", "DELETE") and request.headers.get("x-requested-with") != "XMLHttpRequest":
        raise HTTPException(status_code=400, detail="This request did not come from the admin panel.")


def require_admin(request: Request, _=Depends(from_this_site)):
    admin = current_admin(request)
    if not admin:
        raise HTTPException(status_code=401, detail="Please sign in.")
    return admin
