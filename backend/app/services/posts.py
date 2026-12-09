"""Blog posts. A post is on the website once it is marked published and the site has been published again."""
import datetime
import re

from app.core.security import now
from app.db.mongo import get_db
from app.services.common import clean, fail, mark_dirty, slugify, strip_id

IST = datetime.timedelta(hours=5, minutes=30)


def today():
    return (now() + IST).strftime("%Y-%m-%d")


def summary(p):
    return dict(slug=p["slug"], title=p["title"], date=p.get("date", ""), published=bool(p.get("published")),
                words=len(re.findall(r"\w+", p.get("body", ""))))


def listing():
    return [summary(p) for p in get_db().posts.find().sort([("date", -1), ("slug", 1)])]


def course_choices():
    return [[c["key"], c["name"]] for c in get_db().courses.find({"hidden": {"$ne": True}}).sort("order", 1)]


def get(slug):
    doc = get_db().posts.find_one({"slug": slug})
    if not doc:
        fail("That post was not found.", 404)
    return strip_id(doc)


def _body(text):
    """Keep the writer's line breaks, drop stray spaces and any HTML tags (the site shows the text, not markup)."""
    text = re.sub(r"<[^>]{0,200}>", "", str(text or "").replace("\r", ""))
    lines = [re.sub(r"[ \t]+", " ", line).rstrip() for line in text.split("\n")]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()[:40000]


def _validate(data, current_slug=None):
    db = get_db()
    errors = []
    title = clean(data.title, 110)
    slug = slugify(clean(data.slug, 90) or title)[:90].strip("-")
    description, excerpt = clean(data.description, 200), clean(data.excerpt, 300)
    body = _body(data.body)
    date = clean(data.date, 10) or today()
    if not title:
        errors.append("Give the post a title.")
    if title and not slug:
        errors.append("Use letters or numbers in the title.")
    if slug and slug != current_slug and db.posts.find_one({"slug": slug}):
        errors.append("Another post already uses this address. Change the title or the address.")
    if not description:
        errors.append("Write the description for Google (one or two sentences).")
    if len(re.findall(r"\w+", body)) < 150:
        errors.append("The post is very short. Write at least 150 words so it is worth a page of its own.")
    try:
        datetime.date.fromisoformat(date)
    except ValueError:
        errors.append("Write the date as YYYY-MM-DD, for example 2026-12-09.")
    course = data.course if data.course and db.courses.find_one({"key": data.course}) else ""
    post = dict(slug=slug, title=title, description=description, excerpt=excerpt or description, body=body, course=course,
                author=clean(data.author, 60), date=date, published=bool(data.published), updated_at=now())
    return post, errors


def create(data):
    post, errors = _validate(data)
    if errors:
        fail(errors)
    post["created_at"] = now()
    get_db().posts.insert_one(post)
    mark_dirty()
    return post["slug"]


def update(slug, data):
    get(slug)
    post, errors = _validate(data, current_slug=slug)
    if errors:
        fail(errors)
    get_db().posts.update_one({"slug": slug}, {"$set": post})
    mark_dirty()
    return post["slug"]


def delete(slug):
    get(slug)
    get_db().posts.delete_one({"slug": slug})
    mark_dirty()
