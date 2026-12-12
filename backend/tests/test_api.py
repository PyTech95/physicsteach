import time

from tests.conftest import X


def test_site_data_is_seeded(client):
    data = client.get("/api/public/site-data").json()
    assert len(data["cities"]) == 14 and len(data["courses"]) == 11 and len(data["chapters"]) == 37
    assert sum(len(z["areas"]) for c in data["cities"] for z in c["zones"]) == 446
    assert data["site"]["phone_display"] == "+91 72778 55421"
    assert "_id" not in data["cities"][0]


def test_lead_form(client):
    lead = {"name": "Asha Rao", "phone": "98765 43210", "course": "Class 11", "area": "Jayanagar, Bangalore",
            "page": "/physics-teacher-in-bangalore/jayanagar/"}
    assert client.post("/api/leads", json=lead).status_code == 201
    assert client.post("/api/leads", json=lead).status_code == 201                       # repeat: accepted, stored once
    assert client.post("/api/leads", json={"name": "Bot", "phone": "9876500000", "website": "x"}).status_code == 200
    r = client.post("/api/leads", json={"name": "", "phone": "12"})
    assert r.status_code == 400 and "10-digit" in r.json()["errors"][0]
    from app.db.mongo import get_db
    assert get_db().leads.count_documents({}) == 1


def test_admin_needs_sign_in(client):
    assert client.get("/api/admin/leads").status_code == 401
    assert client.get("/api/admin/session").json() == {"admin_exists": False, "signed_in": False, "username": None}


def test_setup_and_login(client):
    bad = client.post("/api/admin/setup", json={"code": "wrong", "username": "owner", "password": "a-long-password"}, headers=X)
    assert bad.status_code == 400
    short = client.post("/api/admin/setup", json={"code": "test-setup-code", "username": "owner", "password": "short"}, headers=X)
    assert short.status_code == 400 and "10 characters" in short.json()["errors"][0]
    no_header = client.post("/api/admin/setup", json={"code": "test-setup-code", "username": "owner", "password": "a-long-password"})
    assert no_header.status_code == 400
    ok = client.post("/api/admin/setup", json={"code": "test-setup-code", "username": "owner", "password": "a-long-password"}, headers=X)
    assert ok.status_code == 200 and client.get("/api/admin/session").json()["signed_in"]
    again = client.post("/api/admin/setup", json={"code": "test-setup-code", "username": "two", "password": "a-long-password"}, headers=X)
    assert again.status_code == 409
    client.post("/api/admin/logout", headers=X)
    assert client.get("/api/admin/leads").status_code == 401
    assert client.post("/api/admin/login", json={"username": "owner", "password": "nope"}, headers=X).status_code == 401
    assert client.post("/api/admin/login", json={"username": "OWNER", "password": "a-long-password"}, headers=X).status_code == 200
    assert client.post("/api/admin/password", json={"current": "a-long-password", "new": "another-password-9"}, headers=X).status_code == 200
    assert client.get("/api/admin/dashboard").status_code == 200


def test_leads_admin(admin):
    admin.post("/api/leads", json={"name": "Asha Rao", "phone": "9876543210", "course": "Class 11", "area": "Jayanagar"})
    admin.post("/api/leads", json={"name": "=cmd()", "phone": "+91 91234 56789", "course": "NEET", "area": "Pune"})
    data = admin.get("/api/admin/leads").json()
    assert data["total"] == 2 and data["counts"]["by_status"]["new"] == 2
    found = admin.get("/api/admin/leads", params={"q": "pune"}).json()
    assert found["total"] == 1
    lead_id = found["rows"][0]["id"]
    assert admin.patch("/api/admin/leads/" + lead_id, json={"status": "contacted", "note": "call Sunday"}, headers=X).status_code == 200
    assert admin.patch("/api/admin/leads/" + lead_id, json={"status": "contacted"}).status_code == 400      # header missing
    assert admin.get("/api/admin/leads", params={"status": "contacted"}).json()["rows"][0]["note"] == "call Sunday"
    csv = admin.get("/api/admin/leads/export.csv")
    assert csv.headers["content-type"].startswith("text/csv") and "'=cmd()" in csv.text and "Asha Rao" in csv.text
    assert admin.delete("/api/admin/leads/" + lead_id, headers=X).status_code == 200
    assert admin.get("/api/admin/leads").json()["total"] == 1
    dash = admin.get("/api/admin/dashboard").json()
    assert dash["counts"]["today"] == 1 and dash["cities"] == 14 and dash["areas"] == 446 and dash["courses"] == 11


