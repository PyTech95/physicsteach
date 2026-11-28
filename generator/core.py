"""Shared helpers: links, page registry, layout and reusable blocks."""
import os, re, json, html, hashlib, datetime
from urllib.parse import quote

from config import SITE, TEXT, NOINDEX_TIERS
from data_courses import BOARDS, FIGS, STEPS

HERE = os.path.dirname(os.path.abspath(__file__))
CTX = {"preview": False, "cur": "/", "pset": None, "ver": ""}
PAGES = {}                                   # path -> page dict, in creation order
TODAY = datetime.date.today().isoformat()
YEAR = datetime.date.today().year

T = SITE["teacher"]
TF = SITE["teacher_full"]
ALMA = SITE["alma"]
GY = SITE["grad_year"]
SINCE = SITE["since"]
PHONE = SITE["phone_display"]
TEL = "tel:" + SITE["phone_tel"]
WA = "https://wa.me/%s?text=%s" % (SITE["whatsapp"], quote("Hello SR Sir, I would like to book a demo class."))
DEMO = SITE["demo_label"]
ORG_ID = SITE["base"] + "/#org"
PERSON_ID = SITE["base"] + "/#sr-sir"
TOKENS = dict(brand=SITE["brand"], teacher=T, teacher_full=TF, alma=ALMA, grad_year=GY, since=SINCE,
              years=SITE["years"], students=SITE["students"], phone=PHONE, city=SITE["base_city"])
_TOKEN = re.compile(r"\{([a-z_]+)\}")


def tx(key):
    """Editable wording from config.TEXT, with {teacher}-style tokens filled in."""
    return _TOKEN.sub(lambda m: str(TOKENS.get(m.group(1), m.group(0))), TEXT[key])


# ------------------------------------------------------------------ small helpers
def esc(s):
    return html.escape(str(s), quote=True)


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower().replace("&", " and ")).strip("-")


def pick(seed, options):
    """Stable choice: the same seed always returns the same option."""
    return options[int(hashlib.md5(seed.encode()).hexdigest(), 16) % len(options)]


def tc(label):
    """Title-case a label without touching words that already carry capitals."""
    return " ".join(w if any(ch.isupper() for ch in w) or w[0].isdigit() else w.capitalize() for w in label.split())


def ttl(main, *suffixes, limit=66):
    """Page title: add each suffix only while the title stays a sensible length."""
    out = main
    for sfx in suffixes:
        if len(out) + len(sfx) > limit:
            break
        out += sfx
    return out


def nb(text):
    """Escape text and keep hyphenated names such as IIT-JEE on one line."""
    return re.sub(r"(\w+(?:-\w+)+)", r'<span class="nb">\1</span>', esc(text))


def join_and(items):
    items = list(items)
    if len(items) <= 1:
        return "".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def _rel(target):
    cur = CTX["cur"].strip("/")
    depth = 0 if not cur else cur.count("/") + 1
    return "../" * depth + target


def u(path):
    """Internal link. Fails the build if the target page does not exist."""
    if path not in PAGES:
        raise KeyError("link to a page that does not exist: %s (from %s)" % (path, CTX["cur"]))
    if not CTX["preview"]:
        return path
    if path not in CTX["pset"]:
        path = "/not-in-preview/"
    inner = path.strip("/")
    return _rel((inner + "/" if inner else "") + "index.html")


def asset(p):
    if CTX["preview"]:
        return _rel("assets/" + p)
    return "/assets/" + p + ("?v=" + CTX["ver"] if p.endswith((".css", ".js")) else "")


def page(path, tier, title, desc, build, crumbs=None, here="", nav=None, noindex=False):
    assert path.startswith("/") and path.endswith("/"), path
    assert path not in PAGES, "two pages share the path " + path
    PAGES[path] = dict(path=path, tier=tier, title=title, desc=desc, build=build,
                       crumbs=crumbs or [], here=here, nav=nav, noindex=noindex)


# ------------------------------------------------------------------ icons + logo
ICON_PHONE = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
              'stroke-linejoin="round" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>')
ICON_CHAT = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
             'stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20l1.2-5A8.5 8.5 0 1 1 21 11.5z"/></svg>')
