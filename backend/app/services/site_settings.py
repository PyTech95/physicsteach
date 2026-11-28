"""Contact details and the editable wording of the site."""
import re

from app.db.mongo import get_db
from app.services import seed
from app.services.common import clean, fail, mark_dirty, pairs, phone_parts

TEXT_FIELDS = [
    ("home_h1", "Home page: main heading", "The big line at the top of the home page.", 1),
    ("home_lede", "Home page: line under the heading", "", 3),
    ("home_title", "Home page: title shown in Google", "Best kept under about 60 characters.", 1),
    ("home_desc", "Home page: description shown in Google", "Best kept under about 155 characters.", 3),
    ("topbar", "Thin strip at the very top of every page", "", 1),
    ("online_h1", "Online classes page: main heading", "", 1),
    ("online_lede", "Online classes page: line under the heading", "", 3),
    ("about_lede", "About page: line under the heading", "", 2),
    ("fees_answer", "Answer to “What are the fees?”", "Shown on almost every page of the site.", 3),
    ("demo_sub", "Line above the demo form", "", 2),
]


def get_site():
    doc = get_db().settings.find_one({"_id": "site"}) or {}
    return doc.get("site", {}), doc.get("text", {})


def contact():
    site, _ = get_site()
    lines = list(site.get("address_lines", [])) + ["", ""]
    return dict(phone=site.get("phone_tel", "")[-10:], whatsapp=site.get("whatsapp", "")[-10:], email=site.get("email", ""),
                address1=lines[0], address2=lines[1], show_address=bool(site.get("show_address", True)),
                demo_label=site.get("demo_label", ""), years=site.get("years", ""), students=site.get("students", ""),
                base=site.get("base", ""), youtube=site.get("youtube", ""),
                gsc_verification=site.get("gsc_verification", ""), ga4_id=site.get("ga4_id", ""),
                photo=site.get("photo", ""), hero_photo=site.get("hero_photo", ""))


def save_contact(data):
    site, _ = get_site()
    errors = []
    phone, wa = phone_parts(data.phone), phone_parts(data.whatsapp)
    email, youtube, base = clean(data.email, 120), clean(data.youtube, 200), clean(data.base, 120).rstrip("/")
    ga4, gsc = clean(data.ga4_id, 20).upper(), clean(data.gsc_verification, 120)
    if not phone:
        errors.append("Enter the phone number as 10 digits.")
    if not wa:
        errors.append("Enter the WhatsApp number as 10 digits.")
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[A-Za-z]{2,}", email):
        errors.append("That email address does not look right.")
    if not re.fullmatch(r"https://[A-Za-z0-9.-]+\.[A-Za-z]{2,}", base):
        errors.append("Website address must look like https://physicsteach.com (no slash at the end).")
    if youtube and not youtube.startswith("https://"):
        errors.append("The YouTube link must start with https://")
    if ga4 and not re.fullmatch(r"G-[A-Z0-9]{4,14}", ga4):
        errors.append("A Google Analytics ID looks like G-XXXXXXXXXX. Leave it empty if you do not have one.")
    if gsc and not re.fullmatch(r"[A-Za-z0-9_-]{10,120}", gsc):
        errors.append("Paste only the code from the Search Console tag (the part inside content=\"...\").")
    photo, hero_photo = clean(data.photo, 80), clean(data.hero_photo, 80)
    for value in (photo, hero_photo):
        if value and not re.fullmatch(r"img/[A-Za-z0-9._-]+\.(jpg|jpeg|png|webp)", value):
            errors.append("A photo is written as img/file-name.jpg (jpg, png or webp), for a file placed in frontend/public/assets/img/.")
            break
    if errors:
        fail(errors)
    address = [x for x in (clean(data.address1, 120), clean(data.address2, 120)) if x]
    changes = {
        "site.phone_display": phone["display"], "site.phone_tel": phone["tel"], "site.whatsapp": wa["wa"],
        "site.email": email, "site.address_lines": address or site.get("address_lines", []),
        "site.show_address": bool(data.show_address), "site.youtube": youtube or site.get("youtube", ""),
        "site.base": base, "site.ga4_id": ga4, "site.gsc_verification": gsc,
        "site.demo_label": clean(data.demo_label, 40) or site.get("demo_label", ""),
        "site.years": clean(data.years, 8) or site.get("years", ""),
        "site.students": clean(data.students, 10) or site.get("students", ""),
        "site.photo": photo, "site.hero_photo": hero_photo,
    }
    get_db().settings.update_one({"_id": "site"}, {"$set": changes})
    mark_dirty()


def text():
    _, saved = get_site()
    original = seed.load("settings")["text"]
    doc = get_db().content.find_one({"_id": "general_faqs"}) or {}
    return dict(fields=[dict(key=k, label=label, hint=hint, rows=rows, value=saved.get(k, original[k]), original=original[k])
                        for k, label, hint, rows in TEXT_FIELDS],
                general_faqs=doc.get("items", []))


def save_text(data):
    original = seed.load("settings")
    new_text = {}
    for key, _label, _hint, _rows in TEXT_FIELDS:
        new_text[key] = clean(data.text.get(key), 600) or original["text"][key]       # empty = back to the original
    faqs = pairs(data.general_faqs) or seed.load("content")["general_faqs"]
    db = get_db()
    db.settings.update_one({"_id": "site"}, {"$set": {"text": new_text}})
    db.content.replace_one({"_id": "general_faqs"}, {"_id": "general_faqs", "items": faqs}, upsert=True)
    mark_dirty()
