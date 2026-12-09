"""Shapes of the data the API accepts. Friendly checks and messages live in the services."""
from pydantic import BaseModel, Field


class LeadIn(BaseModel):
    name: str = ""
    phone: str = ""
    course: str = ""
    area: str = ""
    page: str = ""
    website: str = ""            # hidden field on the form: only bots fill it in


class LeadUpdate(BaseModel):
    status: str = "new"
    note: str = ""


class SetupIn(BaseModel):
    code: str = ""
    username: str = ""
    password: str = ""


class LoginIn(BaseModel):
    username: str = ""
    password: str = ""


class PasswordIn(BaseModel):
    current: str = ""
    new: str = ""


class ContactIn(BaseModel):
    phone: str = ""
    whatsapp: str = ""
    email: str = ""
    address1: str = ""
    address2: str = ""
    show_address: bool = True
    demo_label: str = ""
    years: str = ""
    students: str = ""
    base: str = ""
    youtube: str = ""
    gsc_verification: str = ""
    ga4_id: str = ""
    photo: str = ""
    hero_photo: str = ""


class TextIn(BaseModel):
    text: dict[str, str] = Field(default_factory=dict)
    general_faqs: list[list[str]] = Field(default_factory=list)


class PostIn(BaseModel):
    title: str = ""
    slug: str = ""
    description: str = ""        # the line shown in Google under the title
    excerpt: str = ""            # the line shown on the blog list and under the heading
    body: str = ""               # the article, in the simple formatting described on the admin page
    course: str = ""             # optional: a course to link to at the end of the post
    author: str = ""
    date: str = ""               # YYYY-MM-DD
    published: bool = False


class ZoneIn(BaseModel):
    name: str = ""
    inp: str = ""
    blurb: str = ""
    areas: list[str] = Field(default_factory=list)


class CityIn(BaseModel):
    name: str = ""
    aka: str = ""
    state: str = ""
    focus: bool = False
    enabled: bool = True
    boards: str = ""
    study: str = ""
    online: str = ""
    exam: str = ""
    zones: list[ZoneIn] = Field(default_factory=list)


class CourseIn(BaseModel):
    name: str = ""
    label: str = ""
    one: str = ""
    intro: list[str] = Field(default_factory=list)
    plan: list[str] = Field(default_factory=list)
    facts: list[list[str]] = Field(default_factory=list)
    faqs: list[list[str]] = Field(default_factory=list)
    hidden: bool = False
    city_pages: bool = False
    area_focus: bool = False
    area_other: bool = False
    board: str = "projectile"
    classes: list[int] = Field(default_factory=list)
