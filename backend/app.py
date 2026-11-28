"""PhysicsTeach backend: serves the website, saves demo requests and runs the admin panel.

Run on your own computer:   python backend/app.py        (then open http://localhost:8000/admin/)
Run on a server:            gunicorn --chdir backend app:app --workers 1 --threads 8

Keep it to ONE worker: the freshly built site and the build status live in
this process. Threads handle the traffic.
"""
import csv
import datetime
import functools
import hashlib
import hmac
import io
import os
import re
import secrets
import time
from urllib.parse import urlparse

from flask import (Flask, Response, abort, flash, jsonify, redirect, render_template, request, send_file,
                   send_from_directory, session, url_for)
from werkzeug.middleware.proxy_fix import ProxyFix
from werkzeug.security import check_password_hash, generate_password_hash, safe_join

import sitebuild
import store

HERE = os.path.dirname(os.path.abspath(__file__))
DEV = os.environ.get("PT_DEV") == "1"
HASH = "pbkdf2:sha256:600000"
TEXT_LIMIT = 6000

app = Flask(__name__, static_folder=None, template_folder=os.path.join(HERE, "templates"))
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)


def _secret_key():
    key = os.environ.get("SECRET_KEY", "").strip()
    if key:
        return key
    key = store.get_setting("secret_key")
    if not key:
        key = secrets.token_hex(32)
        store.set_setting("secret_key", key)
    return key


app.config.update(
    SECRET_KEY=_secret_key(),
    SESSION_COOKIE_NAME="pt_admin",
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=not DEV,
    PERMANENT_SESSION_LIFETIME=datetime.timedelta(hours=12),
    MAX_CONTENT_LENGTH=512 * 1024,
)


# ====================================================================== helpers
def clean(value, limit=200):
    return re.sub(r"\s+", " ", (value or "")).strip()[:limit]


def lines(value, limit=60):
    return [clean(x, 400) for x in (value or "").splitlines() if clean(x)][:limit]


def paragraphs(value):
    return [clean(p, 1500) for p in re.split(r"\n\s*\n", (value or "").replace("\r", "")) if clean(p)][:8]


def label_pairs(value):
    out = []
    for row in lines(value, 12):
        if ":" in row:
            a, b = row.split(":", 1)
            if clean(a) and clean(b):
                out.append([clean(a, 60), clean(b, 300)])
    return out


def faq_pairs():
    qs, answers = request.form.getlist("faq_q"), request.form.getlist("faq_a")
    return [[clean(q, 200), clean(a, 1200)] for q, a in zip(qs, answers) if clean(q) and clean(a)][:30]


def phone_parts(raw):
    digits = re.sub(r"\D", "", raw or "")
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    if len(digits) == 11 and digits.startswith("0"):
        digits = digits[1:]
    if len(digits) != 10:
        return None
    return dict(display="+91 %s %s" % (digits[:5], digits[5:]), tel="+91" + digits, wa="91" + digits, plain=digits)


def client_hash():
    return hashlib.sha256((app.config["SECRET_KEY"] + (request.remote_addr or "")).encode()).hexdigest()[:32]


_canon = dict(at=0.0, host="")


def canonical_host():
    """Host of the real website address (looked up at most once a minute)."""
    if time.time() - _canon["at"] > 60:
        base = (store.get_setting("site") or {}).get("base") or sitebuild.defaults()["site"]["base"]
        _canon.update(at=time.time(), host=urlparse(base).netloc.lower())
    return _canon["host"]


@app.template_filter("ist")
def ist(dt):
    if not dt:
        return ""
    if isinstance(dt, str):
        dt = datetime.datetime.fromisoformat(dt)
    return (dt + datetime.timedelta(hours=5, minutes=30)).strftime("%d %b %Y, %I:%M %p").replace(" 0", " ")


# ====================================================================== security
def csrf_token():
    if "csrf" not in session:
        session["csrf"] = secrets.token_urlsafe(24)
    return session["csrf"]


def current_admin():
    admin_id = session.get("admin")
    if not admin_id:
        return None
    admin = store.get_admin(admin_id=admin_id)
    if not admin or admin["password_hash"][-16:] != session.get("mark"):
        session.clear()
        return None
    return admin


