"""Database: admin users, demo leads and the changes saved from the admin panel.

Uses the database named in DATABASE_URL (PostgreSQL on Render). Without that
variable it uses a SQLite file in backend/data/, which is right for running
the project on your own computer.
"""
import datetime
import json
import os

from sqlalchemy import (Column, DateTime, Integer, MetaData, String, Table, Text, create_engine, delete, func, insert,
                        or_, select, update)

HERE = os.path.dirname(os.path.abspath(__file__))
LEAD_STATUSES = [("new", "New"), ("contacted", "Contacted"), ("demo", "Demo done"), ("enrolled", "Enrolled"),
                 ("closed", "Not interested")]


def _url():
    url = os.environ.get("DATABASE_URL", "").strip()
    if not url:
        path = os.environ.get("SQLITE_PATH") or os.path.join(HERE, "data", "physicsteach.db")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        return "sqlite:///" + path
    if url.startswith("postgres://"):
        url = "postgresql://" + url[len("postgres://"):]
    if url.startswith("postgresql://"):
        url = "postgresql+psycopg://" + url[len("postgresql://"):]
    return url


URL = _url()
IS_SQLITE = URL.startswith("sqlite")
engine = create_engine(URL, pool_pre_ping=True, pool_recycle=280)
meta = MetaData()

admins = Table(
    "admins", meta,
    Column("id", Integer, primary_key=True),
    Column("username", String(64), unique=True, nullable=False),
    Column("password_hash", String(255), nullable=False),
    Column("created_at", DateTime, nullable=False))

leads = Table(
    "leads", meta,
    Column("id", Integer, primary_key=True),
    Column("created_at", DateTime, nullable=False, index=True),
    Column("name", String(120), nullable=False),
    Column("phone", String(32), nullable=False, index=True),
    Column("course", String(120), nullable=False, default=""),
    Column("area", String(160), nullable=False, default=""),
    Column("page", String(300), nullable=False, default=""),
    Column("status", String(24), nullable=False, default="new", index=True),
    Column("note", Text, nullable=False, default=""),
    Column("ip_hash", String(64), nullable=False, default=""))

settings = Table(
    "settings", meta,
    Column("key", String(64), primary_key=True),
    Column("value", Text, nullable=False),
    Column("updated_at", DateTime, nullable=False))

meta.create_all(engine)


def now():
    """Current time in UTC, without a time zone (that is how every time is stored)."""
    return datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)


# ------------------------------------------------------------------ settings
def get_setting(key, default=None):
    with engine.connect() as c:
        row = c.execute(select(settings.c.value).where(settings.c.key == key)).first()
    if row is None:
        return default
    try:
        return json.loads(row[0])
    except ValueError:
        return default


def set_setting(key, value):
    text = json.dumps(value, ensure_ascii=False)
    with engine.begin() as c:
        done = c.execute(update(settings).where(settings.c.key == key).values(value=text, updated_at=now()))
        if done.rowcount == 0:
            c.execute(insert(settings).values(key=key, value=text, updated_at=now()))


def delete_setting(key):
    with engine.begin() as c:
        c.execute(delete(settings).where(settings.c.key == key))


# ------------------------------------------------------------------ admins
def admin_count():
    with engine.connect() as c:
        return c.execute(select(func.count()).select_from(admins)).scalar_one()


def get_admin(username=None, admin_id=None):
    q = select(admins)
    q = q.where(admins.c.id == admin_id) if admin_id is not None else q.where(func.lower(admins.c.username) == (username or "").lower())
    with engine.connect() as c:
        row = c.execute(q).mappings().first()
    return dict(row) if row else None


def create_admin(username, password_hash):
    with engine.begin() as c:
        c.execute(insert(admins).values(username=username, password_hash=password_hash, created_at=now()))


def set_admin_password(admin_id, password_hash):
    with engine.begin() as c:
        c.execute(update(admins).where(admins.c.id == admin_id).values(password_hash=password_hash))


def delete_admins():
    with engine.begin() as c:
        c.execute(delete(admins))


# ------------------------------------------------------------------ leads
def add_lead(name, phone, course, area, page, ip_hash):
    with engine.begin() as c:
        c.execute(insert(leads).values(created_at=now(), name=name, phone=phone, course=course, area=area, page=page,
                                       status="new", note="", ip_hash=ip_hash))


def recent_lead_count(ip_hash, minutes):
    since = now() - datetime.timedelta(minutes=minutes)
    with engine.connect() as c:
        return c.execute(select(func.count()).select_from(leads).where(
            leads.c.ip_hash == ip_hash, leads.c.created_at >= since)).scalar_one()


def same_lead_exists(phone, course, minutes):
    since = now() - datetime.timedelta(minutes=minutes)
    with engine.connect() as c:
        return c.execute(select(func.count()).select_from(leads).where(
            leads.c.phone == phone, leads.c.course == course, leads.c.created_at >= since)).scalar_one() > 0


def _lead_filter(q, search, status):
    if status:
        q = q.where(leads.c.status == status)
    if search:
        like = "%" + search.lower().replace("%", "").replace("_", "") + "%"
        q = q.where(or_(func.lower(leads.c.name).like(like), leads.c.phone.like(like), func.lower(leads.c.area).like(like),
                        func.lower(leads.c.course).like(like), func.lower(leads.c.note).like(like)))
    return q


def list_leads(search="", status="", limit=50, offset=0):
    with engine.connect() as c:
        total = c.execute(_lead_filter(select(func.count()).select_from(leads), search, status)).scalar_one()
        q = _lead_filter(select(leads), search, status).order_by(leads.c.created_at.desc(), leads.c.id.desc())
        if limit:
            q = q.limit(limit).offset(offset)
        rows = [dict(r) for r in c.execute(q).mappings()]
    return rows, total


def lead_counts():
    """Totals for the dashboard: all, by status, today and the last 7 days (India time)."""
    ist_now = now() + datetime.timedelta(hours=5, minutes=30)
    start_today = ist_now.replace(hour=0, minute=0, second=0, microsecond=0) - datetime.timedelta(hours=5, minutes=30)
    with engine.connect() as c:
        by_status = dict(c.execute(select(leads.c.status, func.count()).group_by(leads.c.status)).all())
        today = c.execute(select(func.count()).select_from(leads).where(leads.c.created_at >= start_today)).scalar_one()
        week = c.execute(select(func.count()).select_from(leads).where(
            leads.c.created_at >= start_today - datetime.timedelta(days=6))).scalar_one()
    return dict(total=sum(by_status.values()), by_status=by_status, today=today, week=week)


def update_lead(lead_id, status, note):
    with engine.begin() as c:
        c.execute(update(leads).where(leads.c.id == lead_id).values(status=status, note=note))


def delete_lead(lead_id):
    with engine.begin() as c:
        c.execute(delete(leads).where(leads.c.id == lead_id))
