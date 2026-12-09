"""Everything behind the admin sign-in: dashboard, leads, contact details, page text, cities, courses, publish."""
import datetime

from fastapi import APIRouter, Depends
from fastapi.responses import Response

from app.core.security import now, require_admin
from app.db.mongo import get_db
from app.models.schemas import CityIn, ContactIn, CourseIn, LeadUpdate, PostIn, TextIn
from app.services import cities, courses, leads, posts, publish, seed, site_settings
from app.services.common import mark_dirty

router = APIRouter(prefix="/api/admin", tags=["admin"], dependencies=[Depends(require_admin)])


# ------------------------------------------------------------------ dashboard
@router.get("/dashboard")
def dashboard():
    db = get_db()
    site, _ = site_settings.get_site()
    recent, _ = leads.listing(per_page=6)
    on = list(db.cities.find({"enabled": True}))
    return dict(counts=leads.counts(), recent=recent, statuses=leads.STATUSES, publish=publish.status(),
                site=dict(phone=site.get("phone_display", ""), whatsapp="+" + site.get("whatsapp", ""),
                          email=site.get("email", ""), base=site.get("base", "")),
                cities=len(on), areas=sum(len(z.get("areas", [])) for c in on for z in c.get("zones", [])),
                courses=db.courses.count_documents({"hidden": {"$ne": True}}),
                posts=db.posts.count_documents({"published": True}))


# ------------------------------------------------------------------ leads
@router.get("/leads")
def list_leads(q: str = "", status: str = "", page: int = 1):
    rows, total = leads.listing(q, status, page)
    return dict(rows=rows, total=total, page=max(1, page), pages=max(1, -(-total // 50)), counts=leads.counts(),
                statuses=leads.STATUSES)


@router.get("/leads/export.csv")
def export_leads(q: str = "", status: str = ""):
    name = "physicsteach-leads-%s.csv" % (now() + datetime.timedelta(hours=5, minutes=30)).strftime("%Y-%m-%d")
    return Response(leads.as_csv(q, status), media_type="text/csv",
                    headers={"Content-Disposition": "attachment; filename=%s" % name, "Cache-Control": "no-store"})


@router.patch("/leads/{lead_id}")
def update_lead(lead_id: str, data: LeadUpdate):
    leads.update(lead_id, data.status, data.note)
    return {"ok": True}


@router.delete("/leads/{lead_id}")
def delete_lead(lead_id: str):
    leads.delete(lead_id)
    return {"ok": True}


# ------------------------------------------------------------------ contact details + page text
@router.get("/contact")
def get_contact():
    return site_settings.contact()


@router.put("/contact")
def put_contact(data: ContactIn):
    site_settings.save_contact(data)
    return {"ok": True}


@router.get("/text")
def get_text():
    return site_settings.text()


@router.put("/text")
def put_text(data: TextIn):
    site_settings.save_text(data)
    return {"ok": True}


# ------------------------------------------------------------------ cities
@router.get("/cities")
def list_cities():
    return dict(cities=cities.listing(), exams=cities.exams())


@router.post("/cities")
def create_city(data: CityIn):
    return {"ok": True, "slug": cities.create(data)}


@router.get("/cities/{slug}")
def get_city(slug: str):
    return dict(city=cities.get(slug), exams=cities.exams())


@router.put("/cities/{slug}")
def update_city(slug: str, data: CityIn):
    cities.update(slug, data)
    return {"ok": True}


@router.post("/cities/{slug}/toggle")
def toggle_city(slug: str):
    return {"ok": True, "enabled": cities.toggle(slug)}


@router.delete("/cities/{slug}")
def delete_city(slug: str):
    cities.delete(slug)
    return {"ok": True}


# ------------------------------------------------------------------ courses
@router.get("/courses")
def list_courses():
    return dict(courses=courses.listing(), boards=courses.boards())


@router.post("/courses")
def create_course(data: CourseIn):
    return {"ok": True, "key": courses.create(data)}


@router.get("/courses/{key}")
def get_course(key: str):
    return dict(course=courses.get(key), boards=courses.boards())


@router.put("/courses/{key}")
def update_course(key: str, data: CourseIn):
    courses.update(key, data)
    return {"ok": True}


@router.post("/courses/{key}/reset")
def reset_course(key: str):
    courses.reset(key)
    return {"ok": True}


@router.delete("/courses/{key}")
def delete_course(key: str):
    courses.delete(key)
    return {"ok": True}


# ------------------------------------------------------------------ blog
@router.get("/posts")
def list_posts():
    return dict(posts=posts.listing())


@router.post("/posts")
def create_post(data: PostIn):
    return {"ok": True, "slug": posts.create(data)}


@router.get("/posts/{slug}")
def get_post(slug: str):
    return dict(post=posts.get(slug), courses=posts.course_choices())


@router.put("/posts/{slug}")
def update_post(slug: str, data: PostIn):
    return {"ok": True, "slug": posts.update(slug, data)}


@router.delete("/posts/{slug}")
def delete_post(slug: str):
    posts.delete(slug)
    return {"ok": True}


@router.get("/post-options")
def post_options():
    return dict(courses=posts.course_choices())


# ------------------------------------------------------------------ publish
@router.get("/publish")
def publish_status():
    return publish.status()


@router.post("/publish")
def publish_now():
    return {"ok": True, "started": publish.start()}


@router.post("/publish/reset-content")
def reset_content():
    """Put the original cities, courses and wording back. Leads and the admin account are kept."""
    seed.seed_all()
    mark_dirty()
    return {"ok": True}
