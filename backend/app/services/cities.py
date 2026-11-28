"""Cities, zones and areas. Every area becomes pages on the website."""
import re

from app.db.mongo import get_db
from app.services.common import clean, fail, mark_dirty, slugify, strip_id


def summary(c):
    return dict(slug=c["slug"], name=c["name"], state=c.get("state", ""), focus=bool(c.get("focus")),
                enabled=bool(c.get("enabled", True)), builtin=bool(c.get("builtin")), exam=c.get("exam", ""),
                zones=len(c.get("zones", [])), areas=sum(len(z.get("areas", [])) for z in c.get("zones", [])))


def exams():
    return {e["slug"]: e["name"] for e in get_db().exams.find()}


def listing():
    return [summary(c) for c in get_db().cities.find().sort("order", 1)]


def get(slug):
    doc = get_db().cities.find_one({"slug": slug})
    if not doc:
        fail("That city was not found.", 404)
    return strip_id(doc)


def _course_slugs(db):
    """Addresses already taken inside every city folder by the city-level course pages."""
    taken = {e["slug"] for e in db.exams.find()}
    taken |= {c["key"] for c in db.courses.find() if c["key"] != "state-cet"}
    return taken


def _validate(data, db):
    errors, zones, seen = [], [], {}
    taken = _course_slugs(db)
    for z in data.zones:
        zone_name, areas = clean(z.name, 60), []
        for raw in z.areas:
            for a in re.split(r"[\n,]", raw or ""):
                a = clean(a, 60)
                slug = slugify(a)
                if not a or not slug:
                    continue
                if slug in seen:
                    errors.append("“%s” is entered twice (also under %s). Each area can appear once in a city." % (a, seen[slug]))
                    continue
                if slug in taken:
                    errors.append("“%s” cannot be an area name because a course page already uses that address." % a)
                    continue
                seen[slug] = zone_name or "another zone"
                areas.append(a)
        if not zone_name and not areas:
            continue
        if not zone_name:
            errors.append("Give a name to the zone that holds %s." % areas[0])
        if not areas:
            errors.append("Add at least one area to %s, or clear the zone name to remove it." % zone_name)
        zones.append(dict(name=zone_name, inp=clean(z.inp, 60),
                          blurb=clean(z.blurb, 200).rstrip(".") or "one of the residential parts of the city", areas=areas))
    city = dict(name=clean(data.name, 50), aka=clean(data.aka, 50), state=clean(data.state, 50), focus=bool(data.focus),
                enabled=bool(data.enabled), boards=clean(data.boards, 120), study=clean(data.study, 700),
                online=clean(data.online, 400), exam=data.exam, zones=zones)
    for field, msg in (("name", "Enter the city name."), ("state", "Enter the state."),
                       ("boards", "Enter the school boards (for example: CBSE, ICSE and the state board)."),
                       ("study", "Write a few lines on how students in this city prepare."),
                       ("online", "Write a line on why online classes suit this city.")):
        if not city[field]:
            errors.append(msg)
    if db.exams.find_one({"slug": city["exam"]}) is None:
        errors.append("Choose the state exam for this city.")
    if not zones:
        errors.append("Add at least one zone with one area.")
    return city, errors


def _others_enabled(db, slug):
    return db.cities.count_documents({"enabled": True, "slug": {"$ne": slug}}) > 0


def create(data):
    db = get_db()
    city, errors = _validate(data, db)
    slug = slugify(city["name"])
    if slug and db.cities.find_one({"slug": slug}):
        errors.append("This city is already in the list.")
    if city["name"] and not slug:
        errors.append("Use letters in the city name.")
    if errors:
        fail(errors)
    last = db.cities.find_one(sort=[("order", -1)])
    city.update(slug=slug, builtin=False, order=(last["order"] + 1) if last else 0)
    db.cities.insert_one(city)
    mark_dirty()
    return slug


def update(slug, data):
    db = get_db()
    get(slug)
    city, errors = _validate(data, db)
    if not city["enabled"] and not _others_enabled(db, slug):
        errors.append("At least one city has to stay switched on.")
    if errors:
        fail(errors)
    db.cities.update_one({"slug": slug}, {"$set": city})
    mark_dirty()


def toggle(slug):
    db = get_db()
    cur = get(slug)
    if cur.get("enabled", True) and not _others_enabled(db, slug):
        fail("At least one city has to stay switched on.")
    db.cities.update_one({"slug": slug}, {"$set": {"enabled": not cur.get("enabled", True)}})
    mark_dirty()
    return not cur.get("enabled", True)


def delete(slug):
    db = get_db()
    cur = get(slug)
    if cur.get("builtin"):
        fail("This city came with the website. Switch it off instead of removing it.")
    if cur.get("enabled", True) and not _others_enabled(db, slug):
        fail("At least one city has to stay switched on.")
    db.cities.delete_one({"slug": slug})
    mark_dirty()
