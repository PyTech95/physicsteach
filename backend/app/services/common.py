"""Small helpers shared by the services."""
import re

from fastapi import HTTPException

from app.core.security import now
from app.db.mongo import get_db


def clean(value, limit=200) -> str:
    return re.sub(r"\s+", " ", str(value or "")).strip()[:limit]


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower().replace("&", " and ")).strip("-")


def pairs(rows, a_limit=200, b_limit=1200, limit=30) -> list[list[str]]:
    out = []
    for row in rows or []:
        if isinstance(row, (list, tuple)) and len(row) == 2 and clean(row[0]) and clean(row[1]):
            out.append([clean(row[0], a_limit), clean(row[1], b_limit)])
    return out[:limit]


def fail(errors, status=400):
    """Stop with one or more messages the admin panel shows as they are."""
    raise HTTPException(status_code=status, detail={"errors": errors if isinstance(errors, list) else [errors]})


def phone_parts(raw):
    digits = re.sub(r"\D", "", str(raw or ""))
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    if len(digits) == 11 and digits.startswith("0"):
        digits = digits[1:]
    if len(digits) != 10:
        return None
    return dict(display="+91 %s %s" % (digits[:5], digits[5:]), tel="+91" + digits, wa="91" + digits, plain=digits)


def mark_dirty():
    """Remember that something was saved after the last publish."""
    get_db().settings.update_one({"_id": "publish"}, {"$set": {"dirty": True, "changed_at": now()}}, upsert=True)


def strip_id(doc):
    if doc is None:
        return None
    doc = dict(doc)
    doc.pop("_id", None)
    return doc