def setup_code():
    code = os.environ.get("SETUP_CODE", "").strip()
    if code:
        return code
    code = store.get_setting("setup_code")
    if not code:
        code = secrets.token_urlsafe(18)
        store.set_setting("setup_code", code)
    return code


_failures = {}


def too_many_failures(key):
    recent = [t for t in _failures.get(key, []) if time.time() - t < 900]
    _failures[key] = recent
    return len(recent) >= 5


def note_failure(key):
    _failures.setdefault(key, []).append(time.time())


OPEN_ENDPOINTS = {"admin_login", "admin_setup", "admin_static"}


@app.before_request
def guard_admin():
    if not request.path.startswith("/admin"):
        return None
    if request.method == "POST":
        sent = request.form.get("csrf", "")
        if not sent or not hmac.compare_digest(sent, session.get("csrf", "")):
            abort(400, "This form has expired. Go back, reload the page and try again.")
    if request.endpoint in OPEN_ENDPOINTS:
        return None
    if store.admin_count() == 0:
        return redirect(url_for("admin_setup"))
    if not current_admin():
        return redirect(url_for("admin_login", next=request.path if request.method == "GET" else None))
    return None


@app.after_request
def headers(resp):
    resp.headers.setdefault("X-Content-Type-Options", "nosniff")
    resp.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    private = request.path.startswith(("/admin", "/api", "/panel"))
    if private:
        resp.headers["X-Robots-Tag"] = "noindex, nofollow"
        resp.headers["Cache-Control"] = "no-store"
        resp.headers["X-Frame-Options"] = "DENY"
    else:
        host = request.host.split(":")[0].lower()
        canon = canonical_host()
        if host not in (canon, "www." + canon):
            # A test address (for example *.onrender.com) must not be indexed as a copy of the real site.
            resp.headers["X-Robots-Tag"] = "noindex, nofollow"
    return resp


@app.context_processor
def template_globals():
    return dict(csrf_token=csrf_token, admin=current_admin() if request.path.startswith("/admin") else None,
                dirty=sitebuild.is_dirty() if request.path.startswith("/admin") else False,
                build=sitebuild.state, statuses=store.LEAD_STATUSES)


# ====================================================================== public: lead API
def _lead_origins():
    canon = canonical_host()
    allowed = {"https://" + canon, "https://www." + canon}
    allowed |= {o.strip().rstrip("/") for o in os.environ.get("LEAD_ORIGINS", "").split(",") if o.strip()}
    return allowed


def _cors(resp):
    origin = request.headers.get("Origin", "")
    if origin and origin in _lead_origins():
        resp.headers["Access-Control-Allow-Origin"] = origin
        resp.headers["Access-Control-Allow-Headers"] = "Content-Type"
        resp.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
        resp.headers["Vary"] = "Origin"
    return resp


@app.route("/api/lead", methods=["POST", "OPTIONS"])
def api_lead():
    if request.method == "OPTIONS":
        return _cors(Response(status=204))
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        data = request.form
    if clean(str(data.get("website", ""))):                 # hidden field: only bots fill it in
        return _cors(jsonify(ok=True))
    name = clean(str(data.get("name", "")), 80)
    digits = re.sub(r"\D", "", str(data.get("phone", "")))
    if not name or not 10 <= len(digits) <= 13:
        return _cors(jsonify(ok=False, error="Enter your name and a 10-digit phone number.")), 400
    parts = phone_parts(digits)
    phone = parts["plain"] if parts else "+" + digits
    course = clean(str(data.get("course", "")), 100)
    area = clean(str(data.get("area", "")), 150)
    page = clean(str(data.get("page", "")), 300)
    if not page.startswith("/"):
        page = ""
    who = client_hash()
    if store.recent_lead_count(who, 10) >= 6:
        return _cors(jsonify(ok=False, error="Too many requests. Please call instead.")), 429
    if not store.same_lead_exists(phone, course, 10):
        store.add_lead(name, phone, course, area, page, who)
    return _cors(jsonify(ok=True)), 201


@app.route("/healthz")
def healthz():
    return "ok"


# ====================================================================== admin: sign in
def _valid_username(u):
    return bool(re.fullmatch(r"[A-Za-z0-9._-]{3,32}", u))