def test_contact_and_text(admin):
    form = admin.get("/api/admin/contact").json()
    assert form["phone"] == "7277855421"
    bad = admin.put("/api/admin/contact", json=dict(form, phone="12345"), headers=X)
    assert bad.status_code == 400 and "10 digits" in bad.json()["errors"][0]
    ok = admin.put("/api/admin/contact", json=dict(form, phone="98888 77777", whatsapp="+91 98888 77777", demo_label="Book a free demo class"), headers=X)
    assert ok.status_code == 200
    site = admin.get("/api/public/site-data").json()["site"]
    assert site["phone_display"] == "+91 98888 77777" and site["whatsapp"] == "919888877777" and site["demo_label"] == "Book a free demo class"
    assert admin.get("/api/admin/publish").json()["dirty"] is True
    assert admin.put("/api/admin/contact", json=dict(form, photo="../secret.jpg"), headers=X).status_code == 400
    assert admin.put("/api/admin/contact", json=dict(form, photo="img/sr-sir.jpg"), headers=X).status_code == 200
    assert admin.get("/api/public/site-data").json()["site"]["photo"] == "img/sr-sir.jpg"

    text = admin.get("/api/admin/text").json()
    values = {f["key"]: f["value"] for f in text["fields"]}
    values["home_h1"] = "Physics made clear, live with {teacher}"
    values["fees_answer"] = ""                                                    # empty = original wording
    r = admin.put("/api/admin/text", json={"text": values, "general_faqs": [["Is the demo free?", "Yes."], ["", ""]]}, headers=X)
    assert r.status_code == 200
    data = admin.get("/api/public/site-data").json()
    assert data["text"]["home_h1"].startswith("Physics made clear") and data["text"]["fees_answer"].startswith("Fees depend")
    assert data["general_faqs"] == [["Is the demo free?", "Yes."]]


def test_cities(admin):
    listing = admin.get("/api/admin/cities").json()
    assert len(listing["cities"]) == 14 and listing["exams"]["kcet-physics"] == "KCET"
    assert admin.post("/api/admin/cities/pune/toggle", headers=X).json()["enabled"] is False
    assert len(admin.get("/api/public/site-data").json()["cities"]) == 13
    new = dict(name="Lucknow", state="Uttar Pradesh", boards="CBSE, ISC and the UP Board", study="Most students attend CBSE or ISC schools.",
               online="No cross-city travel.", exam="cuet-physics", enabled=True, focus=False,
               zones=[dict(name="Trans-Gomti", blurb="the newer side across the Gomti river", areas=["Gomti Nagar, Indira Nagar\nAliganj"])])
    assert admin.post("/api/admin/cities", json=new, headers=X).json()["slug"] == "lucknow"
    assert admin.post("/api/admin/cities", json=new, headers=X).status_code == 400
    city = admin.get("/api/admin/cities/lucknow").json()["city"]
    assert city["zones"][0]["areas"] == ["Gomti Nagar", "Indira Nagar", "Aliganj"] and city["builtin"] is False
    dup = dict(new, zones=[dict(name="Z", areas=["Hazratganj", "hazratganj"])])
    assert "entered twice" in admin.put("/api/admin/cities/lucknow", json=dup, headers=X).json()["errors"][0]
    clash = dict(new, zones=[dict(name="Z", areas=["NEET Physics"])])
    assert "course page already uses" in admin.put("/api/admin/cities/lucknow", json=clash, headers=X).json()["errors"][0]
    assert admin.delete("/api/admin/cities/bangalore", headers=X).status_code == 400            # built-in: switch off instead
    assert admin.delete("/api/admin/cities/lucknow", headers=X).status_code == 200


def test_courses(admin):
    course = admin.get("/api/admin/courses/class-9-physics").json()["course"]
    assert course["area_other"] is False and len(course["practice"]) == 8
    edit = dict(name="Class 9 Physics", one="Motion, force and energy from the basics.", intro=["Para one.", "Para two."],
                plan=["Point A"], facts=[["Mode", "Live online classes"]], faqs=[["Q9?", "A9."]],
                hidden=False, city_pages=True, area_focus=True, area_other=True)
    assert admin.put("/api/admin/courses/class-9-physics", json=edit, headers=X).status_code == 200
    saved = admin.get("/api/admin/courses/class-9-physics").json()["course"]
    assert saved["area_other"] is True and saved["faqs"] == [["Q9?", "A9."]] and len(saved["practice"]) == 8
    assert admin.post("/api/admin/courses/class-9-physics/reset", headers=X).status_code == 200
    assert admin.get("/api/admin/courses/class-9-physics").json()["course"]["area_other"] is False
    new = dict(name="Class 8 Physics", label="Class 8", one="Physics basics for Class 8.", intro=["First."], board="scooter",
               city_pages=True, area_focus=True)
    assert admin.post("/api/admin/courses", json=new, headers=X).json()["key"] == "class-8-physics"
    made = admin.get("/api/admin/courses/class-8-physics").json()["course"]
    assert made["custom"] and made["area_focus"] is False and made["city_order"] == 10
    assert admin.post("/api/admin/courses", json=new, headers=X).status_code == 400
    assert admin.delete("/api/admin/courses/neet-physics", headers=X).status_code == 400
    assert admin.delete("/api/admin/courses/class-8-physics", headers=X).status_code == 200
    assert "Give the course a name." in admin.put("/api/admin/courses/neet-physics", json={}, headers=X).json()["errors"]


