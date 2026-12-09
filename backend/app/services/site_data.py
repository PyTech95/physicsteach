"""Everything the React frontend needs to build the public pages, in one document."""
from app.core.security import now
from app.db.mongo import get_db
from app.services.common import strip_id


def content_item(db, key, default):
    doc = db.content.find_one({"_id": key})
    return doc["items"] if doc and "items" in doc else default


def build():
    db = get_db()
    settings = db.settings.find_one({"_id": "site"}) or {}
    return dict(
        generated_at=now().isoformat() + "Z",
        site=settings.get("site", {}),
        text=settings.get("text", {}),
        exams=[strip_id(e) for e in db.exams.find()],
        cities=[strip_id(c) for c in db.cities.find({"enabled": True}).sort("order", 1)],
        courses=[strip_id(c) for c in db.courses.find().sort("order", 1)],
        chapters=[strip_id(c) for c in db.chapters.find().sort([("cls", 1), ("n", 1)])],
        boards=content_item(db, "boards", {}),
        figures=content_item(db, "figures", {}),
        steps=content_item(db, "steps", []),
        general_faqs=content_item(db, "general_faqs", []),
        class_blurbs=content_item(db, "class_blurbs", {}),
        posts=[strip_id(p) for p in db.posts.find({"published": True}).sort([("date", -1), ("slug", 1)])],
    )
