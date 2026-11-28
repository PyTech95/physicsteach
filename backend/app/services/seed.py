"""Loads the website's starting content (backend/seed/*.json) into MongoDB."""
import json

from app.core.config import SEED_DIR
from app.db.mongo import get_db

CONTENT_COLLECTIONS = ("settings", "exams", "cities", "courses", "chapters", "content")


def load(name):
    with open(SEED_DIR / (name + ".json"), encoding="utf-8") as f:
        return json.load(f)


def seed_settings(db):
    data = load("settings")
    db.settings.replace_one({"_id": "site"}, {"_id": "site", "site": data["site"], "text": data["text"]}, upsert=True)


def seed_collection(db, name, key):
    db[name].delete_many({})
    rows = load(name)
    if rows:
        db[name].insert_many([dict(r) for r in rows])
    return len(rows)


def seed_content(db):
    for key, items in load("content").items():
        db.content.replace_one({"_id": key}, {"_id": key, "items": items}, upsert=True)


def seed_all(db=None):
    """Put the original content in place. Leads and admin accounts are never touched."""
    db = db if db is not None else get_db()
    seed_settings(db)
    counts = dict(exams=seed_collection(db, "exams", "slug"), cities=seed_collection(db, "cities", "slug"),
                  courses=seed_collection(db, "courses", "key"), chapters=seed_collection(db, "chapters", "slug"))
    seed_content(db)
    return counts


def seed_if_empty():
    db = get_db()
    if db.settings.find_one({"_id": "site"}) is None or db.cities.count_documents({}) == 0:
        return seed_all(db)
    return None


def original_course(key):
    return next((c for c in load("courses") if c["key"] == key), None)