def test_publish(admin):
    admin.post("/api/admin/cities/pune/toggle", headers=X)
    assert admin.get("/api/admin/publish").json()["dirty"] is True
    assert admin.post("/api/admin/publish", headers=X).json()["started"] is True
    for _ in range(50):
        status = admin.get("/api/admin/publish").json()
        if status["status"] != "building":
            break
        time.sleep(0.1)
    assert status["status"] == "ok" and status["pages"] == 3470 and status["dirty"] is False
    assert admin.post("/api/admin/publish/reset-content", headers=X).status_code == 200
    assert len(admin.get("/api/public/site-data").json()["cities"]) == 14


def test_blog_posts(admin):
    data = admin.get("/api/public/site-data").json()
    assert len(data["posts"]) == 5 and all(p["published"] for p in data["posts"])          # starter posts, added once
    listing = admin.get("/api/admin/posts").json()["posts"]
    assert len(listing) == 5 and listing[0]["words"] > 400
    body = "## Why it matters\n\n" + "Kirchhoff's laws let you solve any circuit. " * 40 + "\n\n- <script>alert(1)</script>first point\n- second point"
    new = dict(title="Kirchhoff's laws, step by step", description="How to apply Kirchhoff's two laws to a circuit without sign errors.",
               body=body, course="class-12-physics", published=False, date="2026-12-10")
    assert admin.post("/api/admin/posts", json=dict(new, body="too short"), headers=X).status_code == 400
    assert admin.post("/api/admin/posts", json=dict(new, date="10/12/2026"), headers=X).status_code == 400
    assert admin.post("/api/admin/posts", json=new, headers=X).json()["slug"] == "kirchhoff-s-laws-step-by-step"
    assert admin.post("/api/admin/posts", json=new, headers=X).status_code == 400                    # same address twice
    saved = admin.get("/api/admin/posts/kirchhoff-s-laws-step-by-step").json()["post"]
    assert "<script>" not in saved["body"] and "first point" in saved["body"] and saved["excerpt"] == new["description"]
    assert len(admin.get("/api/public/site-data").json()["posts"]) == 5                               # a draft is not on the site
    assert admin.put("/api/admin/posts/kirchhoff-s-laws-step-by-step", json=dict(new, published=True, slug="kirchhoffs-laws"), headers=X).json()["slug"] == "kirchhoffs-laws"
    posts = admin.get("/api/public/site-data").json()["posts"]
    assert len(posts) == 6 and posts[0]["slug"] == "kirchhoffs-laws" and posts[0]["course"] == "class-12-physics"
    assert admin.delete("/api/admin/posts/kirchhoffs-laws", headers=X).status_code == 200
    assert admin.delete("/api/admin/posts/how-to-solve-physics-numericals", headers=X).status_code == 200
    assert admin.post("/api/admin/publish/reset-content", headers=X).status_code == 200              # does not bring a deleted post back
    assert len(admin.get("/api/admin/posts").json()["posts"]) == 4
    assert admin.get("/api/admin/dashboard").json()["posts"] == 4


def test_old_default_wording_is_refreshed(client):
    from app.db.mongo import get_db
    from app.services import seed

    db = get_db()
    old_title = seed.OLD_TEXT_DEFAULTS["home_title"][0]
    db.settings.update_one({"_id": "site"}, {"$set": {"text.home_title": old_title, "text.home_desc": "Written by the admin."}})
    assert seed.refresh_text_defaults() == 1
    text = client.get("/api/public/site-data").json()["text"]
    assert text["home_title"] == seed.load("settings")["text"]["home_title"] != old_title
    assert len(text["home_title"].replace("{brand}", "PhysicsTeach").replace("{teacher}", "SR Sir")) <= 60
    assert text["home_desc"] == "Written by the admin."
    assert seed.refresh_text_defaults() == 0
