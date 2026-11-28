"""Changes saved from the admin panel, applied on top of the data files.

The backend (see /backend) writes the saved changes to a JSON file and points
the PT_OVERRIDES environment variable at it before it runs build.py. With no
file, every function here does nothing and the site is built exactly from
config.py, data_cities.py and data_courses.py.

Shape of the file (every key is optional):

    {"site":    {"phone_display": "...", ...},        values for config.SITE
     "text":    {"home_h1": "...", ...},              values for config.TEXT
     "general_faqs": [["question", "answer"], ...],
     "courses": {"neet-physics": {"hidden": false, "city_pages": true,
                                  "area_focus": true, "area_other": true,
                                  "name": "...", "one": "...", "intro": [...],
                                  "plan": [...], "facts": [[k, v]], "faqs": [[q, a]]},
                 "my-new-course": {"custom": true, "label": "...", "board": "projectile",
                                   "classes": [11, 12], ...}},
     "cities":  [{"slug": "...", "name": "...", "enabled": true, "exam": "kcet-physics", ...}]}
"""
import json
import os


def _load():
    path = os.environ.get("PT_OVERRIDES", "")
    if not path or not os.path.isfile(path):
        return {}
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, dict) else {}


OV = _load()
COURSE_TEXT_FIELDS = ("name", "one", "intro", "plan", "facts", "faqs")


def _pairs(rows):
    return [(str(r[0]), str(r[1])) for r in rows or [] if isinstance(r, (list, tuple)) and len(r) == 2 and str(r[0]).strip()]


# ------------------------------------------------------------------ config.py
def apply_site(site, text):
    for key, value in (OV.get("site") or {}).items():
        if key in site and type(value) is type(site[key]):
            site[key] = value
    for key, value in (OV.get("text") or {}).items():
        if key in text and isinstance(value, str) and value.strip():
            text[key] = value.strip()


def course_lists(focus, other, city):
    """The three course lists from config.py, after the admin's switches.

    focus = courses with a page for every area of a focus city
    other = courses with a page for every area of the other cities
    city  = courses with one page per city
    Only the courses in the original `focus` list have the practice questions
    and study tips an area page needs, so only those can be area-level.
    """
    saved = OV.get("courses") or {}

    def on(key, flag, default):
        c = saved.get(key) or {}
        if c.get("hidden"):
            return False
        return bool(c.get(flag, default))

    new_focus = [k for k in focus if on(k, "area_focus", True)]
    new_other = [k for k in focus if on(k, "area_other", k in other)]
    candidates = list(city) + [k for k, c in saved.items() if c.get("custom") and k not in city]
    new_city = [k for k in candidates
                if k in new_focus or k in new_other or on(k, "city_pages", not (saved.get(k) or {}).get("custom"))]
    return new_focus, new_other, new_city


# ------------------------------------------------------------------ data_courses.py
def apply_courses(courses, order, general_faqs, boards):
    saved = OV.get("courses") or {}
    for key, c in saved.items():
        if key not in courses:
            if not c.get("custom") or not str(c.get("name", "")).strip():
                continue
            one = str(c.get("one", "")).strip() or str(c["name"]).strip()
            courses[key] = dict(
                name=str(c["name"]).strip(), label=str(c.get("label") or c["name"]).strip(),
                board=c.get("board") if c.get("board") in boards else next(iter(boards)),
                classes=[n for n in (9, 10, 11, 12) if n in (c.get("classes") or [])],
                one=one, intro=[str(p) for p in c.get("intro") or [one]], plan=[str(p) for p in c.get("plan") or []],
                facts=_pairs(c.get("facts")), faqs=_pairs(c.get("faqs")))
            if key not in order:
                order.append(key)
            continue
        target = courses[key]
        if str(c.get("name", "")).strip():
            target["name"] = str(c["name"]).strip()
        if str(c.get("one", "")).strip():
            target["one"] = str(c["one"]).strip()
        if c.get("intro"):
            target["intro"] = [str(p) for p in c["intro"]]
        if "plan" in c and isinstance(c["plan"], list):
            target["plan"] = [str(p) for p in c["plan"]]
        if "facts" in c and isinstance(c["facts"], list):
            target["facts"] = _pairs(c["facts"])
        if "faqs" in c and isinstance(c["faqs"], list):
            target["faqs"] = _pairs(c["faqs"])
    order[:] = [k for k in order if not (saved.get(k) or {}).get("hidden")]
    faqs = _pairs(OV.get("general_faqs"))
    if faqs:
        general_faqs[:] = faqs


# ------------------------------------------------------------------ data_cities.py
def apply_cities(cities, focus_order, exams):
    saved = OV.get("cities")
    if not isinstance(saved, list) or not saved:
        return
    out = []
    for c in saved:
        if not c.get("enabled", True):
            continue
        zones = []
        for z in c.get("zones") or []:
            areas = [str(a).strip() for a in z.get("areas") or [] if str(a).strip()]
            if not areas or not str(z.get("name", "")).strip():
                continue
            zone = dict(name=str(z["name"]).strip(),
                        blurb=str(z.get("blurb", "")).strip() or "one of the residential parts of the city",
                        areas=areas)
            if str(z.get("inp", "")).strip():
                zone["inp"] = str(z["inp"]).strip()
            zones.append(zone)
        if not zones:
            continue
        cet = exams.get(c.get("exam")) or exams.get("cuet-physics") or next(iter(exams.values()))
        out.append(dict(slug=c["slug"], name=c["name"], aka=c.get("aka", ""), state=c.get("state", ""),
                        focus=bool(c.get("focus")), boards=c.get("boards", ""), study=c.get("study", ""),
                        online=c.get("online", ""), cet=cet, zones=zones))
    if out:
        cities[:] = out
        focus_order[:] = [c["slug"] for c in out if c["focus"]]
