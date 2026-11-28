"""Load the website's original content into MongoDB.

    python -m scripts.seed            only if the database is empty
    python -m scripts.seed --reset    replace cities, courses, notes and wording with the originals

Leads and the admin account are never touched. Run from the backend folder.
"""
import sys

from app.db.mongo import ensure_indexes
from app.services import seed


def main():
    ensure_indexes()
    if "--reset" in sys.argv:
        print("Content replaced with the originals:", seed.seed_all())
    else:
        counts = seed.seed_if_empty()
        print("Content loaded:" if counts else "The database already has content. Use --reset to replace it.", counts or "")


if __name__ == "__main__":
    main()