LOGO = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="11" fill="#1F3D36"/>'
        '<path d="M9 37Q24 -3 39 37" fill="none" stroke="#F1EFE4" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 6.4"/>'
        '<path d="M8 38.5h32" stroke="#F1EFE4" stroke-width="3" stroke-linecap="round"/><circle cx="24" cy="17" r="5" fill="#F5D54A"/></svg>')

def ico(inner):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">%s</svg>' % inner)


ICONS = {
    "rocket": ico('<path d="M12 3c3 2.4 4.6 5.8 4.6 9.4l-2 3.1H9.4l-2-3.1C7.4 8.8 9 5.4 12 3z"/><circle cx="12" cy="9.8" r="1.7"/>'
                  '<path d="M9.4 15.5 8 20.5l4-2.3 4 2.3-1.4-5"/>'),
    "pulse": ico('<path d="M12 20.5s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 8a4.3 4.3 0 0 1 7.5 2.5c0 5.4-7.5 10-7.5 10z"/>'
                 '<path d="M7 12.5h2.6L11 10l2 4.5 1.3-2H17"/>'),
    "paper": ico('<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>'),
    "target": ico('<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1"/>'),
    "sprout": ico('<path d="M12 21v-9"/><path d="M12 12c0-3.5-2.5-6-6.5-6 0 3.500 2.500 6 6.500 6z"/><path d="M12 14c0-3 2.2-5 6-5 0 3-2.200 5-6 5z"/>'),
    "gear": ico('<circle cx="12" cy="12" r="3.2"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.600 18.400l2.100-2.100M16.300 7.700l2.100-2.100"/>'),
    "video": ico('<rect x="3" y="6" width="12.5" height="12" rx="2.5"/><path d="M15.5 10.5 21 7.500v9l-5.500-3z"/>'),
    "list": ico('<path d="M4 6.5 5.500 8 8 5M4 12.500 5.500 14 8 11M4 18.500 5.500 20 8 17M11.500 6.500H20M11.500 12.500H20M11.500 18.500H20"/>'),
    "chat": ico('<path d="M21 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20l1.2-5A8.5 8.5 0 1 1 21 11.5z"/>'),
    "chart": ico('<path d="M4 20V4M4 20h16"/><path d="M8.500 16v-4M12.500 16V8M16.500 16v-6"/>'),
    "cap": ico('<path d="M2.5 9.5 12 5l9.500 4.500L12 14z"/><path d="M6.500 11.500V16c1.500 1.500 3.500 2.200 5.500 2.200s4-.7 5.500-2.200v-4.500M21.500 9.500V15"/>'),
    "clock": ico('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.500V12l3 2"/>'),
    "atom": ico('<circle cx="12" cy="12" r="1.4"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8"/>'
                '<ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(60 12 12)"/>'
                '<ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(120 12 12)"/>'),
    "home": ico('<path d="M4 11 12 4l8 7v9h-5.500v-5.500h-5V20H4z"/>'),
}
for _k in ICONS:      # tidy decimals typed long-hand above
    ICONS[_k] = re.sub(r"(\d)\.(\d)00\b", r"\1.\2", ICONS[_k])


def course_icon(name):
    for n in ("9", "10", "11", "12"):
        if name.startswith("Class %s " % n):
            return n, "sky"
    for pre, icon, tone in (("IIT-JEE", "atom", "sun"), ("NEET", "pulse", "rose"), ("Board", "paper", "mint"),
                            ("Foundation", "sprout", "mint"), ("B.Tech", "gear", "sky"), ("Olympiad", "rocket", "sky")):
        if name.startswith(pre):
            return ICONS[icon], tone
    return ICONS["target"], "sun"


NAV = [("Online Classes", "/online-physics-classes/"), ("Courses", "/courses/"), ("Notes", "/physics-notes/"), ("Cities", "/physics-teacher-near-me/"),
       ("Videos", "/videos/"), ("About SR Sir", "/about-sr-sir/"), ("Contact", "/contact/")]


