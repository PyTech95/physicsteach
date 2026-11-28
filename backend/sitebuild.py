"""Rebuilds the website with the changes saved in the admin panel.

The generator in /generator stays the single source of the pages. This module
only hands it a JSON file of saved changes (see generator/overrides.py), runs
it into a fresh folder and, if the build passes, starts serving that folder.
A failed build never replaces the site that is live.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

import store

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GEN = os.path.join(ROOT, "generator")
SHIPPED = os.path.join(ROOT, "site")                   # the site as committed to the repository
WORK = os.environ.get("PT_WORK_DIR") or os.path.join(tempfile.gettempdir(), "physicsteach-build")
CONTENT_KEYS = ("site", "text", "general_faqs", "courses", "cities")

_lock = threading.Lock()
_defaults = None
state = dict(dir=SHIPPED, status="idle", message="", report=None, started=0.0, finished=0.0)


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


# ------------------------------------------------------------------ data
def defaults():
    """The site's built-in data (from the generator's own files), read once."""
    global _defaults
    if _defaults is None:
        env = dict(os.environ)
        env.pop("PT_OVERRIDES", None)
        out = subprocess.run([sys.executable, os.path.join(GEN, "defaults.py")], capture_output=True, text=True,
                             env=env, timeout=60, check=True)
        _defaults = json.loads(out.stdout)
    return _defaults


def saved(key, fallback):
    value = store.get_setting(key)
    return value if isinstance(value, type(fallback)) and value else fallback


def effective():
    """Built-in data with the saved changes on top: what the admin forms show."""
    d = defaults()
    site = dict(d["site"])
    site.update({k: v for k, v in saved("site", {}).items() if k in site})
    text = dict(d["text"])
    text.update({k: v for k, v in saved("text", {}).items() if k in text and v})
    changes = saved("courses", {})
    courses = {}
    for key in d["course_order"] + [k for k, c in changes.items() if c.get("custom")]:
        base = d["courses"].get(key)
        c = changes.get(key) or {}
        if base is None and not c.get("custom"):
            continue
        row = dict(base or dict(name="", label="", board="projectile", classes=[], one="", intro=[], plan=[], facts=[], faqs=[]))
        for field in ("name", "one", "intro", "plan", "facts", "faqs") + (("label", "board", "classes") if base is None else ()):
            if field in c and (c[field] or field in ("plan", "facts", "faqs", "classes")):
                row[field] = c[field]
        custom = base is None
        row.update(key=key, custom=custom, hidden=bool(c.get("hidden")),
                   area_capable=key in d["area_courses"],
                   city_pages=bool(c.get("city_pages", key in d["city_courses"])),
                   area_focus=bool(c.get("area_focus", key in d["area_courses"])) and key in d["area_courses"],
                   area_other=bool(c.get("area_other", key in d["other_city_courses"])) and key in d["area_courses"])
        if row["area_focus"] or row["area_other"]:
            row["city_pages"] = True
        courses[key] = row
    return dict(site=site, text=text, general_faqs=saved("general_faqs", d["general_faqs"]), courses=courses,
                cities=saved("cities", d["cities"]))


def has_changes():
    return any(store.get_setting(k) for k in CONTENT_KEYS)


def draft():
    """Everything saved in the admin panel, published or not."""
    out = {k: store.get_setting(k) for k in CONTENT_KEYS}
    return {k: v for k, v in out.items() if v}


def published():
    """The changes that were in the last successful publish. A restart rebuilds from these,
    so a half-finished or broken edit never reaches the website by accident."""
    value = store.get_setting("published")
    return value if isinstance(value, dict) else {}


def mark_dirty():
    store.set_setting("dirty", True)


def is_dirty():
    return bool(store.get_setting("dirty", False))


# ------------------------------------------------------------------ build
def current_dir():
    return state["dir"]


def build_async(publish=True):
    """Start a rebuild in the background. Returns False if one is already running.

    publish=True  builds what is saved now and, if it passes, makes it the published version.
    publish=False rebuilds the last published version (used when the app starts).
    """
    with _lock:
        if state["status"] == "building":
            return False
        state.update(status="building", message="", started=time.time(), finished=0.0)
    threading.Thread(target=_build, args=(publish,), name="site-build", daemon=True).start()
    return True


def _friendly(err):
    last = [line for line in err.strip().splitlines() if line.strip()][-1:] or ["The build stopped without a message."]
    msg = last[0]
    if "two pages share the path" in msg:
        return msg + ". Two areas, or an area and a course, would get the same address. Rename one of them."
    if "link to a page that does not exist" in msg:
        return msg + ". A page still links to something that was switched off."
    return msg


def _build(publish):
    os.makedirs(WORK, exist_ok=True)
    out = os.path.join(WORK, "site-%d" % int(time.time() * 1000))
    ov_path = os.path.join(WORK, "overrides.json")
    report_path = os.path.join(WORK, "report.json")
    try:
        changes = draft() if publish else published()
        handed = json.loads(json.dumps(changes))
        api = os.environ.get("LEAD_API_URL", "").strip()
        if api:                                     # only when the HTML is hosted on another address
            handed.setdefault("site", {})["lead_api"] = api
        with open(ov_path, "w", encoding="utf-8") as f:
            json.dump(handed, f, ensure_ascii=False)
        env = dict(os.environ, PT_OVERRIDES=ov_path, PYTHONDONTWRITEBYTECODE="1")
        run = subprocess.run([sys.executable, os.path.join(GEN, "build.py"), "--out", out, "--report", report_path],
                             capture_output=True, text=True, env=env, timeout=600)
        if run.returncode != 0:
            raise RuntimeError(_friendly(run.stderr or run.stdout))
        with open(report_path, encoding="utf-8") as f:
            report = json.load(f)
        if report.get("duplicate_titles") or report.get("duplicate_descriptions"):
            raise RuntimeError("Two pages ended up with the same title or description. Check for an area or course "
                               "that was entered twice.")
        old = state["dir"]
        state.update(dir=out, status="ok", report=report, finished=time.time(),
                     message="%d pages built in %s seconds." % (report["pages"], report["seconds"]))
        if publish:
            store.set_setting("published", changes)
            store.set_setting("dirty", False)
            store.set_setting("last_publish", dict(at=store.now().isoformat(), pages=report["pages"], by_tier=report["by_tier"]))
        if old != SHIPPED and old != out:
            shutil.rmtree(old, ignore_errors=True)
    except Exception as exc:                        # the live site stays as it was
        shutil.rmtree(out, ignore_errors=True)
        state.update(status="error", finished=time.time(), message=str(exc)[:600])


def start():
    """Called once when the app starts: put the last published changes back on the website."""
    if published() or os.environ.get("LEAD_API_URL"):
        build_async(publish=False)


def shipped_report():
    try:
        with open(os.path.join(ROOT, "build-report.json"), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None