@app.route("/admin/setup", methods=["GET", "POST"])
def admin_setup():
    if store.admin_count() > 0:
        return redirect(url_for("admin_login"))
    code = request.values.get("code", "")
    code_ok = bool(code) and hmac.compare_digest(code, setup_code())
    error = ""
    if request.method == "POST":
        username, pw, pw2 = clean(request.form.get("username"), 40), request.form.get("password", ""), request.form.get("password2", "")
        if too_many_failures("setup:" + client_hash()):
            error = "Too many wrong tries. Wait 15 minutes."
        elif not code_ok:
            note_failure("setup:" + client_hash())
            error = "The setup code is not right."
        elif not _valid_username(username):
            error = "Choose an admin ID of 3 to 32 letters or numbers (no spaces)."
        elif len(pw) < 10:
            error = "Choose a password of at least 10 characters."
        elif pw != pw2:
            error = "The two passwords do not match."
        else:
            store.create_admin(username, generate_password_hash(pw, method=HASH))
            store.delete_setting("setup_code")
            admin = store.get_admin(username=username)
            session.clear()
            session.permanent = True
            session.update(admin=admin["id"], mark=admin["password_hash"][-16:])
            flash("Admin account created. Keep the ID and password somewhere safe.")
            return redirect(url_for("admin_home"))
    return render_template("setup.html", code=code, code_ok=code_ok, error=error)


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if store.admin_count() == 0:
        return redirect(url_for("admin_setup"))
    error = ""
    if request.method == "POST":
        who = "login:" + client_hash()
        username = clean(request.form.get("username"), 40)
        if too_many_failures(who):
            error = "Too many wrong tries. Wait 15 minutes and try again."
        else:
            admin = store.get_admin(username=username)
            if admin and check_password_hash(admin["password_hash"], request.form.get("password", "")):
                session.clear()
                session.permanent = True
                session.update(admin=admin["id"], mark=admin["password_hash"][-16:])
                target = request.form.get("next", "")
                return redirect(target if target.startswith("/admin") else url_for("admin_home"))
            note_failure(who)
            error = "The admin ID or password is not right."
    return render_template("login.html", error=error, next=request.args.get("next", ""))


@app.route("/admin/logout", methods=["POST"])
def admin_logout():
    session.clear()
    return redirect(url_for("admin_login"))


@app.route("/admin/account", methods=["GET", "POST"])
def admin_account():
    admin = current_admin()
    if request.method == "POST":
        new, again = request.form.get("new", ""), request.form.get("again", "")
        if not check_password_hash(admin["password_hash"], request.form.get("current", "")):
            flash("The current password is not right.", "error")
        elif len(new) < 10:
            flash("Choose a new password of at least 10 characters.", "error")
        elif new != again:
            flash("The two new passwords do not match.", "error")
        else:
            hashed = generate_password_hash(new, method=HASH)
            store.set_admin_password(admin["id"], hashed)
            session["mark"] = hashed[-16:]
            flash("Password changed.")
        return redirect(url_for("admin_account"))
    return render_template("account.html")


@app.route("/admin/static/<path:name>")
def admin_static(name):
    return send_from_directory(os.path.join(HERE, "static"), name, max_age=3600)


# ====================================================================== admin: dashboard + leads
@app.route("/admin/")
def admin_home():
    recent, _ = store.list_leads(limit=6)
    eff = sitebuild.effective()
    report = sitebuild.state["report"] or store.get_setting("last_publish") or sitebuild.shipped_report() or {}
    return render_template("dashboard.html", counts=store.lead_counts(), recent=recent, report=report,
                           n_cities=sum(1 for c in eff["cities"] if c.get("enabled", True)),
                           n_areas=sum(len(z["areas"]) for c in eff["cities"] if c.get("enabled", True) for z in c["zones"]),
                           n_courses=sum(1 for c in eff["courses"].values() if not c["hidden"]),
                           site=eff["site"], sqlite=store.IS_SQLITE)


PER_PAGE = 50