# ------------------------------------------------------------------ structured data
def org_schema():
    addr = {"@type": "PostalAddress", "addressLocality": SITE["base_city"], "addressRegion": "Bihar", "addressCountry": "IN"}
    if SITE["show_address"]:
        addr["streetAddress"] = ", ".join(SITE["address_lines"][:1])
    return [
        {"@type": "EducationalOrganization", "@id": ORG_ID, "name": SITE["brand"], "url": SITE["base"] + "/",
         "logo": SITE["base"] + "/assets/img/icon-512.png", "image": SITE["base"] + "/assets/img/og.png",
         "description": "Live online physics classes with %s (%s) for Classes 9 to 12, IIT-JEE and NEET." % (T, TF),
         "telephone": SITE["phone_tel"], "email": SITE["email"], "address": addr,
         "areaServed": {"@type": "Country", "name": "India"}, "sameAs": [SITE["youtube"]],
         "founder": {"@id": PERSON_ID}},
        {"@type": "Person", "@id": PERSON_ID, "name": TF, "alternateName": T, "jobTitle": "Physics teacher",
         "alumniOf": {"@type": "CollegeOrUniversity", "name": ALMA}, "knowsAbout": ["Physics", "IIT-JEE physics", "NEET physics"],
         "worksFor": {"@id": ORG_ID}, "sameAs": [SITE["youtube"]]},
        {"@type": "WebSite", "@id": SITE["base"] + "/#site", "url": SITE["base"] + "/", "name": SITE["brand"],
         "publisher": {"@id": ORG_ID}, "inLanguage": "en-IN"},
    ]


def crumb_schema(crumbs, here_name, here_path):
    items = crumbs + [(here_name, here_path)]
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE["base"] + p} for i, (n, p) in enumerate(items)]}


def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def service_schema(name, desc, path, place):
    return {"@type": "Service", "name": name, "description": desc, "serviceType": "Online physics classes",
            "url": SITE["base"] + path, "provider": {"@id": ORG_ID},
            "areaServed": {"@type": "Place", "name": place},
            "availableChannel": {"@type": "ServiceChannel", "name": "Live online class",
                                 "servicePhone": {"@type": "ContactPoint", "telephone": SITE["phone_tel"]}}}


