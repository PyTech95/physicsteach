"""Create the admin account from the command line, or set a new password for it.

    python -m scripts.create_admin             create the admin (asks for the ID and password)
    python -m scripts.create_admin --reset     remove the existing admin first, then create a new one

Run from the backend folder. The password is typed here and never shown or stored in plain text.
"""
import getpass
import sys

from fastapi import HTTPException

from app.db.mongo import ensure_indexes, get_db
from app.services import auth


def main():
    ensure_indexes()
    db = get_db()
    if "--reset" in sys.argv:
        db.admins.delete_many({})
        db.sessions.delete_many({})
        print("Existing admin account removed.")
    elif auth.admin_exists():
        print("An admin account already exists. Use --reset to replace it.")
        return
    username = input("Admin ID (3 to 32 letters or numbers): ").strip()
    password = getpass.getpass("Password (at least 10 characters): ")
    if password != getpass.getpass("Password again: "):
        print("The two passwords do not match. Nothing was created.")
        return
    try:
        auth.create_admin(username, password)
    except HTTPException as exc:
        print(" ".join(exc.detail["errors"]))
        return
    print("Admin account '%s' created. Sign in at /admin/" % username)


if __name__ == "__main__":
    main()
