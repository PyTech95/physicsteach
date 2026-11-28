"""The admin account."""
import hmac
import re

from fastapi import Request, Response

from app.core import security
from app.db.mongo import get_db
from app.services.common import clean, fail


def admin_exists() -> bool:
    return get_db().admins.count_documents({}) > 0


def valid_username(username: str) -> bool:
    return bool(re.fullmatch(r"[A-Za-z0-9._-]{3,32}", username))


def create_admin(username: str, password: str):
    errors = []
    if not valid_username(username):
        errors.append("Choose an admin ID of 3 to 32 letters or numbers (no spaces).")
    if len(password) < 10:
        errors.append("Choose a password of at least 10 characters.")
    if errors:
        fail(errors)
    db = get_db()
    if db.admins.find_one({"username_lower": username.lower()}):
        fail("That admin ID is already taken.")
    done = db.admins.insert_one(dict(username=username, username_lower=username.lower(),
                                     password_hash=security.hash_password(password), created_at=security.now()))
    return done.inserted_id


def setup(data, request: Request, response: Response):
    if admin_exists():
        fail("The admin account already exists. Sign in instead.", 409)
    who = "setup:" + security.client_hash(request)
    if security.too_many_failures(who):
        fail("Too many wrong tries. Wait 15 minutes.", 429)
    if not data.code or not hmac.compare_digest(data.code, security.setup_code()):
        security.note_failure(who)
        fail("The setup code is not right.")
    admin_id = create_admin(clean(data.username, 40), data.password)
    security.clear_setup_code()
    security.start_session(response, admin_id)


def login(data, request: Request, response: Response):
    who = "login:" + security.client_hash(request)
    if security.too_many_failures(who):
        fail("Too many wrong tries. Wait 15 minutes and try again.", 429)
    admin = get_db().admins.find_one({"username_lower": clean(data.username, 40).lower()})
    if not admin or not security.verify_password(data.password, admin["password_hash"]):
        security.note_failure(who)
        fail("The admin ID or password is not right.", 401)
    security.start_session(response, admin["_id"])
    return admin


def change_password(admin, data, request: Request):
    if not security.verify_password(data.current, admin["password_hash"]):
        fail("The current password is not right.")
    if len(data.new) < 10:
        fail("Choose a new password of at least 10 characters.")
    get_db().admins.update_one({"_id": admin["_id"]}, {"$set": {"password_hash": security.hash_password(data.new)}})
    security.end_other_sessions(admin["_id"], request.cookies.get(security.COOKIE))
