"""Courses: their text, and which of them get a page per city and per area."""
from app.db.mongo import get_db
from app.services import seed
from app.services.common import clean, fail, mark_dirty, pairs, slugify, strip_id

RESERVED = {"state-entrance-physics"}


def summary(c):
    return dict(key=c["key"], name=c["name"], one=c.get("one", ""), custom=bool(c.get("custom")), hidden=bool(c.get("hidden")),
                city_pages=bool(c.get("city_pages")), area_capable=bool(c.get("area_capable")),
                area_focus=bool(c.get("area_focus")), area_other=bool(c.get("area_other")))


def listing():
    return [summary(c) for c in get_db().courses.find().sort("order", 1)]


def boards():
    doc = get_db().content.find_one({"_id": "boards"}) or {}
    return {bid: b["q"] for bid, b in doc.get("items", {}).items()}


def get(key):
    doc = get_db().courses.find_one({"key": key})
    if not doc:
        fail("That course was not found.", 404)
    return strip_id(doc)


def _validate(data, cur):
    errors = []
    fields = dict(
        name=clean(data.name, 80), one=clean(data.one, 300),
        intro=[clean(p, 1500) for p in data.intro if clean(p)][:8],
        plan=[clean(p, 400) for p in data.plan if clean(p)][:10],
        facts=pairs(data.facts, 60, 300, 12), faqs=pairs(data.faqs),
        hidden=bool(data.hidden), city_pages=bool(data.city_pages),
        area_focus=bool(data.area_focus), area_other=bool(data.area_other))
    if not fields["name"]:
        errors.append("Give the course a name.")
    if not fields["one"]:
        errors.append("Write the one-line summary.")
    if not fields["intro"]:
        errors.append("Write at least one paragraph about the course.")
    area_capable = bool(cur and cur.get("area_capable"))
    if not area_capable:
        fields["area_focus"] = fields["area_other"] = False
    if fields["area_focus"] or fields["area_other"]:
        fields["city_pages"] = True                 # area pages link up to the city page of the same course
    if cur is None or cur.get("custom"):
        fields.update(label=clean(data.label, 40) or fields["name"],
                      board=data.board if data.board in boards() else "projectile",
                      classes=[n for n in (9, 10, 11, 12) if n in data.classes])
    return fields, errors


def create(data):
    db = get_db()
    fields, errors = _validate(data, None)
    key = slugify(fields["name"])
    taken = {c["key"] for c in db.courses.find()} | {e["slug"] for e in db.exams.find()} | RESERVED
    if key and key in taken:
        errors.append("A course with this name already exists.")
    if fields["name"] and not key:
        errors.append("Use letters or numbers in the course name.")
    if key:
        for city in db.cities.find():
            if any(slugify(a) == key for z in city.get("zones", []) for a in z.get("areas", [])):
                errors.append("%s has an area with the same address as this course. Choose a different course name." % city["name"])
                break
    if errors:
        fail(errors)
    last = db.courses.find_one(sort=[("order", -1)])
    last_city = max([c.get("city_order") or 0 for c in db.courses.find()] or [0])
    fields.update(key=key, custom=True, area_capable=False, order=(last["order"] + 1) if last else 0,
                  city_order=last_city + 1, facts_note="", practice=[], tips=[], more_faqs=[], board_options=[])
    db.courses.insert_one(fields)
    mark_dirty()
    return key


def update(key, data):
    cur = get(key)
    fields, errors = _validate(data, cur)
    if errors:
        fail(errors)
    if fields["city_pages"] and cur.get("city_order") is None:
        last_city = max([c.get("city_order") or 0 for c in get_db().courses.find()] or [0])
        fields["city_order"] = last_city + 1
    get_db().courses.update_one({"key": key}, {"$set": fields})
    mark_dirty()


def delete(key):
    cur = get(key)
    if not cur.get("custom"):
        fail("This course came with the website. Hide it instead of removing it.")
    get_db().courses.delete_one({"key": key})
    mark_dirty()


def reset(key):
    cur = get(key)
    original = seed.original_course(key)
    if cur.get("custom") or not original:
        fail("Only the courses that came with the website can be put back.")
    get_db().courses.replace_one({"key": key}, original)
    mark_dirty()