def course_schema(name, desc, path):
    return {"@type": "Course", "name": name, "description": desc, "url": SITE["base"] + path,
            "provider": {"@id": ORG_ID},
            "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "instructor": {"@id": PERSON_ID}}}


# ------------------------------------------------------------------ blocks
def crumbs_html(crumbs, here):
    if not crumbs:
        return ""
    lis = "".join('<li><a href="%s">%s</a></li>' % (u(p), esc(n)) for n, p in crumbs)
    return '<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>%s<li aria-current="page">%s</li></ol></nav>' % (lis, esc(here))


def guide_img(alt=""):
    """The teacher at the board: SR Sir's cut-out photo if one is set, otherwise the illustration."""
    if SITE.get("hero_photo"):
        return '<img class="guide" src="%s" alt="%s" width="400" height="940">' % (
            asset(SITE["hero_photo"]), esc(alt or "%s at the blackboard" % T))
    return '<img class="guide" src="%s" alt="%s" width="200" height="470">' % (asset("img/teacher.svg"), esc(alt))


def board(bid, caption="One problem, worked step by step. Every class runs this way.", guide_alt=""):
    b = BOARDS[bid]
    work = "".join('<li class="w" style="--i:%d">%s</li>' % (i + 2, esc(l)) for i, l in enumerate(b["lines"]))
    return ('<figure class="board board--guide"><div class="board__set"><div class="board__face">'
            '<p class="board__q w" style="--i:0"><b>Q.</b> %s</p>%s'
            '<ol class="board__work">%s</ol>'
            '<p class="board__ans w" style="--i:%d">%s</p></div>'
            '<div class="board__ledge"></div>%s</div><figcaption>%s</figcaption></figure>'
            % (esc(b["q"]), FIGS[bid], work, len(b["lines"]) + 2, esc(b["ans"]), guide_img(guide_alt), esc(caption)))


def cta_buttons():
    return ('<div class="btns"><a class="btn btn--go" href="#book">%s</a>'
            '<a class="btn btn--line" href="%s" rel="noopener">%sWhatsApp SR Sir</a></div>' % (esc(DEMO), WA, ICON_CHAT))


def facts_dl():
    return ('<ul class="chips"><li><a href="%s">%sLive online classes</a></li><li>%s%s, %s</li><li>%sTeaching since %s</li></ul>'
            % (u("/online-physics-classes/"), ICONS["video"], ICONS["cap"], ALMA, GY, ICONS["clock"], SINCE))


def hero(h1, lede, bid=None, facts=False, buttons=True, caption=None, guide_alt=""):
    """Dark band at the top of every page. The breadcrumb is dropped in by layout()."""
    txt = '<div class="hero__txt"><h1>%s</h1><p class="lede">%s</p>%s%s</div>' % (
        nb(h1), esc(lede), cta_buttons() if buttons else "", facts_dl() if facts else "")
    if bid:
        art = board(bid, caption, guide_alt) if caption else board(bid, guide_alt=guide_alt)
        return '<div class="band"><!--crumbs--><div class="wrap hero">%s%s</div></div>' % (txt, art)
    return '<div class="band"><!--crumbs--><div class="wrap hero hero--plain">%s</div></div>' % txt


def sec(inner, cls="", sid=""):
    return '<section class="sec%s"%s><div class="wrap">%s</div></section>' % (
        " " + cls if cls else "", ' id="%s"' % sid if sid else "", inner)


def steps_html(row=True):
    lis = "".join("<li><h3>%s</h3><p>%s</p></li>" % (esc(a), esc(b)) for a, b in STEPS)
    return '<ol class="steps%s">%s</ol>' % (" steps--row" if row else "", lis)


def ticks(items):
    return '<ul class="ticks">%s</ul>' % "".join("<li>%s</li>" % esc(i) for i in items)


def links(items):
    """items: (text, path)"""
    return '<ul class="links">%s</ul>' % "".join('<li><a href="%s">%s</a></li>' % (u(p), esc(t)) for t, p in items)


def course_rows(items):
    """items: (name, what, path) -> a grid of course cards"""
    out = []
    for n, w, p in items:
        ic, tone = course_icon(n)
        out.append('<li><a class="card card--%s" href="%s"><span class="card__ico">%s</span><h3>%s</h3><p>%s</p>'
                   '<span class="card__go">See course</span></a></li>' % (tone, u(p), ic, esc(n), esc(w)))
    return '<ul class="cards">%s</ul>' % "".join(out)


def kv(rows, note=""):
    body = "".join("<tr><th scope=\"row\">%s</th><td>%s</td></tr>" % (esc(k), esc(v)) for k, v in rows)
    return '<table class="kv"><tbody>%s</tbody></table>%s' % (body, '<p class="fine">%s</p>' % esc(note) if note else "")


def faq_html(faqs):
    return '<div class="faq">%s</div>' % "".join(
        "<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in faqs)


COURSE_OPTIONS = ["Class 9", "Class 10", "Class 11", "Class 12", "IIT-JEE", "NEET", "Olympiad", "Class 12 board exam",
                  "Foundation (Classes 8 to 10)", "B.Tech", "Other"]


def demo_box(area="", course="", heading=None, sub=None):
    heading = heading or DEMO
    sub = sub or tx("demo_sub")
    api = SITE.get("lead_api", "")
    if api:
        trap = ('<div class="hp" aria-hidden="true"><label for="f-web">Leave this box empty</label>'
                '<input id="f-web" name="website" tabindex="-1" autocomplete="off"></div>')
        fine = ("Your details are sent to %s's team so they can call you back, and the button opens WhatsApp with "
                "them filled in." % T)
    else:
        trap, fine = "", "The button opens WhatsApp with these details filled in. Nothing is stored on this website."
    opts = list(COURSE_OPTIONS)
    if course and course not in opts:
        opts.insert(0, course)
    options = "".join('<option%s>%s</option>' % (" selected" if o == course else "", esc(o)) for o in opts)
    if not course:
        options = '<option value="" selected>Choose one</option>' + options
    return sec(
        '<div class="book"><div class="book__main"><h2>%s</h2><p>%s</p>'
        '<form class="lead" id="demo-form" data-wa="%s" data-phone="%s"%s novalidate>%s'
        '<div><label for="f-name">Student or parent name</label><input id="f-name" name="name" autocomplete="name" required></div>'
        '<div><label for="f-phone">Phone number</label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required></div>'
        '<div><label for="f-course">Class or course</label><select id="f-course" name="course">%s</select></div>'
        '<div><label for="f-area">Area and city</label><input id="f-area" name="area" value="%s" autocomplete="address-level2"></div>'
        '<div class="full btns"><button class="btn btn--go" type="submit">Send on WhatsApp</button>'
        '<a class="btn btn--line" href="%s">%sCall %s</a></div>'
        '<p class="full fine">%s</p>'
        '<p class="full form-msg" id="demo-msg" role="status" aria-live="polite"></p></form></div>'
        '<aside class="book__side"><img src="%s" alt="" width="88" height="88" loading="lazy">'
        '<h3>What happens in a demo class</h3><ol><li>You join from home on a phone or laptop.</li>'
        '<li>%s teaches one topic at the student\'s level.</li><li>The student asks doubts.</li>'
        '<li>You decide afterwards.</li></ol></aside></div>'
        % (esc(heading), esc(sub), SITE["whatsapp"], esc(PHONE), ' data-api="%s"' % esc(api) if api else "", trap,
           options, esc(area), TEL, ICON_PHONE, esc(PHONE), esc(fine), asset("img/avatar-student.svg"), esc(T)),
        sid="book")


# ------------------------------------------------------------------ page shell
FOOT_COURSES = [("Class 11 Physics", "/courses/class-11-physics/"), ("Class 12 Physics", "/courses/class-12-physics/"),
                ("IIT-JEE Physics", "/courses/iit-jee-physics/"), ("NEET Physics", "/courses/neet-physics/"),
                ("Board Exam Physics", "/courses/board-exam-physics/"), ("All courses", "/courses/")]
FOOT_CITIES = [("Physics teacher in Bangalore", "/physics-teacher-in-bangalore/"),
               ("Physics teacher in Pune", "/physics-teacher-in-pune/"),
               ("Physics teacher in Mumbai", "/physics-teacher-in-mumbai/"),
               ("Physics teacher in Delhi", "/physics-teacher-in-delhi/"),
               ("All cities", "/physics-teacher-near-me/")]
FOOT_MORE = [("Online classes", "/online-physics-classes/"), ("Chapter notes", "/physics-notes/"), ("Videos", "/videos/"), ("About SR Sir", "/about-sr-sir/"),
             ("Questions and answers", "/faq/"), ("Contact", "/contact/"), ("Privacy", "/privacy/"),
             ("Terms", "/terms/"), ("Sitemap", "/sitemap/")]


def footer_html():
    def col(title, items):
        return "<div><h2>%s</h2><ul>%s</ul></div>" % (
            title, "".join('<li><a href="%s">%s</a></li>' % (u(p), esc(n)) for n, p in items if p in PAGES))
    return ('<footer class="foot"><div class="wrap"><div class="foot__grid">'
            '<div class="foot__brand"><b>%s</b><p>Live online physics classes with %s (%s), %s.</p>'
            '<p><a href="%s">%s</a><br><a href="mailto:%s">%s</a></p>'
            "<p>Based in %s, Bihar. Classes are online, across India.</p></div>%s%s%s</div>"
            '<div class="foot__base"><span>© %d %s</span><span>Exam patterns change. Check the official bulletin before you rely on any figure here.</span></div>'
            "</div></footer>") % (
        esc(SITE["brand"]), esc(T), esc(TF), esc(ALMA), TEL, esc(PHONE), esc(SITE["email"]), esc(SITE["email"]),
        esc(SITE["base_city"]), col("Courses", FOOT_COURSES), col("Cities", FOOT_CITIES), col("More", FOOT_MORE),
        YEAR, esc(SITE["brand"]))


def _nav_current(p):
    return p.get("nav")


def layout(p, main, schema):
    cur = _nav_current(p)
    nav_items = "".join('<li><a href="%s"%s>%s</a></li>' % (u(path), ' aria-current="page"' if path == cur else "", esc(name))
                        for name, path in NAV)
    canonical = SITE["base"] + p["path"]
    noindex = p["noindex"] or p["tier"] in NOINDEX_TIERS
    robots = "noindex,follow" if noindex else "index,follow,max-image-preview:large"
    graph = json.dumps({"@context": "https://schema.org", "@graph": schema}, ensure_ascii=False, separators=(",", ":"))
    extra = ""
    if SITE["gsc_verification"]:
        extra += '<meta name="google-site-verification" content="%s">\n' % esc(SITE["gsc_verification"])
    if SITE["ga4_id"] and not CTX["preview"]:
        extra += ('<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>\n'
                  "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
                  "gtag('js',new Date());gtag('config','%s');</script>\n" % (SITE["ga4_id"], SITE["ga4_id"]))
    return ('<!DOCTYPE html>\n<html lang="en-IN">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            "<title>%(title)s</title>\n"
            '<meta name="description" content="%(desc)s">\n'
            '<link rel="canonical" href="%(canonical)s">\n'
            '<meta name="robots" content="%(robots)s">\n'
            '<meta property="og:type" content="website">\n<meta property="og:site_name" content="%(brand)s">\n'
            '<meta property="og:title" content="%(title)s">\n<meta property="og:description" content="%(desc)s">\n'
            '<meta property="og:url" content="%(canonical)s">\n<meta property="og:image" content="%(base)s/assets/img/og.png">\n'
            '<meta property="og:locale" content="en_IN">\n<meta name="twitter:card" content="summary_large_image">\n'
            '<meta name="theme-color" content="#1F3D36">\n'
            '<link rel="preload" href="%(f1)s" as="font" type="font/woff2" crossorigin>\n'
            '<link rel="preload" href="%(f2)s" as="font" type="font/woff2" crossorigin>\n'
            '<link rel="stylesheet" href="%(css)s">\n'
            '<link rel="icon" href="%(ico)s" type="image/svg+xml">\n<link rel="apple-touch-icon" href="%(touch)s">\n'
            "%(extra)s"
            '<script type="application/ld+json">%(graph)s</script>\n</head>\n<body>\n'
            '<a class="skip" href="#main">Skip to content</a>\n'
            '<div class="topbar"><div class="wrap"><span>%(topbar)s</span>'
            '<span class="topbar__r"><a href="%(tel)s">%(phone)s</a><a href="%(yt)s" rel="noopener">YouTube channel</a></span></div></div>\n'
            '<header class="hdr"><div class="wrap hdr__in">'
            '<a class="logo" href="%(home)s" aria-label="%(brand)s home">%(logo)s<span><b>%(brand)s</b><span>with %(t)s</span></span></a>'
            '<nav class="nav" aria-label="Main"><ul>%(nav)s</ul></nav>'
            '<div class="hdr__act"><a class="btn btn--go hdr__cta" href="%(book)s">%(demo)s</a>'
            '<button class="menu-btn" type="button" aria-expanded="false" aria-controls="drawer"><i></i>Menu</button></div></div>'
            '<div class="drawer" id="drawer"><nav class="wrap" aria-label="Menu"><ul>%(nav)s</ul></nav></div></header>\n'
            '<main id="main">\n%(main)s\n</main>\n%(footer)s\n'
            '<div class="bar"><a class="btn btn--line" href="%(tel)s">%(iphone)sCall</a>'
            '<a class="btn btn--go" href="%(wa)s" rel="noopener">%(ichat)sWhatsApp</a></div>\n'
            '<script src="%(js)s" defer></script>\n</body>\n</html>\n') % dict(
        title=esc(p["title"]), desc=esc(p["desc"]), canonical=canonical, robots=robots, brand=esc(SITE["brand"]),
        base=SITE["base"], f1=asset("fonts/gabarito.woff2"), f2=asset("fonts/hind-400.woff2"), css=asset("css/site.css"),
        ico=asset("img/favicon.svg"), touch=asset("img/apple-touch-icon.png"), extra=extra, graph=graph,
        home=u("/"), book="#book" if 'id="book"' in main else u("/contact/") + "#book", logo=LOGO, t=esc(T), nav=nav_items, demo=esc(DEMO),
        main=main.replace("<!--crumbs-->", crumbs_html(p["crumbs"], p.get("here", "")), 1), footer=footer_html(),
        alma=esc(ALMA), since=SINCE, phone=esc(PHONE), yt=SITE["youtube"], topbar=esc(tx("topbar")),
        tel=TEL, wa=WA, iphone=ICON_PHONE, ichat=ICON_CHAT, js=asset("js/app.js"))