@app.route("/admin/leads")
def admin_leads():
    q, status = clean(request.args.get("q"), 60), request.args.get("status", "")
    if status not in dict(store.LEAD_STATUSES):
        status = ""
    page = max(1, request.args.get("page", 1, type=int))
    rows, total = store.list_leads(q, status, PER_PAGE, (page - 1) * PER_PAGE)
    return render_template("leads.html", rows=rows, total=total, q=q, status=status, page=page,
                           pages=max(1, -(-total // PER_PAGE)), counts=store.lead_counts())


@app.route("/admin/leads/<int:lead_id>", methods=["POST"])
def admin_lead_update(lead_id):
    if request.form.get("action") == "delete":
        store.delete_lead(lead_id)
        flash("Lead deleted.")
    else:
        status = request.form.get("status", "new")
        if status not in dict(store.LEAD_STATUSES):
            status = "new"
        store.update_lead(lead_id, status, clean(request.form.get("note"), 500))
        flash("Lead updated.")
    return redirect(request.form.get("back") if (request.form.get("back") or "").startswith("/admin/leads") else url_for("admin_leads"))


def _csv_cell(value):
    value = "" if value is None else str(value)
    return "'" + value if value[:1] in "=+-@\t\r" else value        # stop spreadsheet formulas


@app.route("/admin/leads.csv")
def admin_leads_csv():
    q, status = clean(request.args.get("q"), 60), request.args.get("status", "")
    rows, _ = store.list_leads(q, status if status in dict(store.LEAD_STATUSES) else "", limit=0)
    labels = dict(store.LEAD_STATUSES)
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["Date (IST)", "Name", "Phone", "Class / course", "Area", "Status", "Note", "Page"])
    for r in rows:
        w.writerow([_csv_cell(x) for x in (ist(r["created_at"]), r["name"], r["phone"], r["course"], r["area"],
                                           labels.get(r["status"], r["status"]), r["note"], r["page"])])
    name = "physicsteach-leads-%s.csv" % (store.now() + datetime.timedelta(hours=5, minutes=30)).strftime("%Y-%m-%d")
    return Response("﻿" + buf.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=%s" % name})


# ====================================================================== admin: contact details
@app.route("/admin/contact", methods=["GET", "POST"])
def admin_contact():
    eff = sitebuild.effective()
    site = eff["site"]
    if request.method == "POST":
        f, errors = request.form, []
        phone, wa = phone_parts(f.get("phone")), phone_parts(f.get("whatsapp"))
        email, youtube, base = clean(f.get("email"), 120), clean(f.get("youtube"), 200), clean(f.get("base"), 120).rstrip("/")
        ga4, gsc = clean(f.get("ga4_id"), 20).upper(), clean(f.get("gsc_verification"), 120)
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
        address = [x for x in (clean(f.get("address1"), 120), clean(f.get("address2"), 120)) if x]
        if errors:
            for e in errors:
                flash(e, "error")
            return render_template("contact.html", site=dict(site, **{k: f.get(k, "") for k in (
                "email", "youtube", "base", "ga4_id", "gsc_verification", "demo_label", "years", "students")}),
                phone=f.get("phone", ""), whatsapp=f.get("whatsapp", ""), address=[f.get("address1", ""), f.get("address2", "")],
                show_address=bool(f.get("show_address")))
        store.set_setting("site", dict(
            phone_display=phone["display"], phone_tel=phone["tel"], whatsapp=wa["wa"], email=email,
            address_lines=address or site["address_lines"], show_address=bool(f.get("show_address")),
            youtube=youtube or site["youtube"], base=base, ga4_id=ga4, gsc_verification=gsc,
            demo_label=clean(f.get("demo_label"), 40) or site["demo_label"],
            years=clean(f.get("years"), 8) or site["years"], students=clean(f.get("students"), 10) or site["students"]))
        _canon["at"] = 0.0
        sitebuild.mark_dirty()
        flash("Saved. Press Publish to put the change on every page.")
        return redirect(url_for("admin_contact"))
    lines_ = site["address_lines"] + ["", ""]
    return render_template("contact.html", site=site, phone=site["phone_tel"][-10:], whatsapp=site["whatsapp"][-10:],
                           address=lines_[:2], show_address=site["show_address"])


# ====================================================================== admin: page text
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


@app.route("/admin/text", methods=["GET", "POST"])
def admin_text():
    eff, d = sitebuild.effective(), sitebuild.defaults()
    if request.method == "POST":
        changed = {}
        for key, _label, _hint, _rows in TEXT_FIELDS:
            value = clean(request.form.get(key), 600)
            if value and value != d["text"][key]:
                changed[key] = value
        store.set_setting("text", changed)
        faqs = faq_pairs()
        store.set_setting("general_faqs", faqs if faqs and faqs != d["general_faqs"] else [])
        sitebuild.mark_dirty()
        flash("Saved. Press Publish to put the change on the website.")
        return redirect(url_for("admin_text"))
    return render_template("text.html", fields=TEXT_FIELDS, text=eff["text"], defaults=d["text"], faqs=eff["general_faqs"])


# ====================================================================== admin: courses
def _course_form(key, existing, custom):
    f = request.form
    c = dict(name=clean(f.get("name"), 80), one=clean(f.get("one"), 300), intro=paragraphs(f.get("intro")),
             plan=lines(f.get("plan"), 10), facts=label_pairs(f.get("facts")), faqs=faq_pairs(),
             hidden=not f.get("show"), city_pages=bool(f.get("city_pages")),
             area_focus=bool(f.get("area_focus")), area_other=bool(f.get("area_other")))
    errors = []
    if not c["name"]:
        errors.append("Give the course a name.")
    if not c["one"]:
        errors.append("Write the one-line summary.")
    if not c["intro"]:
        errors.append("Write at least one paragraph about the course.")
    if custom:
        d = sitebuild.defaults()
        c.update(custom=True, label=clean(f.get("label"), 40) or c["name"],
                 board=f.get("board") if f.get("board") in d["boards"] else "projectile",
                 classes=[n for n in (9, 10, 11, 12) if f.get("class_%d" % n)])
    return c, errors


@app.route("/admin/courses")
def admin_courses():
    return render_template("courses.html", courses=sitebuild.effective()["courses"])


@app.route("/admin/courses/new", methods=["GET", "POST"])
def admin_course_new():
    d = sitebuild.defaults()
    blank = dict(key="", name="", label="", one="", intro=[], plan=[], facts=[], faqs=[], classes=[], board="projectile",
                 custom=True, hidden=False, city_pages=False, area_focus=False, area_other=False, area_capable=False)
    if request.method == "POST":
        c, errors = _course_form("", None, True)
        key = sitebuild.slugify(c["name"])
        taken = set(sitebuild.effective()["courses"]) | set(d["exams"]) | {"state-entrance-physics"}
        if key and key in taken:
            errors.append("A course with this name already exists.")
        if not key and c["name"]:
            errors.append("Use letters or numbers in the course name.")
        if errors:
            for e in errors:
                flash(e, "error")
            return render_template("course_edit.html", c=dict(blank, **c), boards=d["boards"], new=True)
        changes = sitebuild.saved("courses", {})
        changes[key] = c
        store.set_setting("courses", changes)
        sitebuild.mark_dirty()
        flash("Course added. Press Publish to create its pages.")
        return redirect(url_for("admin_courses"))
    return render_template("course_edit.html", c=blank, boards=d["boards"], new=True)


@app.route("/admin/courses/<key>", methods=["GET", "POST"])
def admin_course_edit(key):
    courses = sitebuild.effective()["courses"]
    if key not in courses:
        abort(404)
    cur = courses[key]
    d = sitebuild.defaults()
    if request.method == "POST":
        changes = sitebuild.saved("courses", {})
        if request.form.get("action") == "delete" and cur["custom"]:
            changes.pop(key, None)
            store.set_setting("courses", changes)
            sitebuild.mark_dirty()
            flash("Course removed. Press Publish to take its pages off the website.")
            return redirect(url_for("admin_courses"))
        if request.form.get("action") == "reset" and not cur["custom"]:
            changes.pop(key, None)
            store.set_setting("courses", changes)
            sitebuild.mark_dirty()
            flash("Course put back to the original text. Press Publish to apply.")
            return redirect(url_for("admin_course_edit", key=key))
        c, errors = _course_form(key, cur, cur["custom"])
        if not cur["area_capable"]:
            c["area_focus"] = c["area_other"] = False
        if errors:
            for e in errors:
                flash(e, "error")
            return render_template("course_edit.html", c=dict(cur, **c), boards=d["boards"], new=False)
        changes[key] = c
        store.set_setting("courses", changes)
        sitebuild.mark_dirty()
        flash("Saved. Press Publish to put the change on the website.")
        return redirect(url_for("admin_courses"))
    return render_template("course_edit.html", c=cur, boards=d["boards"], new=False)


# ====================================================================== admin: cities
def _city_form(existing_slug):
    f = request.form
    zones, errors, seen = [], [], {}
    names, inps, blurbs, areas_raw = (f.getlist("zone_name"), f.getlist("zone_inp"), f.getlist("zone_blurb"), f.getlist("zone_areas"))
    for name, inp, blurb, raw in zip(names, inps, blurbs, areas_raw):
        areas = []
        for a in re.split(r"[\n,]", raw or ""):
            a = clean(a, 60)
            slug = sitebuild.slugify(a)
            if not a or not slug:
                continue
            if slug in seen:
                errors.append("“%s” is entered twice (also under %s). Each area can appear once in a city." % (a, seen[slug]))
                continue
            seen[slug] = clean(name, 60) or "another zone"
            areas.append(a)
        if not clean(name) and not areas:
            continue
        if not clean(name):
            errors.append("Give a name to the zone that holds %s." % areas[0])
        if not areas:
            errors.append("Add at least one area to %s, or clear the zone name to remove it." % clean(name, 60))
        zones.append(dict(name=clean(name, 60), inp=clean(inp, 60), blurb=clean(blurb, 200).rstrip("."), areas=areas))
    city = dict(name=clean(f.get("name"), 50), aka=clean(f.get("aka"), 50), state=clean(f.get("state"), 50),
                focus=bool(f.get("focus")), enabled=bool(f.get("enabled")), boards=clean(f.get("boards"), 120),
                study=clean(f.get("study"), 700), online=clean(f.get("online"), 400), exam=f.get("exam", ""), zones=zones)
    for field, msg in (("name", "Enter the city name."), ("state", "Enter the state."),
                       ("boards", "Enter the school boards (for example: CBSE, ICSE and the state board)."),
                       ("study", "Write a few lines on how students in this city prepare."),
                       ("online", "Write a line on why online classes suit this city.")):
        if not city[field]:
            errors.append(msg)
    if city["exam"] not in sitebuild.defaults()["exams"]:
        errors.append("Choose the state exam for this city.")
    if not zones:
        errors.append("Add at least one zone with one area.")
    return city, errors


def _save_cities(cities):
    store.set_setting("cities", cities)
    sitebuild.mark_dirty()


@app.route("/admin/cities")
def admin_cities():
    d = sitebuild.defaults()
    return render_template("cities.html", cities=sitebuild.effective()["cities"], exams=d["exams"],
                           builtin={c["slug"] for c in d["cities"]})


@app.route("/admin/cities/new", methods=["GET", "POST"])
def admin_city_new():
    d = sitebuild.defaults()
    blank = dict(slug="", name="", aka="", state="", focus=False, enabled=True, boards="", study="", online="",
                 exam="cuet-physics", zones=[])
    if request.method == "POST":
        city, errors = _city_form("")
        cities = sitebuild.effective()["cities"]
        slug = sitebuild.slugify(city["name"])
        if slug and any(c["slug"] == slug for c in cities):
            errors.append("This city is already in the list.")
        if city["name"] and not slug:
            errors.append("Use letters in the city name.")
        if errors:
            for e in errors:
                flash(e, "error")
            return render_template("city_edit.html", c=dict(blank, **city), exams=d["exams"], new=True, removable=False)
        city["slug"] = slug
        _save_cities(cities + [city])
        flash("%s added. Press Publish to create its pages." % city["name"])
        return redirect(url_for("admin_cities"))
    return render_template("city_edit.html", c=blank, exams=d["exams"], new=True, removable=False)


@app.route("/admin/cities/<slug>", methods=["GET", "POST"])
def admin_city_edit(slug):
    d = sitebuild.defaults()
    cities = sitebuild.effective()["cities"]
    index = next((i for i, c in enumerate(cities) if c["slug"] == slug), None)
    if index is None:
        abort(404)
    cur = cities[index]
    removable = slug not in {c["slug"] for c in d["cities"]}
    if request.method == "POST":
        action = request.form.get("action", "save")
        others_on = any(c.get("enabled", True) for i, c in enumerate(cities) if i != index)
        if action == "delete" and removable:
            _save_cities(cities[:index] + cities[index + 1:])
            flash("%s removed. Press Publish to take its pages off the website." % cur["name"])
            return redirect(url_for("admin_cities"))
        if action == "toggle":
            if cur.get("enabled", True) and not others_on:
                flash("At least one city has to stay switched on.", "error")
            else:
                cur["enabled"] = not cur.get("enabled", True)
                _save_cities(cities)
                flash("%s switched %s. Press Publish to apply." % (cur["name"], "on" if cur["enabled"] else "off"))
            return redirect(url_for("admin_cities"))
        city, errors = _city_form(slug)
        if not city["enabled"] and not others_on:
            errors.append("At least one city has to stay switched on.")
        if errors:
            for e in errors:
                flash(e, "error")
            return render_template("city_edit.html", c=dict(cur, **city), exams=d["exams"], new=False, removable=removable)
        city["slug"] = slug
        cities[index] = city
        _save_cities(cities)
        flash("Saved. Press Publish to put the change on the website.")
        return redirect(url_for("admin_cities"))
    return render_template("city_edit.html", c=cur, exams=d["exams"], new=False, removable=removable)


# ====================================================================== admin: publish
@app.route("/admin/publish", methods=["GET", "POST"])
def admin_publish():
    if request.method == "POST":
        if request.form.get("action") == "reset":
            for key in sitebuild.CONTENT_KEYS:
                store.delete_setting(key)
            _canon["at"] = 0.0
            sitebuild.mark_dirty()
            flash("Every change made in this panel has been removed. Press Publish to rebuild the original website.")
            return redirect(url_for("admin_publish"))
        sitebuild.build_async()
        return redirect(url_for("admin_publish"))
    return render_template("publish.html", last=store.get_setting("last_publish"), has_changes=sitebuild.has_changes())


@app.route("/admin/publish/status")
def admin_publish_status():
    s = sitebuild.state
    return jsonify(status=s["status"], message=s["message"], dirty=sitebuild.is_dirty(),
                   seconds=int((s["finished"] or time.time()) - s["started"]) if s["started"] else 0)


# ====================================================================== public: the website
def _site_file(path):
    root = sitebuild.current_dir()
    if any(part.startswith(".") for part in path.split("/")):
        return None, None
    full = safe_join(root, path) if path else root
    if full is None:
        return None, None
    if os.path.isdir(full):
        if path and not path.endswith("/"):
            return None, "/" + path + "/"
        full = os.path.join(full, "index.html")
    return (full if os.path.isfile(full) else None), None


@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def website(path):
    if path.startswith("panel") and not current_admin():
        return redirect(url_for("admin_login", next="/admin/"))
    full, go = _site_file(path)
    if go:
        return redirect(go, code=301)
    if not full:
        missing = os.path.join(sitebuild.current_dir(), "404.html")
        if os.path.isfile(missing):
            return send_file(missing, max_age=0), 404
        abort(404)
    if full.endswith(".html"):
        age = 300
    elif "v" in request.args or "/assets/fonts/" in full or "/assets/img/" in full:
        age = 31536000
    else:
        age = 3600
    return send_file(full, conditional=True, max_age=age)


# ====================================================================== start-up
def _startup():
    if os.environ.get("RESET_ADMIN", "").lower() == "yes":
        store.delete_admins()
        print("RESET_ADMIN=yes: admin account removed. Remove this variable after you set the admin up again.", flush=True)
    if store.admin_count() == 0:
        print("No admin yet. Create one at  /admin/setup?code=%s" % setup_code(), flush=True)
    sitebuild.start()


_startup()

if __name__ == "__main__":
    os.environ.setdefault("PT_DEV", "1")
    app.config["SESSION_COOKIE_SECURE"] = False
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "8000")), debug=False)
