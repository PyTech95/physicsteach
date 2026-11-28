#!/usr/bin/env python3
"""Print the site's built-in data as JSON. The admin panel uses this as the
starting point for its forms:  python3 generator/defaults.py
"""
import json
import os
import sys

os.environ.pop("PT_OVERRIDES", None)          # always the untouched data files
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import SITE, TEXT, FOCUS_CITY_COURSES, OTHER_CITY_COURSES, CITY_LEVEL_COURSES   # noqa: E402
from data_cities import CITIES, EXAMS                                                        # noqa: E402
from data_courses import COURSES, COURSE_ORDER, GENERAL_FAQS, BOARDS                         # noqa: E402


def main():
    cities = []
    for c in CITIES:
        d = {k: c[k] for k in ("slug", "name", "aka", "state", "focus", "boards", "study", "online")}
        d["exam"] = c["cet"]["slug"]
        d["enabled"] = True
        d["zones"] = [dict(name=z["name"], inp=z.get("inp", ""), blurb=z["blurb"], areas=list(z["areas"])) for z in c["zones"]]
        cities.append(d)
    courses = {}
    for key in COURSE_ORDER:
        c = COURSES[key]
        courses[key] = dict(name=c["name"], label=c["label"], board=c["board"], classes=c["classes"], one=c["one"],
                            intro=c["intro"], plan=c["plan"], facts=[list(f) for f in c["facts"]],
                            faqs=[list(f) for f in c["faqs"]])
    json.dump(dict(
        site=SITE, text=TEXT, cities=cities, courses=courses, course_order=COURSE_ORDER,
        general_faqs=[list(f) for f in GENERAL_FAQS],
        exams={slug: e["name"] for slug, e in EXAMS.items()},
        boards={bid: b["q"] for bid, b in BOARDS.items()},
        area_courses=FOCUS_CITY_COURSES, other_city_courses=OTHER_CITY_COURSES, city_courses=CITY_LEVEL_COURSES,
    ), sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
