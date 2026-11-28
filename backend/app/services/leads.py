"""Demo requests sent from the website's form."""
import csv
import datetime
import io
import re

from bson import ObjectId
from bson.errors import InvalidId

from app.core.security import now
from app.db.mongo import get_db
from app.services.common import clean, fail, phone_parts

STATUSES = [("new", "New"), ("contacted", "Contacted"), ("demo", "Demo done"), ("enrolled", "Enrolled"),
            ("closed", "Not interested")]
STATUS_KEYS = [k for k, _ in STATUSES]
IST = datetime.timedelta(hours=5, minutes=30)


def create(data, ip_hash):
    """Returns (saved, status_code)."""
    if clean(data.website):
        return False, 200                                   # a bot: say nothing, store nothing
    name = clean(data.name, 80)
    digits = re.sub(r"\D", "", data.phone or "")
    if not name or not 10 <= len(digits) <= 13:
        fail("Enter your name and a 10-digit phone number.")
    parts = phone_parts(digits)
    phone = parts["plain"] if parts else "+" + digits
    course, area, page = clean(data.course, 100), clean(data.area, 150), clean(data.page, 300)
    if not page.startswith("/"):
        page = ""
    db = get_db()
    since = now() - datetime.timedelta(minutes=10)
    if db.leads.count_documents({"ip_hash": ip_hash, "created_at": {"$gte": since}}) >= 6:
        fail("Too many requests. Please call instead.", 429)
    if db.leads.count_documents({"phone": phone, "course": course, "created_at": {"$gte": since}}) == 0:
        db.leads.insert_one(dict(created_at=now(), name=name, phone=phone, course=course, area=area, page=page,
                                 status="new", note="", ip_hash=ip_hash))
    return True, 201


def _query(search, status):
    query = {}
    if status in STATUS_KEYS:
        query["status"] = status
    search = clean(search, 60)
    if search:
        rx = {"$regex": re.escape(search), "$options": "i"}
        query["$or"] = [{"name": rx}, {"phone": rx}, {"area": rx}, {"course": rx}, {"note": rx}]
    return query


def public(doc):
    return dict(id=str(doc["_id"]), created_at=doc["created_at"].isoformat() + "Z", name=doc["name"], phone=doc["phone"],
                course=doc.get("course", ""), area=doc.get("area", ""), page=doc.get("page", ""),
                status=doc.get("status", "new"), note=doc.get("note", ""))


def listing(search="", status="", page=1, per_page=50):
    db = get_db()
    query = _query(search, status)
    total = db.leads.count_documents(query)
    cursor = db.leads.find(query).sort([("created_at", -1), ("_id", -1)])
    if per_page:
        cursor = cursor.skip((max(1, page) - 1) * per_page).limit(per_page)
    return [public(d) for d in cursor], total


def counts():
    db = get_db()
    by_status = {k: db.leads.count_documents({"status": k}) for k in STATUS_KEYS}
    start_today = (now() + IST).replace(hour=0, minute=0, second=0, microsecond=0) - IST
    return dict(total=db.leads.count_documents({}), by_status=by_status,
                today=db.leads.count_documents({"created_at": {"$gte": start_today}}),
                week=db.leads.count_documents({"created_at": {"$gte": start_today - datetime.timedelta(days=6)}}))


def _oid(lead_id):
    try:
        return ObjectId(lead_id)
    except (InvalidId, TypeError):
        fail("That lead was not found.", 404)


def update(lead_id, status, note):
    if status not in STATUS_KEYS:
        status = "new"
    done = get_db().leads.update_one({"_id": _oid(lead_id)}, {"$set": {"status": status, "note": clean(note, 500)}})
    if done.matched_count == 0:
        fail("That lead was not found.", 404)


def delete(lead_id):
    get_db().leads.delete_one({"_id": _oid(lead_id)})


def _cell(value):
    value = "" if value is None else str(value)
    return "'" + value if value[:1] in "=+-@\t\r" else value        # stop spreadsheet formulas


def as_csv(search="", status=""):
    rows, _ = listing(search, status, per_page=0)
    labels = dict(STATUSES)
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["Date (IST)", "Name", "Phone", "Class / course", "Area", "Status", "Note", "Page"])
    for r in rows:
        when = datetime.datetime.fromisoformat(r["created_at"].rstrip("Z")) + IST
        w.writerow([_cell(x) for x in (when.strftime("%d %b %Y, %I:%M %p"), r["name"], r["phone"], r["course"], r["area"],
                                       labels.get(r["status"], r["status"]), r["note"], r["page"])])
    return "﻿" + buf.getvalue()
