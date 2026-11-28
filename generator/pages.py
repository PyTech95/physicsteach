"""Every page on the site is registered here. build.py renders them."""
import core
from core import (tx, ttl, SITE, PAGES, T, TF, ALMA, GY, SINCE, PHONE, TEL, WA, DEMO, ORG_ID, PERSON_ID, ICON_PHONE, ICON_CHAT,
                  esc, slugify, pick, tc, join_and, u, page, hero, board, sec, steps_html, ticks, links, course_rows,
                  kv, faq_html, demo_box, cta_buttons, org_schema, crumb_schema, faq_schema, service_schema,
                  course_schema)
from config import FOCUS_CITY_COURSES, OTHER_CITY_COURSES, CITY_LEVEL_COURSES
from data_cities import CITIES, FOCUS_ORDER
from itertools import combinations
from data_courses import COURSES, COURSE_ORDER, BOARDS, GENERAL_FAQS, PRACTICE, TIPS, MORE_FAQS
from data_chapters import CHAPTERS, CLASS_BLURB

BRAND = SITE["brand"]
BASE_CITY = SITE["base_city"]
CITY = {c["slug"]: c for c in CITIES}
CH_BY_CLASS = {cls: [c for c in CHAPTERS if c["cls"] == cls] for cls in (9, 10, 11, 12)}
BOARD_IDS = list(BOARDS)
HOME = [("Home", "/")]
N_CITIES = len(CITIES)
FIRST_CITIES = ", ".join(c["name"] for c in CITIES[:4]) + (" and %d more" % (N_CITIES - 4) if N_CITIES > 4 else "")
core.FOOT_CITIES[:] = [("Physics teacher in " + c["name"], "/physics-teacher-in-%s/" % c["slug"]) for c in CITIES[:4]] + [
    ("All cities", "/physics-teacher-near-me/")]


# ------------------------------------------------------------------ naming + paths
def c_name(cs, city=None):
    if cs == "state-cet" and city:
        return city["cet"]["name"] + " Physics"
    return COURSES[cs]["name"]


def c_label(cs, city=None):
    """Label that reads well before 'physics teacher in ...'."""
    if cs == "state-cet":
        return city["cet"]["name"] if city else "State entrance"
    return {"board-exam-physics": "Class 12 board exam", "foundation-physics": "Foundation"}.get(cs, COURSES[cs]["label"])


def c_kw(cs, city=None):
    """Same label for use mid-sentence."""
    lab = c_label(cs, city)
    return {"Foundation": "foundation", "State entrance": "state entrance"}.get(lab, lab)


def c_slug(cs, city=None):
    if cs == "state-cet":
        return city["cet"]["slug"] if city else "state-entrance-physics"
    return cs


def c_classes(cs, city=None):
    if cs == "state-cet" and city:
        return city["cet"]["classes"]
    return COURSES[cs]["classes"]


def c_one(cs, city=None):
    if cs == "state-cet" and city:
        return city["cet"]["one"]
    return COURSES[cs]["one"]


def city_path(c): return "/physics-teacher-in-%s/" % c["slug"]
def online_city_path(c): return "/online-physics-classes-in-%s/" % c["slug"]
def area_path(c, a): return city_path(c) + slugify(a) + "/"
def cc_path(c, cs): return city_path(c) + c_slug(cs, c) + "/"
def ac_path(c, a, cs): return area_path(c, a) + c_slug(cs, c) + "/"
def course_path(cs): return "/courses/%s/" % c_slug(cs)
def notes_class_path(cls): return "/physics-notes/class-%d/" % cls
def chapter_path(ch): return "/physics-notes/class-%d/%s/" % (ch["cls"], ch["slug"])
def area_courses(c): return FOCUS_CITY_COURSES if c["focus"] else OTHER_CITY_COURSES
def city_full(c): return c["name"] + (" (%s)" % c["aka"] if c["aka"] else "")


# ------------------------------------------------------------------ shared copy
FEES_FAQ = ("What are the fees?",
            tx("fees_answer"))


def demo_faq(where=""):
    q = "How do students in %s book a demo class?" % where if where else "How do I book a demo class?"
    return (q, "Call or WhatsApp %s, or fill in the short form on this page. Mention the student's class and target "
               "exam so the demo is pitched at the right level." % PHONE)


def home_tuition_faq(place, k=0):
    q = "Does %s take home tuition in %s?" % (T, place)
    return (q, [
        "No. %s teaches from %s and every class is live online, so there is no home visit and no centre in %s. "
        "Students join from home on a phone, tablet or laptop and ask doubts during the class." % (T, BASE_CITY, place),
        "No home visits. %s is based in %s and teaches every class live online, so students in %s join from their own "
        "room on a phone, tablet or laptop and ask doubts as the class goes on." % (T, BASE_CITY, place)][k % 2])


def best_faq(place, kw="", k=0):
    q = "Who is the best %sphysics teacher in %s?" % (kw + " " if kw else "", place)
    return (q, [
        "There is no honest single answer, because it depends on how the student learns. What you can check is a "
        "teacher's own grounding in physics, how long they have taught, and whether your child follows the "
        "explanation. %s studied at %s and has taught physics since %s. Book a demo class and judge the teaching "
        "yourself." % (T, ALMA, SINCE),
        "'Best' depends on the student, so no website can settle it for you. Look at three things: how well the teacher "
        "knows physics, how many years they have taught it, and whether your child can follow them. %s is an %s "
        "graduate who has taught since %s. A demo class will tell you the rest." % (T, ALMA, SINCE),
        "Be careful with anyone who simply claims the title. A fair test is to sit through one class and see whether the "
        "explanation makes sense to your child. %s studied at %s, has taught physics since %s, and offers a demo class "
        "so you can check for yourself." % (T, ALMA, SINCE)][k % 3])


def cet_faqs(city):
    cet = city["cet"]
    n = cet["name"]
    if cet["kind"] == "board":
        return [("Can I prepare for the Tamil Nadu board exam and JEE or NEET together?",
                 "Yes. The +1 and +2 syllabus covers the same physics. Board preparation adds textbook-exact written "
                 "answers; entrance preparation adds harder problems and speed."),
                ("Why does board physics matter so much in Tamil Nadu?",
                 "Because TNEA engineering cut-offs are calculated from +2 marks, and physics is one of the three "
                 "subjects counted.")]
    return [("Can I prepare for %s and JEE Main together?" % n,
             "Yes. %s physics sits inside the syllabus that JEE Main covers. JEE Main asks harder questions; %s asks "
             "more direct ones against the clock. Students who prepare for JEE and then add timed %s practice are "
             "well covered." % (n, n, n)),
            ("Is %s physics easier than JEE Main physics?" % n,
             "The questions are more direct, but there is less time for each and the competition for good colleges "
             "is strong. Easier questions make accuracy matter more, not less.")]


def course_faqs(cs, city=None):
    if cs == "state-cet":
        return cet_faqs(city) if city else []
    return COURSES[cs]["faqs"]


def course_intro(cs, city=None):
    if cs == "state-cet" and city:
        cet = city["cet"]
        return [cet["blurb"], COURSES[cs]["intro"][-1] + " " + cet["angle"]]
    return COURSES[cs]["intro"]


def course_facts(cs, city=None):
    if cs == "state-cet" and city:
        cet = city["cet"]
        syl = "Class 11 and 12 physics" if cet["classes"] == [11, 12] else "Class 12 physics"
        return [("Exam", cet["full"]), ("Syllabus taught", syl), ("Mode", "Live online classes")], ""
    c = COURSES[cs]
    return c["facts"], c.get("facts_note", "")


def local_angle(cs, city):
    cet, b, n = city["cet"], city["boards"], city["name"]
    if cs == "iit-jee-physics":
        if cet["kind"] == "board":
            return ("JEE preparation also covers what the Tamil Nadu +2 board paper needs, which matters here because "
                    "TNEA cut-offs are built on board marks.")
        return ("Students here who prepare for JEE Main are also covered for %s, which asks more direct questions "
                "from the same syllabus." % cet["name"])
    if cs == "neet-physics":
        return ("NEET follows the NCERT syllabus whichever board a school uses, so students across %s prepare from "
                "the same material." % n)
    if cs in ("class-11-physics", "class-12-physics"):
        return ("Schools in %s follow %s. The physics is shared across them; what differs is the style of the exam "
                "paper, so mention your board at the demo." % (n, b))
    if cs in ("class-9-physics", "class-10-physics", "foundation-physics"):
        return ("Schools in %s follow %s. Mention the board when you book, since the chapter order differs between "
                "them." % (n, b))
    if cs == "olympiad-physics":
        return ("NSEP is written at an exam centre the student chooses while registering with IAPT, so students in %s sit "
                "it close to home. The preparation is the same in every city, and so are these classes." % n)
    if cs == "board-exam-physics":
        return ("Schools in %s follow %s. The Class 12 physics syllabus is largely shared across boards; the style of "
                "the question paper is what changes." % (n, b))
    if cs == "state-cet":
        return cet["angle"]
    return ("Schools in %s follow %s. Mention the student's class and board when you book, so the classes start at "
            "the right level." % (n, b))


def cet_more(city):
    """Link to the city's state-exam page, when those pages are switched on."""
    if "state-cet" not in CITY_LEVEL_COURSES:
        return ""
    return ' <a href="%s">More on %s physics in %s</a>.' % (
        u(cc_path(city, "state-cet")), esc(city["cet"]["name"]), esc(city["name"]))


def zone_sentence(zone, area):
    inp = zone.get("inp", zone["name"])
    others = [a for a in zone["areas"] if a != area]
    near = ""
    if others:
        k = zone["areas"].index(area) % len(others)
        near = join_and((others[k:] + others[:k])[:3])
    if area.lower() in zone["name"].lower():
        return "The same online classes are open to students across %s%s." % (inp, ", including " + near if near else "")
    s = "%s is in %s, %s." % (area, inp, zone["blurb"])
    if near:
        s += " The same online classes are open to students in nearby %s." % near
    return s


def syllabus_html(classes):
    out = []
    for cls in classes:
        lis = "".join('<li><a href="%s">%s</a></li>' % (u(chapter_path(c)), esc(c["name"])) for c in CH_BY_CLASS[cls])
        out.append('<h3 class="chapters-h">Class %d</h3><ol class="chapters">%s</ol>' % (cls, lis))
    return "".join(out)


def form_course(cs, city=None):
    """Value preselected in the demo form's course menu."""
    lab = c_label(cs, city)
    return {"Foundation": "Foundation (Classes 8 to 10)", "State entrance": ""}.get(lab, lab)


def paras(items):
    return "".join("<p>%s</p>" % esc(i) for i in items)


AREA_INDEX = {}
for _c in CITIES:
    for _i, _a in enumerate(a for z in _c["zones"] for a in z["areas"]):
        AREA_INDEX[(_c["slug"], _a)] = _i


def chapter_spot(cs, city, area, label):
    """A different chapter on each area's page, pulled from the notes."""
    pool = [c for cls in c_classes(cs, city) for c in CH_BY_CLASS[cls]]
    if not pool:
        return ""
    k = AREA_INDEX[(city["slug"], area)] * 3 + area_courses(city).index(cs)
    ch = pool[k % len(pool)]
    formulas = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (esc(n), f) for n, f in ch["formulas"][:3])
    return sec('<h2>A chapter from the %s course: %s</h2><div class="cols"><div class="prose"><p>%s</p>'
               '<p><b>Where students slip.</b> %s</p><p><a href="%s">Full notes on %s</a></p></div>'
               '<aside class="note" aria-label="Formulas"><h3>Formulas to know</h3><dl>%s</dl></aside></div>' % (
                   esc(label), esc(ch["name"]), esc(ch["summary"]), ch["slips"][0], u(chapter_path(ch)),
                   esc(ch["name"]), formulas))


BOARD_OPTIONS = {          # worked examples that suit each course; area pages take turns
    "class-9-physics": ["scooter", "drop"],
    "class-10-physics": ["parallel", "stretch"],
    "class-11-physics": ["projectile", "pendulum", "drop", "rolling"],
    "class-12-physics": ["capacitor", "debroglie", "stretch"],
    "iit-jee-physics": ["rolling", "projectile", "capacitor", "pendulum"],
    "neet-physics": ["stretch", "pendulum", "debroglie", "drop"],
    "board-exam-physics": ["debroglie", "capacitor"],
    "state-cet": ["capacitor", "stretch", "debroglie"],
}
TRIOS = list(combinations(range(8), 3))      # 56 different sets of three practice questions
PAIRS = list(combinations(range(6), 2))      # 15 different pairs of study tips
MIXED = [q for key in ("class-11-physics", "class-9-physics", "class-12-physics", "class-10-physics") for q in PRACTICE[key]]


def qa_html(qs):
    return '<div class="faq">%s</div>' % "".join(
        "<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in qs)


def practice_sec(cs, k, label):
    """Three practice questions; each area's page gets a different trio."""
    bank = PRACTICE[cs]
    qs = [bank[i] for i in TRIOS[(k * 11) % len(TRIOS)]]
    return sec('<h2>Three %s physics questions to try</h2><p class="sec__intro">Solve each on paper first, then open the '
               "answer.</p>%s" % (esc(label), qa_html(qs)), cls="sec--white")


def tips_for(cs, k):
    a, b = PAIRS[(k * 7) % len(PAIRS)]
    return [TIPS[cs][a], TIPS[cs][b]]


def rotate(items, k):
    if not items:
        return []
    k %= len(items)
    return items[k:] + items[:k]


ORDER_LINE = ("Every class follows the same order: the concept, worked examples, the student's own attempt, a practice "
              "set, then a test.")


# ================================================================== CORE PAGES
SIM = dict(g=10.0, k=6.4, ox=40.0, oy=262.0, angle=50, speed=24)      # keep in step with the same numbers in app.js


def sim_block():
    """Projectile demo. The default throw is drawn here so it shows even without JavaScript."""
    import math
    g, k, ox, oy, sp, th = SIM["g"], SIM["k"], SIM["ox"], SIM["oy"], float(SIM["speed"]), math.radians(SIM["angle"])
    tf = 2 * sp * math.sin(th) / g
    rng = sp * sp * math.sin(2 * th) / g
    top = (sp * math.sin(th)) ** 2 / (2 * g)
    d = "".join("%s%.1f %.1f" % ("L" if n else "M", ox + sp * math.cos(th) * tf * n / 40 * k,
                                 oy - (sp * math.sin(th) * tf * n / 40 - 0.5 * g * (tf * n / 40) ** 2) * k) for n in range(41))
    ticks_ = "".join('<path class="sim__tick" d="M%.1f %.0fv8"/>' % (ox + m * k, oy) for m in range(0, 81, 10))
    labels = "".join('<text x="%.1f" y="%.0f" text-anchor="middle">%d m</text>' % (ox + m * k, oy + 26, m) for m in (20, 40, 60, 80))
    return ('<div class="sim" id="sim"><div class="sim__view"><svg viewBox="0 0 600 300" role="img" aria-label="Path of a thrown ball">'
            '<path d="M20 %.0fH580"/>%s%s<path class="sim__path" d="%s"/><circle class="sim__ball" cx="%.1f" cy="%.0f" r="9"/></svg></div>'
            '<div class="sim__ctl"><label for="sim-a">Angle of throw <output id="sim-ao">%d°</output>'
            '<input id="sim-a" type="range" min="20" max="70" value="%d"></label>'
            '<label for="sim-u">Speed <output id="sim-uo">%d m/s</output><input id="sim-u" type="range" min="10" max="28" value="%d"></label>'
            '<dl class="sim__out"><div><dt>Range</dt><dd id="sim-r">%.1f m</dd></div><div><dt>Max height</dt><dd id="sim-h">%.1f m</dd></div>'
            '<div><dt>Time in air</dt><dd id="sim-t">%.2f s</dd></div></dl>'
            '<div class="btns"><button class="btn btn--go" type="button" id="sim-go">Throw the ball</button></div>'
            '<p class="sim__tip">Try 30° and then 60° at the same speed. The ball lands on the same spot. Class 11 explains why.</p>'
            "</div></div>" % (oy, ticks_, labels, d, ox + rng * k, oy, SIM["angle"], SIM["angle"], SIM["speed"], SIM["speed"], rng, top, tf))


def reg_home():
    def build():
        h = hero(tx("home_h1"), tx("home_lede"), "projectile", facts=True,
                 guide_alt="Illustration of a physics teacher explaining a problem at the blackboard")
        exams = ('<div class="exams"><div class="wrap"><b>Classes for</b>%s</div></div>' % "".join(
            "<span>%s</span>" % e for e in ("JEE Main", "JEE Advanced", "NEET", "Olympiad (NSEP)", "CBSE", "ISC", "State boards", "MHT-CET", "KCET", "CUET")))
        yrs = "".join(ch for ch in SITE["years"] if ch.isdigit())
        stu = "".join(ch for ch in SITE["students"] if ch.isdigit())
        stats = ('<section class="stats" aria-label="At a glance"><div class="wrap"><ul>'
                 '<li><b data-count="%s" data-suffix="+">%s</b><span>years of teaching physics</span></li>'
                 '<li><b data-count="%s" data-suffix="+">%s</b><span>students guided to IIT-JEE and NEET</span></li>'
                 '<li><b data-count="%d">%d</b><span>courses, from Class 8 to B.Tech</span></li>'
                 '<li><b data-count="%d">%d</b><span>chapters of free notes on this site</span></li></ul></div></section>'
                 % (yrs, SITE["years"], stu, SITE["students"], len(COURSE_ORDER), len(COURSE_ORDER), len(CHAPTERS), len(CHAPTERS)))
        rows = [(c_name(cs), c_one(cs), course_path(cs)) for cs in COURSE_ORDER]
        courses = sec("<h2>Choose your class</h2><p class=\"sec__intro\">Every course is taught live by %s. "
                      "Pick the class or exam you are preparing for.</p>%s" % (T, course_rows(rows)))
        from core import asset, ICONS
        online = sec('<div class="split"><img class="split__art" src="%s" alt="Illustration of a live online physics class on a laptop '
                     'and a phone, with the teacher at the board and a student asking a doubt" width="520" height="340"><div>'
                     '<span class="live">Live class</span><h2>Live online classes, wherever you live</h2><p class="sec__intro">The board, the '
                     'teacher and your doubts, on the screen you already own.</p>%s<p class="mt"><a class="btn btn--line" href="%s">How online '
                     "classes work</a></p></div></div>" % (asset("img/online-class.svg"), online_feats(4), u("/online-physics-classes/")),
                     cls="sec--sky")
        feats = [("video", "Live online classes", "Taught live by %s, with doubts taken as they come up." % T),
                 ("cap", "Full syllabus coverage", "Every chapter in order, from the basics up to exam level."),
                 ("list", "Practice sets", "A set of problems after each topic, so the method sticks."),
                 ("chat", "Mentor support", "Guidance on what to study next and how to fix weak areas."),
                 ("chart", "Progress reports", "Regular tests, with a report shared with parents."),
                 ("₹", "Affordable fees", "Call or WhatsApp for the fee for your class.")]
        fl = "".join("<li><i>%s</i><b>%s</b><span>%s</span></li>" % (ICONS.get(k, k), esc(a), esc(b)) for k, a, b in feats)
        why = sec('<div class="split"><img class="split__art" src="%s" alt="Illustration of a student with headphones attending a live online '
                  'physics class and asking a doubt" width="460" height="340" loading="lazy"><div><h2>What every student gets</h2>'
                  '<p class="sec__intro">The same six things in every course, whichever class you join.</p><ul class="feat">%s</ul></div></div>'
                  % (asset("img/student-live.svg"), fl), cls="sec--white")
        play = sec("<h2>Try a little physics</h2><p class=\"sec__intro\">Change the angle and the speed, then throw the ball. "
                   "This is the first kind of problem Class 11 mechanics asks.</p>%s" % sim_block(), cls="sec--navy")
        how = sec("<h2>How every class runs</h2><p class=\"sec__intro\">Physics is learnt by solving, so each class "
                  "moves from watching to doing.</p>%s" % steps_html())
        duo = sec('<h2>For students and for parents</h2><div class="duo">'
                  '<div class="card"><img src="%s" alt="Illustration of a student" width="88" height="88" loading="lazy"><div><h3>For students</h3>%s</div></div>'
                  '<div class="card"><img src="%s" alt="Illustration of a parent" width="88" height="88" loading="lazy"><div><h3>For parents</h3>%s</div></div></div>'
                  % (asset("img/avatar-student.svg"),
                     ticks(["Live classes where you can stop and ask", "Numericals solved step by step on the board",
                            "A practice set after every topic"]),
                     asset("img/avatar-parent.svg"),
                     ticks(["Regular tests and a progress report", "One teacher from the first class to the exam",
                            "Speak to %s directly on call or WhatsApp" % T])), cls="sec--mint")
        who = sec('<h2>Who is %s?</h2><div class="teacher">%s<div class="prose"><p>%s is the name students use for %s. '
                  "He graduated from %s in %s and started teaching physics the next year. Since then he has taught "
                  "at IIT-JEE coaching institutes in Patna and Delhi and guided %s students to selections in IIT-JEE "
                  "and NEET.</p><p>He now teaches live online from %s, so a student in Bangalore, Pune, Mumbai or "
                  'Delhi can attend the same class without travelling.</p><div class="btns"><a class="btn btn--line" href="%s">More about %s</a>'
                  '<a class="btn btn--line" href="%s" rel="noopener">His YouTube channel</a></div></div></div>'
                  % (T, teacher_pic(), T, TF, ALMA, GY, SITE["students"], BASE_CITY, u("/about-sr-sir/"), T, SITE["youtube"]),
                  cls="sec--white")
        vid = sec("<h2>Watch him teach before you decide</h2>%s" % yt_block())
        focus = []
        for slug in FOCUS_ORDER:
            c = CITY[slug]
            top = [a for z in c["zones"] for a in z["areas"][:2]][:8]
            focus.append('<div class="citycard"><h3><a href="%s">Physics teacher in %s</a></h3><p>%s</p>%s</div>' % (
                u(city_path(c)), esc(c["name"]), esc(c["online"]),
                links([(a, area_path(c, a)) for a in top] + [("All areas in " + c["name"], city_path(c))])))
        rest = [(c["name"], city_path(c)) for c in CITIES if c["slug"] not in FOCUS_ORDER]
        cities = sec("<h2>Join from any city</h2><p class=\"sec__intro\">Classes are online, so where you live does "
                     "not limit you. Each city page explains the boards and entrance exams students there prepare "
                     "for.</p><div class=\"citycards\">%s</div><h3 class=\"chapters-h\">Also in</h3>%s"
                     % ("".join(focus), links(rest + [("All %d cities" % N_CITIES, "/physics-teacher-near-me/")])), cls="sec--sky")
        sample = next(c for c in CHAPTERS if c["slug"] == "motion-in-a-plane")
        sheet = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (esc(n), f) for n, f in sample["formulas"][:3])
        notes = sec('<div class="split"><aside class="note" aria-label="Sample formula sheet"><h3>%s, Class 11</h3><dl>%s</dl></aside>'
                    "<div><h2>Free chapter notes</h2><p class=\"sec__intro\">Key topics, a formula sheet and the mistakes to avoid "
                    "for every physics chapter from Class 9 to Class 12. No sign-up.</p>%s</div></div>" % (
                        esc(sample["name"]), sheet,
                        links([("Class %d physics notes" % k, notes_class_path(k)) for k in (9, 10, 11, 12)])))
        faqs = GENERAL_FAQS[:5]
        fq = sec('<h2>Questions parents and students ask</h2>%s<p class="fine"><a href="%s">All questions and answers</a></p>'
                 % (faq_html(faqs), u("/faq/")), cls="sec--white")
        return (h + exams + stats + online + courses + why + play + how + duo + who + vid + cities + notes + fq + demo_box(),
                org_schema() + [faq_schema(faqs)])

    page("/", "core", tx("home_title"), tx("home_desc"), build)


def teacher_pic():
    from core import asset
    if SITE["photo"]:
        return '<img class="photo" src="%s" alt="%s (%s), physics teacher" width="416" height="520" loading="lazy">' % (
            asset(SITE["photo"]), esc(T), esc(TF))
    return ('<div class="portrait"><img src="%s" alt="Illustration of a physics teacher" width="200" height="470" loading="lazy"></div>'
            % asset("img/teacher.svg"))


def yt_block():
    lst = "UU" + SITE["yt_channel_id"][2:]
    from core import CTX
    if CTX["preview"]:      # previews cannot embed YouTube, so the board links out instead
        return ('<div class="yt"><div class="yt__frame"><a class="yt__play" href="%s" rel="noopener"><span></span>'
                "Watch on YouTube</a></div><div class=\"prose\"><p>%s posts physics lessons on his YouTube channel. "
                "Watch a few to see whether his way of explaining suits you. On the live site the latest classes "
                'play right here.</p><p><a class="btn btn--line" href="%s" rel="noopener">Open the YouTube channel</a></p></div></div>'
                % (SITE["youtube"], T, SITE["youtube"]))
    return ('<div class="yt"><div class="yt__frame" data-list="%s"><button class="yt__play" type="button"><span></span>'
            "Play the latest classes</button></div><div class=\"prose\"><p>%s posts physics lessons on his YouTube "
            "channel. Watch a few to see whether his way of explaining suits you. The player loads YouTube only "
            'when you press play.</p><p><a class="btn btn--line" href="%s" rel="noopener">Open the YouTube channel</a></p></div></div>'
            % (lst, T, SITE["youtube"]))


ONLINE_POINTS = [
    ("video", "Live, every class", "%s teaches each class in real time and writes every step on the board as you watch." % T),
    ("chat", "Doubts on the spot", "Ask the moment something is unclear, the way you would in a classroom."),
    ("home", "From any city", "No travel. The same class reaches Bangalore, Pune, Mumbai, Delhi and everywhere else."),
    ("list", "Practice after class", "A set of problems follows each topic, from textbook level to exam level."),
    ("chart", "Tests and reports", "Regular tests show what has stuck, and parents get a progress report."),
    ("clock", "Time saved", "The hour spent travelling to coaching goes back into study, or sleep."),
]
ONLINE_FAQS = [
    ("Are the classes live or recorded?",
     "Live. %s teaches each class in real time and takes doubts during it. His YouTube channel has free recorded "
     "lessons that you can watch separately." % T),
    ("What does a student need to join an online class?",
     "A phone, tablet or laptop with a steady internet connection, plus a notebook and a pen. Earphones help if "
     "the house is noisy."),
    ("Can physics really be learnt properly online?",
     "Yes, if the class is live and the student solves along. Physics is learnt by writing, so students work the "
     "numericals with %s instead of only watching." % T),
    ("How are doubts handled in an online class?",
     "During the class, as they come up. A doubt cleared in the same minute saves an evening of being stuck."),
    ("How do parents know what is happening?",
     "Students take regular tests and parents receive a progress report."),
]


def online_feats(n=6):
    from core import ICONS
    return '<ul class="feat">%s</ul>' % "".join(
        "<li><i>%s</i><b>%s</b><span>%s</span></li>" % (ICONS[k], esc(a), esc(b)) for k, a, b in ONLINE_POINTS[:n])


def reg_online():
    path = "/online-physics-classes/"

    def build():
        from core import asset
        lede = tx("online_lede")
        h = hero(tx("online_h1"), lede, "pendulum")
        look = sec('<div class="split"><img class="split__art" src="%s" alt="Illustration of a live online physics class on a laptop and a '
                   'phone, with the teacher at the board and a student asking a doubt" width="520" height="340"><div><span class="live">Live class</span>'
                   "<h2>What an online class looks like</h2><p class=\"sec__intro\">The board, the teacher and your doubts, on the "
                   "screen you already own.</p>%s</div></div>" % (asset("img/online-class.svg"), online_feats()), cls="sec--sky")
        week = sec("<h2>How every online class runs</h2><p class=\"sec__intro\">The order is the same each time, so students know "
                   "what to expect.</p>%s" % steps_html())
        need = sec('<div class="split split--rev"><img class="split__art" src="%s" alt="Illustration of a student with headphones attending '
                   'the class on a laptop" width="460" height="340" loading="lazy"><div><h2>What you need to join</h2>%s</div></div>' % (
                       asset("img/student-live.svg"),
                       ticks(["A phone, tablet or laptop", "A steady internet connection", "A notebook and a pen, because physics is learnt by writing",
                              "A quiet corner for the length of the class", "Earphones, if the house is noisy"])), cls="sec--white")
        rows = [(c_name(cs), c_one(cs), course_path(cs)) for cs in COURSE_ORDER]
        courses = sec("<h2>Courses taught online</h2>%s" % course_rows(rows))
        cities = sec("<h2>Online classes in your city</h2><p class=\"sec__intro\">Each city page covers the boards and entrance "
                     "exams students there prepare for.</p>%s" % links(
                         [("Online classes in " + c["name"], online_city_path(c)) for c in CITIES]), cls="sec--sky")
        faqs = ONLINE_FAQS + [FEES_FAQ, demo_faq()]
        fq = sec("<h2>Questions about online classes</h2>%s" % faq_html(faqs), cls="sec--white")
        schema = [service_schema("Live online physics classes", lede, path, "India"), crumb_schema(HOME, "Online classes", path),
                  faq_schema(faqs)]
        return h + look + week + need + courses + cities + fq + demo_box(), schema

    page(path, "core", ttl("Online Physics Classes, Live with %s for 9–12, JEE & NEET" % T, " | " + BRAND),
         "Live online physics classes with %s (%s) of %s for Classes 9 to 12, IIT-JEE and NEET. Join from any city, "
         "ask doubts in class, get regular tests. Book a demo." % (T, TF, ALMA),
         build, crumbs=HOME, here="Online classes", nav=path)


def reg_about():
    def build():
        h = hero("About %s (%s)" % (T, TF),
                 tx("about_lede"))
        body = sec('<div class="teacher">%s<div class="prose"><p>%s is the name students use for %s. He graduated '
                   "from %s in %s and began teaching physics the following year. In the %s years since, he has taught "
                   "at IIT-JEE coaching institutes in Patna and Delhi and guided %s students to selections in "
                   "IIT-JEE and NEET.</p><p>Today he teaches live online from %s. That lets students in Bangalore, "
                   "Pune, Mumbai, Delhi and other cities attend the same classes without travelling.</p>"
                   '<ol class="timeline"><li><b>%s</b> Graduates from %s</li><li><b>%s</b> Starts teaching physics</li>'
                   "<li><b>Today</b> Teaches Classes 9 to 12, IIT-JEE and NEET live online</li></ol></div></div>"
                   % (teacher_pic(), T, TF, ALMA, GY, SITE["years"], SITE["students"], BASE_CITY, GY, ALMA, SINCE))
        how = sec('<h2>How he teaches</h2><div class="prose"><p>His classes follow one order every time: the concept, '
                  "worked examples, the student's own attempt, a practice set and a test. Nothing is skipped to save "
                  "time, because a gap in Class 11 mechanics shows up again in every chapter after it.</p><p>He "
                  "writes every step of a solution on the board. Students copy the method and not just the answer, "
                  "and that habit is what carries into the exam hall.</p></div>%s" % steps_html())
        rows = [(c_name(cs), c_one(cs), course_path(cs)) for cs in COURSE_ORDER]
        what = sec("<h2>What he teaches</h2>%s" % course_rows(rows))
        vid = sec("<h2>See a class</h2>%s" % yt_block())
        schema = org_schema() + [crumb_schema(HOME, "About " + T, "/about-sr-sir/")]
        return h + body + how + what + vid + demo_box(), schema

    page("/about-sr-sir/", "core", ttl("About %s (%s), Physics Teacher from %s" % (T, TF, ALMA), " | " + BRAND),
         "%s (%s) graduated from %s in %s and has taught physics since %s, including IIT-JEE and NEET. He now "
         "teaches live online." % (T, TF, ALMA, GY, SINCE), build, crumbs=HOME, here="About " + T, nav="/about-sr-sir/")


def reg_simple_pages():
    # ---- videos
    def videos():
        h = hero("Physics classes on YouTube", "Free lessons from %s. Watch before you book a demo, or use them to revise." % T)
        return h + sec(yt_block()) + demo_box(), [crumb_schema(HOME, "Videos", "/videos/")]
    page("/videos/", "core", "Physics Video Classes by %s on YouTube | %s" % (T, BRAND),
         "Watch free physics lessons from %s (%s) on YouTube, for Class 11, Class 12, IIT-JEE and NEET." % (T, TF),
         videos, crumbs=HOME, here="Videos", nav="/videos/")

    # ---- contact
    def contact():
        h = hero("Contact %s" % T, "Call or WhatsApp to ask about classes, fees and batch timings, or to book a demo.",
                 buttons=False)
        rows = [("Phone", PHONE), ("WhatsApp", PHONE), ("Email", SITE["email"]),
                ("Based in", ", ".join(SITE["address_lines"]) if SITE["show_address"] else BASE_CITY + ", Bihar"),
                ("Classes", "Live online, for students anywhere in India")]
        btns = ('<div class="btns mt"><a class="btn btn--go" href="%s" rel="noopener">%sWhatsApp %s</a>'
                '<a class="btn btn--line" href="%s">%sCall %s</a><a class="btn btn--line" href="mailto:%s">Email</a></div>'
                % (WA, ICON_CHAT, T, TEL, ICON_PHONE, esc(PHONE), esc(SITE["email"])))
        return h + sec(kv(rows) + btns) + demo_box(), org_schema() + [crumb_schema(HOME, "Contact", "/contact/")]
    page("/contact/", "core", "Contact %s: Phone, WhatsApp and Email | %s" % (T, BRAND),
         "Call or WhatsApp %s to book a demo physics class with %s (%s) or to ask about fees and batches." % (PHONE, T, TF),
         contact, crumbs=HOME, here="Contact", nav="/contact/")

    # ---- faq
    def faq():
        h = hero("Questions and answers", "What parents and students usually ask before joining.")
        faqs = GENERAL_FAQS
        return h + sec(faq_html(faqs)) + demo_box(), [crumb_schema(HOME, "Questions and answers", "/faq/"), faq_schema(faqs)]
    page("/faq/", "core", "Questions About %s's Online Physics Classes | %s" % (T, BRAND),
         "Answers about %s's live online physics classes: who teaches, which classes and exams, fees, demo classes "
         "and progress reports." % T, faq, crumbs=HOME, here="Questions and answers")

    # ---- privacy
    def privacy():
        h = hero("Privacy", "What this website collects, and what it does not.", buttons=False)
        analytics = ("<h2>Analytics</h2><p>This site uses Google Analytics to count visits and see which pages are read. "
                     "Google sets cookies for this purpose.</p>") if SITE["ga4_id"] else (
                     "<h2>Cookies and tracking</h2><p>This website sets no cookies of its own and runs no analytics or "
                     "advertising trackers.</p>")
        form = ("When you fill in the demo form, the name, phone number, class and area you enter are saved so that "
                "%s's team can call you back. The form also opens WhatsApp on your device with the same details typed "
                "into a message." % esc(T)) if SITE.get("lead_api") else (
                "The demo form on this site does not store anything. "
                "It opens WhatsApp on your device with your details typed into a message, and nothing is sent until "
                "you press send in WhatsApp.")
        body = ('<div class="prose"><h2>What you send us</h2><p>%s If you call, message or email, we receive your name, phone number and '
                "whatever you choose to tell us.</p><h2>How it is used</h2><p>Only to reply to you and to arrange "
                "classes. It is not sold or passed to anyone for marketing.</p>%s<h2>YouTube</h2><p>Video players on "
                "this site load from YouTube only when you press play. From that point YouTube's own privacy policy "
                'applies.</p><h2>Questions</h2><p>Call %s or write to <a href="mailto:%s">%s</a>.</p></div>'
                % (form, analytics, esc(PHONE), esc(SITE["email"]), esc(SITE["email"])))
        return h + sec(body), [crumb_schema(HOME, "Privacy", "/privacy/")]
    page("/privacy/", "core", "Privacy | %s" % BRAND,
         "What the %s website collects and how the details you send are used." % BRAND, privacy,
         crumbs=HOME, here="Privacy")

    # ---- terms
    def terms():
        h = hero("Terms of use", "The short version: this site describes %s's classes and offers free notes." % T,
                 buttons=False)
        body = ('<div class="prose"><h2>Classes</h2><p>Course details on this site are a general description. Fees, '
                "batch timings and the exact plan for a student are confirmed directly with %s before joining.</p>"
                "<h2>Notes and formulas</h2><p>The chapter notes are free study aids. They are checked with care, "
                "but always confirm formulas and syllabus details against your textbook.</p><h2>Exam information</h2>"
                "<p>Exam patterns, marks and syllabi are changed by the boards and testing agencies from time to "
                "time. Check the official bulletin before relying on any figure given here.</p><h2>Content</h2>"
                "<p>Text and diagrams on this site belong to %s. You may share links freely; please do not republish "
                'the pages.</p><h2>Contact</h2><p>Call %s or write to <a href="mailto:%s">%s</a>.</p></div>'
                % (T, BRAND, esc(PHONE), esc(SITE["email"]), esc(SITE["email"])))
        return h + sec(body), [crumb_schema(HOME, "Terms", "/terms/")]
    page("/terms/", "core", "Terms of Use | %s" % BRAND, "Terms for using the %s website and its free physics notes." % BRAND,
         terms, crumbs=HOME, here="Terms")

    # ---- html sitemap
    def sitemap():
        h = hero("Sitemap", "Every main section of the site. Each city page lists its own areas.", buttons=False)
        core = [("Home", "/"), ("Online classes", "/online-physics-classes/"), ("About " + T, "/about-sr-sir/"), ("Videos", "/videos/"), ("Questions and answers", "/faq/"),
                ("Contact", "/contact/"), ("Privacy", "/privacy/"), ("Terms", "/terms/")]
        body = ("<h2>Main pages</h2>%s<h2 class=\"chapters-h\">Courses</h2>%s<h2 class=\"chapters-h\">Chapter notes</h2>%s"
                "<h2 class=\"chapters-h\">Cities</h2>%s" % (
                    links(core),
                    links([("All courses", "/courses/")] + [(c_name(cs), course_path(cs)) for cs in COURSE_ORDER]),
                    links([("All notes", "/physics-notes/")] + [("Class %d notes" % k, notes_class_path(k)) for k in (9, 10, 11, 12)]),
                    links([("All cities", "/physics-teacher-near-me/")] + [("Physics teacher in " + c["name"], city_path(c)) for c in CITIES]
                          + [("Online classes in " + c["name"], online_city_path(c)) for c in CITIES])))
        return h + sec(body), [crumb_schema(HOME, "Sitemap", "/sitemap/")]
    page("/sitemap/", "core", "Sitemap | %s" % BRAND, "All main sections of %s: courses, chapter notes and city pages." % BRAND,
         sitemap, crumbs=HOME, here="Sitemap")


# ================================================================== COURSES
def reg_courses():
    def hub():
        count = {10: "Ten", 11: "Eleven", 12: "Twelve"}.get(len(COURSE_ORDER), str(len(COURSE_ORDER)))
        h = hero("Physics courses", "%s courses, one teacher. Pick the class or exam you are preparing for." % count)
        rows = [(c_name(cs), c_one(cs), course_path(cs)) for cs in COURSE_ORDER]
        return h + sec(course_rows(rows)) + sec("<h2>How every class runs</h2>%s" % steps_html()) + demo_box(), [
            crumb_schema(HOME, "Courses", "/courses/")]
    page("/courses/", "course", "Physics Courses: Classes 9–12, IIT-JEE, NEET, Boards | %s" % BRAND,
         "Live online physics courses with %s: Class 9, 10, 11, 12, IIT-JEE, NEET, Olympiad, board exams, state entrance "
         "exams, foundation and B.Tech." % T, hub, crumbs=HOME, here="Courses", nav="/courses/")

    crumbs = HOME + [("Courses", "/courses/")]
    for cs in COURSE_ORDER:
        def build(cs=cs):
            c = COURSES[cs]
            name = c_name(cs)
            h = hero("%s, live online with %s" % (name, T), c["one"], c["board"])
            parts = [h]
            cover = "<h2>What the course covers</h2><div class=\"cols\"><div class=\"prose\">%s</div>%s</div>" % (
                paras(c["intro"]), ticks(c["plan"] + ["Regular tests, with a progress report shared with parents"]) if c["plan"] else "")
            parts.append(sec(cover))
            if cs == "state-cet" and cs in CITY_LEVEL_COURSES:
                seen, blocks = [], []
                for city in CITIES:
                    cet = city["cet"]
                    if cet["slug"] in seen:
                        continue
                    seen.append(cet["slug"])
                    where = [(x["name"], cc_path(x, cs)) for x in CITIES if x["cet"]["slug"] == cet["slug"]]
                    blocks.append('<div class="zone"><h3>%s physics</h3><p>%s</p>%s</div>' % (esc(cet["name"]), esc(cet["blurb"]), links(where)))
                parts.append(sec("<h2>Exams covered, city by city</h2>%s" % "".join(blocks)))
            if c["classes"] and cs != "state-cet":
                parts.append(sec("<h2>Syllabus</h2><p class=\"sec__intro\">Each chapter links to free notes with the "
                                 "key topics and formulas.</p>%s" % syllabus_html(c["classes"])))
            facts, note = course_facts(cs)
            if facts:
                parts.append(sec("<h2>At a glance</h2>%s" % kv(facts, note)))
            parts.append(sec("<h2>How every class runs</h2>%s" % steps_html()))
            if cs in CITY_LEVEL_COURSES and cs != "state-cet":
                parts.append(sec("<h2>%s in your city</h2><p class=\"sec__intro\">Classes are online. These pages add "
                                 "the boards and exams that matter where you live.</p>%s" % (
                                     esc(name), links([(x["name"], cc_path(x, cs)) for x in CITIES]))))
            faqs = c["faqs"] + [FEES_FAQ, demo_faq()]
            parts.append(sec("<h2>Questions about this course</h2>%s" % faq_html(faqs)))
            parts.append(demo_box(course=form_course(cs)))
            schema = [course_schema(name, c["one"], course_path(cs)), crumb_schema(crumbs, name, course_path(cs)), faq_schema(faqs)]
            return "".join(parts), schema
        name = c_name(cs)
        page(course_path(cs), "course", ttl("%s Online Classes with %s" % (name, T), " | " + BRAND),
             "%s Live online with %s (%s)." % (COURSES[cs]["one"], T, TF),
             build, crumbs=crumbs, here=name, nav="/courses/")


# ================================================================== NOTES
def reg_notes():
    def hub():
        h = hero("Physics chapter notes, Classes 9 to 12",
                 "Key topics, formulas and the mistakes to avoid for all %d chapters. Free to read." % len(CHAPTERS))
        blocks = []
        for cls in (9, 10, 11, 12):
            lis = "".join('<li><a href="%s">%s</a></li>' % (u(chapter_path(c)), esc(c["name"])) for c in CH_BY_CLASS[cls])
            blocks.append(sec('<h2><a href="%s">Class %d physics notes</a></h2><p class="sec__intro">%s</p><ol class="chapters">%s</ol>'
                              % (u(notes_class_path(cls)), cls, esc(CLASS_BLURB[cls]), lis)))
        return h + "".join(blocks) + demo_box(heading="Stuck on a chapter?", sub="Book a demo class and bring your doubts. %s will work through them on the board." % T), [
            crumb_schema(HOME, "Chapter notes", "/physics-notes/")]
    page("/physics-notes/", "notes", ttl("Physics Notes for Class 9, 10, 11 and 12: Formulas and Key Topics", " | " + BRAND),
         "Free physics chapter notes for Classes 9 to 12: key topics, formula sheets and common mistakes for every "
         "NCERT chapter, from %s." % T, hub, crumbs=HOME, here="Chapter notes", nav="/physics-notes/")

    ncr = HOME + [("Chapter notes", "/physics-notes/")]
    for cls in (9, 10, 11, 12):
        def build(cls=cls):
            h = hero("Class %d physics notes" % cls, CLASS_BLURB[cls])
            rows = "".join('<li><a href="%s"><span class="tt__name">%s</span><span class="tt__what">%s</span>'
                           '<span class="tt__go">Read notes</span></a></li>' % (
                               u(chapter_path(c)), esc(c["name"]), esc(c["summary"].split(". ")[0].rstrip(".") + "."))
                           for c in CH_BY_CLASS[cls])
            course = "class-%d-physics" % cls
            more = sec('<h2>Want this taught, not just listed?</h2><p class="sec__intro">%s</p><p><a class="btn btn--line" href="%s">See the Class %d physics course</a></p>'
                       % (esc(COURSES[course]["one"]), u(course_path(course)), cls))
            return h + sec('<ul class="tt">%s</ul>' % rows) + more + demo_box(course="Class %d" % cls), [
                crumb_schema(ncr, "Class %d" % cls, notes_class_path(cls))]
        page(notes_class_path(cls), "notes", ttl("Class %d Physics Notes: All Chapters, Formulas and Key Topics" % cls, " | " + BRAND),
             "Class %d physics notes chapter by chapter: key topics, formula sheet and common mistakes for each. "
             "Free from %s." % (cls, T), build, crumbs=ncr, here="Class %d" % cls, nav="/physics-notes/")

    for ch in CHAPTERS:
        def build(ch=ch):
            cls = ch["cls"]
            sibs = CH_BY_CLASS[cls]
            i = sibs.index(ch)
            h = hero("%s: Class %d physics notes" % (ch["name"], cls), ch["summary"], buttons=False)
            topics = "".join("<li>%s</li>" % esc(t) for t in ch["topics"])
            formulas = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (esc(n), f) for n, f in ch["formulas"])
            slips = "".join("<li>%s</li>" % s for s in ch["slips"])
            left = ('<div class="prose"><h2>Key topics</h2><ul>%s</ul><h2>Where students slip</h2>'
                    '<ul class="slips">%s</ul><h2>In the exam</h2><p>%s</p></div>' % (topics, slips, esc(ch["exam"])))
            right = '<aside class="note" aria-label="Formula sheet"><h2>Formula sheet</h2><dl>%s</dl></aside>' % formulas
            nav = []
            if i > 0:
                nav.append(("Previous: " + sibs[i - 1]["name"], chapter_path(sibs[i - 1])))
            if i < len(sibs) - 1:
                nav.append(("Next: " + sibs[i + 1]["name"], chapter_path(sibs[i + 1])))
            nav.append(("All Class %d chapters" % cls, notes_class_path(cls)))
            course = "class-%d-physics" % cls
            nav.append(("Class %d physics course" % cls, course_path(course)))
            body = sec('<div class="cols">%s%s</div>' % (left, right)) + sec("<h2>Keep going</h2>%s" % links(nav))
            crumbs = ncr + [("Class %d" % cls, notes_class_path(cls))]
            schema = [{"@type": "LearningResource", "name": "%s: Class %d physics notes" % (ch["name"], cls),
                       "description": ch["summary"], "url": SITE["base"] + chapter_path(ch),
                       "educationalLevel": "Class %d" % cls, "learningResourceType": "Chapter notes",
                       "teaches": ch["topics"], "inLanguage": "en-IN", "isAccessibleForFree": True,
                       "provider": {"@id": ORG_ID}},
                      crumb_schema(crumbs, ch["name"], chapter_path(ch))]
            return h + body + demo_box(course="Class %d" % cls, heading="Stuck on %s?" % ch["name"],
                                       sub="Book a demo class and bring your doubts from this chapter. %s will work "
                                           "through them on the board." % T), schema
        cls = ch["cls"]
        page(chapter_path(ch), "notes", ttl("%s: Class %d Physics Notes and Formulas" % (ch["name"], cls), " | " + BRAND),
             "Class %d physics notes on %s: key topics, a formula sheet and the mistakes students make most. Free "
             "from %s." % (cls, ch["name"], T),
             build, crumbs=ncr + [("Class %d" % cls, notes_class_path(cls))], here=ch["name"], nav="/physics-notes/")


# ================================================================== CITIES
def reg_cities():
    hub_path = "/physics-teacher-near-me/"

    def hub():
        h = hero("Physics teacher near you: live online classes in %d cities" % N_CITIES,
                 "%s teaches online from %s, so the class is as near as your phone. Choose your city to see the "
                 "boards and entrance exams students there prepare for." % (T, BASE_CITY))
        grid = '<ul class="citygrid">%s</ul>' % "".join(
            '<li><a href="%s">%s</a></li>' % (u(city_path(c)), esc(c["name"])) for c in CITIES)
        blocks = []
        for c in CITIES:
            top = [a for z in c["zones"] for a in z["areas"][:3]][:9]
            blocks.append('<div><h3><a href="%s">Physics teacher in %s</a></h3><p>%s</p>%s</div>' % (
                u(city_path(c)), esc(city_full(c)), esc(c["study"]), links([(a, area_path(c, a)) for a in top])))
        return (h + sec(grid) + sec('<h2>City by city</h2><div class="dir">%s</div>' % "".join(blocks)) + demo_box(),
                [crumb_schema(HOME, "Cities", hub_path)])
    page(hub_path, "city", "Physics Teacher Near Me: Online Classes in %d Cities | %s" % (N_CITIES, BRAND),
         "Find live online physics classes with %s (%s) for your city: %s. "
         "Classes 9 to 12, IIT-JEE and NEET." % (T, TF, FIRST_CITIES), hub, crumbs=HOME, here="Cities", nav=hub_path)

    ccr = HOME + [("Cities", hub_path)]
    for city in CITIES:
        reg_city(city, ccr, hub_path)


def reg_city(city, ccr, hub_path):
    name, cet = city["name"], city["cet"]
    cpath = city_path(city)
    place_full = "%s, %s, India" % (name, city["state"])

    # ---------------- city hub
    def build_city():
        lede = ("Live online physics classes for students across %s, taught by %s (%s), an %s graduate who has taught "
                "physics since %s." % (city_full(city), T, TF, ALMA, SINCE))
        h = hero("Physics teacher in %s" % name, lede, pick(city["slug"], BOARD_IDS))
        rows = [(c_name(cs, city), c_one(cs, city), cc_path(city, cs)) for cs in CITY_LEVEL_COURSES]
        courses = sec("<h2>Physics courses for students in %s</h2>%s" % (esc(name), course_rows(rows)))
        prep = sec('<h2>How students in %s prepare</h2><div class="prose"><p>%s</p><p>%s</p><h3>%s physics</h3><p>%s%s</p>'
                   '<p><a class="btn btn--line" href="%s">How online classes '
                   "work for %s students</a></p></div>" % (
                       esc(name), esc(city["study"]), esc(city["online"]), esc(cet["name"]), esc(cet["blurb"]),
                       cet_more(city), u(online_city_path(city)), esc(name)))
        zones = "".join('<div class="zone"><h3>%s</h3><p>%s</p>%s</div>' % (
            esc(z["name"]), esc(z["blurb"][0].upper() + z["blurb"][1:] + "."),
            links([(a, area_path(city, a)) for a in z["areas"]])) for z in city["zones"])
        n_areas = sum(len(z["areas"]) for z in city["zones"])
        areas = sec("<h2>Areas in %s</h2><p class=\"sec__intro\">Classes are online, so every part of the city is "
                    "covered. Pick your area for local details.</p>%s" % (esc(name), zones))
        how = sec("<h2>How every class runs</h2>%s" % steps_html())
        faqs = [home_tuition_faq(name), best_faq(name), FEES_FAQ, demo_faq(name)]
        fq = sec("<h2>Questions from %s</h2>%s" % (esc(name), faq_html(faqs)))
        schema = [service_schema("Online physics classes for students in " + name, lede, cpath, place_full),
                  crumb_schema(ccr, name, cpath), faq_schema(faqs)]
        return h + courses + prep + areas + how + fq + demo_box(area=name), schema

    page(cpath, "city", ttl("Physics Teacher in %s for 9–12, JEE & NEET" % name, " | " + T, " – " + BRAND),
         "Live online physics classes for students in %s with %s (%s) of %s. Classes 9 to 12, IIT-JEE, NEET and %s. "
         "Book a demo class." % (name, T, TF, ALMA, cet["name"]),
         build_city, crumbs=ccr, here=name, nav=hub_path)

    city_cr = ccr + [(name, cpath)]
    acs = area_courses(city)

    # ---------------- city x course
    for cs in CITY_LEVEL_COURSES:
        def build_cc(cs=cs):
            label, kw, cname = c_label(cs, city), c_kw(cs, city), c_name(cs, city)
            path = cc_path(city, cs)
            lede = pick(path, [
                "%s (%s) teaches %s physics in live online classes that students anywhere in %s can join from home. "
                "He is an %s graduate and has taught physics since %s." % (T, TF, kw, name, ALMA, SINCE),
                "Live online %s physics classes for students in %s, taught by %s (%s) of %s, who has taught physics "
                "since %s." % (kw, name, T, TF, ALMA, SINCE)])
            h = hero("%s physics teacher in %s" % (label, name), lede, COURSES[cs]["board"])
            c = COURSES[cs]
            cover = sec('<h2>What the %s course covers</h2><div class="cols"><div class="prose">%s</div>%s</div>' % (
                esc(kw), paras(course_intro(cs, city)), ticks(c["plan"] + ["Regular tests, with a progress report shared with parents"])))
            parts = [h, cover]
            classes = c_classes(cs, city)
            if classes:
                parts.append(sec("<h2>Syllabus</h2>%s" % syllabus_html(classes)))
            facts, note = course_facts(cs, city)
            if facts:
                parts.append(sec("<h2>At a glance</h2>%s" % kv(facts, note)))
            parts.append(sec('<h2>Preparing in %s</h2><div class="prose"><p>%s</p><p>%s</p><p>%s</p></div>' % (
                esc(name), esc(city["study"]), esc(local_angle(cs, city)), esc(city["online"]))))
            zones = "".join('<div class="zone"><h3>%s</h3>%s</div>' % (
                esc(z["name"]), links([(a, ac_path(city, a, cs) if cs in acs else area_path(city, a)) for a in z["areas"]]))
                for z in city["zones"])
            parts.append(sec("<h2>%s physics by area</h2>%s" % (esc(label), zones)))
            faqs = course_faqs(cs, city)[:2] + [home_tuition_faq(name), best_faq(name, kw), FEES_FAQ]
            parts.append(sec("<h2>Questions about %s physics in %s</h2>%s" % (esc(kw), esc(name), faq_html(faqs))))
            others = [(c_name(x, city), cc_path(city, x)) for x in CITY_LEVEL_COURSES if x != cs]
            parts.append(sec("<h2>Other physics courses in %s</h2>%s" % (esc(name), links(others + [("All about classes in " + name, cpath)]))))
            parts.append(demo_box(area=name, course=form_course(cs, city)))
            schema = [service_schema("%s physics classes for students in %s" % (label, name), lede, path, place_full),
                      crumb_schema(city_cr, cname, path), faq_schema(faqs)]
            return "".join(parts), schema

        label, kw = c_label(cs, city), c_kw(cs, city)
        path = cc_path(city, cs)
        page(path, "city-course", ttl("%s Physics Teacher in %s" % (tc(label), name), " | " + T, " – " + BRAND),
             pick(path + "d", [
                 "Live online %s physics classes for students in %s with %s (%s), %s graduate teaching since %s. Book "
                 "a demo class." % (kw, name, T, TF, ALMA, SINCE),
                 "Looking for a %s physics teacher in %s? %s (%s) of %s teaches live online: concept first, then "
                 "numericals and doubts." % (kw, name, T, TF, ALMA)]),
             build_cc, crumbs=city_cr, here=c_name(cs, city), nav=hub_path)

    # ---------------- localities
    for zone in city["zones"]:
        for area in zone["areas"]:
            reg_area(city, zone, area, city_cr, hub_path, acs)


def reg_area(city, zone, area, city_cr, hub_path, acs):
    name, cet = city["name"], city["cet"]
    apath = area_path(city, area)
    place = "%s, %s" % (area, name)
    place_full = "%s, %s, %s, India" % (area, name, city["state"])
    near = [a for a in zone["areas"] if a != area]

    def build_area():
        lede = pick(apath, [
            "Live online physics classes for students in %s, taught by %s (%s). He graduated from %s in %s and has "
            "taught physics since %s." % (place, T, TF, ALMA, GY, SINCE),
            "%s (%s) takes live online physics classes that students in %s can join from home, from Class 9 up to "
            "IIT-JEE and NEET. He is an %s graduate and has taught since %s." % (T, TF, place, ALMA, SINCE),
            "Students in %s can study physics with %s, an %s graduate who has taught since %s. Classes are live and "
            "online, for Classes 9 to 12, IIT-JEE and NEET." % (place, T, ALMA, SINCE)])
        h = hero("Physics teacher in %s" % place, lede, pick(apath + "b", BOARD_IDS))
        rows = [(c_name(cs, city), c_one(cs, city), ac_path(city, area, cs) if cs in acs else cc_path(city, cs))
                for cs in CITY_LEVEL_COURSES]
        courses = sec("<h2>Physics classes for students in %s</h2>%s" % (esc(area), course_rows(rows)))
        local = sec('<h2>Studying physics from %s</h2><div class="prose"><p>%s</p><p>%s</p><p>%s</p></div>' % (
            esc(area), esc(zone_sentence(zone, area)), esc(city["study"]), esc(city["online"])))
        how = sec("<h2>How every class runs</h2>%s" % steps_html())
        k = AREA_INDEX[(city["slug"], area)]
        qs = [MIXED[(k * 5 + j * 11) % len(MIXED)] for j in range(3)]
        tip = ""
        if acs:
            tip_course = acs[k % len(acs)]
            tip = '<p class="mt"><b>A tip for %s physics.</b> %s</p>' % (
                esc(c_kw(tip_course, city)), esc(TIPS[tip_course][(k * 5) % 6]))
        tryit = sec('<h2>Three physics questions to try</h2><p class="sec__intro">Solve each on paper first, then open the '
                    'answer.</p>%s%s' % (qa_html(qs), tip), cls="sec--white")
        faqs = [home_tuition_faq(area, k + 1), best_faq(area, "", k + 1), FEES_FAQ, demo_faq(area)]
        fq = sec("<h2>Questions from %s</h2>%s" % (esc(area), faq_html(faqs)))
        nearby = sec("<h2>Nearby areas in %s</h2>%s" % (esc(name), links(
            [(a, area_path(city, a)) for a in near[:14]] + [("All areas in " + name, city_path(city))])))
        schema = [service_schema("Online physics classes for students in " + place, lede, apath, place_full),
                  crumb_schema(city_cr, area, apath), faq_schema(faqs)]
        return h + courses + local + tryit + how + fq + nearby + demo_box(area=place), schema

    page(apath, "locality", ttl("Physics Teacher in %s" % place, " | " + T, " – " + BRAND),
         pick(apath + "d", [
             "Live online physics classes for students in %s with %s (%s) of %s. Classes 9 to 12, IIT-JEE and "
             "NEET." % (place, T, TF, ALMA),
             "Physics teacher for %s: %s (%s) of %s teaches live online for Classes 9 to 12, IIT-JEE, NEET and %s. "
             "Book a demo class." % (place, T, TF, ALMA, cet["name"]),
             "Looking for a physics teacher in %s? %s (%s) teaches live online, concept first, then numericals and "
             "doubts. Call %s." % (place, T, TF, PHONE)]),
         build_area, crumbs=city_cr, here=area, nav=hub_path)

    area_cr = city_cr + [(area, apath)]
    for cs in acs:
        def build_ac(cs=cs):
            label, kw, cname = c_label(cs, city), c_kw(cs, city), c_name(cs, city)
            path = ac_path(city, area, cs)
            c = COURSES[cs]
            lede = pick(path, [
                "%s (%s) teaches %s physics in live online classes that students in %s join from home. He graduated "
                "from %s in %s and has taught physics since %s." % (T, TF, kw, area, ALMA, GY, SINCE),
                "Students in %s can study %s physics with %s, an %s graduate who has taught the subject since %s. "
                "Every class is live and online." % (place, kw, T, ALMA, SINCE),
                "Live online %s physics classes for students in %s, taught by %s (%s) of %s, who has taught physics "
                "since %s." % (kw, place, T, TF, ALMA, SINCE)])
            k = AREA_INDEX[(city["slug"], area)]
            h = hero("%s physics teacher in %s" % (label, place), lede, BOARD_OPTIONS[cs][k % len(BOARD_OPTIONS[cs])])
            local = sec('<h2>Preparing from %s</h2><div class="prose"><p>%s</p><p>%s %s</p><p>%s</p></div>' % (
                esc(area), esc(zone_sentence(zone, area)), esc(city["study"]), esc(local_angle(cs, city)),
                esc(city["online"])))
            tips = "".join("<li>%s</li>" % esc(t) for t in tips_for(cs, k))
            cover = sec('<h2>How to study %s physics</h2><div class="cols"><div class="prose"><p>%s</p><ul>%s</ul><p>%s '
                        '<a href="%s">Full %s syllabus and course details</a>.</p></div>%s</div>' % (
                            esc(kw), esc(course_intro(cs, city)[0]), tips, esc(ORDER_LINE), u(cc_path(city, cs)), esc(kw),
                            ticks(c["plan"] + ["Regular tests, with a progress report shared with parents"])))
            parts = [h, local, chapter_spot(cs, city, area, kw), practice_sec(cs, k, kw), cover]
            facts, note = course_facts(cs, city)
            if facts:
                parts.append(sec("<h2>At a glance</h2>%s" % kv(facts, note)))
            faqs = rotate(course_faqs(cs, city) + MORE_FAQS.get(cs, []), k)[:2] + [
                home_tuition_faq(area, k), best_faq(area, kw, k),
                [FEES_FAQ, demo_faq(area), ONLINE_FAQS[0], ONLINE_FAQS[1]][k % 4]]
            parts.append(sec("<h2>Questions about %s physics in %s</h2>%s" % (esc(kw), esc(area), faq_html(faqs))))
            others = [(c_name(x, city), ac_path(city, area, x)) for x in acs if x != cs]
            zk = zone["areas"].index(area)
            rot = (near[zk % len(near):] + near[:zk % len(near)])[:8] if near else []
            same = [(a, ac_path(city, a, cs)) for a in rot]
            parts.append(sec("<h2>More for students in %s</h2>%s<h3 class=\"chapters-h\">%s physics in nearby areas</h3>%s" % (
                esc(area), links(others + [("All classes in " + area, apath)]), esc(label),
                links(same + [("%s physics across %s" % (label, name), cc_path(city, cs))]))))
            parts.append(demo_box(area=place, course=form_course(cs, city)))
            schema = [service_schema("%s physics classes for students in %s" % (label, place), lede, path, place_full),
                      crumb_schema(area_cr, cname, path), faq_schema(faqs)]
            return "".join(parts), schema

        label, kw = c_label(cs, city), c_kw(cs, city)
        path = ac_path(city, area, cs)
        page(path, "locality-course", ttl("%s Physics Teacher in %s" % (tc(label), place), " | " + T),
             pick(path + "d", [
                 "Live online %s physics classes for students in %s with %s (%s) of %s, teaching since %s. Book a "
                 "demo class." % (kw, place, T, TF, ALMA, SINCE),
                 "%s physics for students in %s: live online classes with %s, an %s graduate with %s years of "
                 "teaching. Call %s." % (kw[0].upper() + kw[1:], place, T, ALMA, SITE["years"], PHONE),
                 "Looking for a %s physics teacher in %s? %s (%s) teaches live online: concept first, then numericals "
                 "and doubts. Book a demo." % (kw, place, T, TF)]),
             build_ac, crumbs=area_cr, here=c_name(cs, city), nav=hub_path)


# ================================================================== ONLINE CLASSES, CITY BY CITY
def reg_online_cities():
    base = "/online-physics-classes/"
    ocr = HOME + [("Online classes", base)]
    for city in CITIES:
        def build(city=city):
            from core import asset
            name, cet = city["name"], city["cet"]
            path = online_city_path(city)
            lede = ("Live online physics classes for students in %s, taught by %s (%s) of %s. Join from home for Classes 9 "
                    "to 12, IIT-JEE, NEET and %s." % (city_full(city), T, TF, ALMA, cet["name"]))
            h = hero("Online physics classes in %s" % name, lede, pick(city["slug"] + "o", BOARD_IDS))
            look = sec('<div class="split"><img class="split__art" src="%s" alt="Illustration of a live online physics class on a laptop and a '
                       'phone" width="520" height="340"><div><span class="live">Live class</span><h2>How online classes work for students in %s</h2>'
                       '<p class="sec__intro">%s Call it online tuition, online coaching or online training: here it means a live class '
                       "with %s.</p>%s</div></div>" % (asset("img/online-class.svg"), esc(name), esc(city["online"]), esc(T), online_feats()),
                       cls="sec--sky")
            rows = [(c_name(cs, city), c_one(cs, city), cc_path(city, cs)) for cs in CITY_LEVEL_COURSES]
            courses = sec("<h2>Online physics courses for %s students</h2>%s" % (esc(name), course_rows(rows)))
            prep = sec('<h2>What %s students prepare for</h2><div class="prose"><p>%s</p><p>%s%s</p></div>' % (
                esc(name), esc(city["study"]), esc(cet["blurb"]), cet_more(city)), cls="sec--white")
            get = sec("<h2>What an online student in %s gets</h2>%s" % (esc(name), kv([
                ("Travel", "No travel at all. The class starts at home."),
                ("Teacher", "%s teaches every class, from the first one to the exam." % T),
                ("Doubts", "Asked during the live class, the moment they come up."),
                ("Practice", "A set of problems after each topic, and regular tests."),
                ("For parents", "A progress report after tests."),
                ("To join", "A phone, tablet or laptop and a steady internet connection.")])))
            top = [a for z in city["zones"] for a in z["areas"][:4]][:16]
            areas = sec("<h2>Joining from across %s</h2><p class=\"sec__intro\">Online means every area is covered. A few of them:</p>%s" % (
                esc(name), links([(a, area_path(city, a)) for a in top] + [("All areas in " + name, city_path(city))])), cls="sec--sky")
            faqs = [("Are online physics classes available in %s?" % name,
                     "Yes. %s teaches live online, so a student anywhere in %s can join from home. There is no centre to "
                     "travel to." % (T, name)),
                    ("Is this live teaching or recorded video?",
                     "Live teaching. %s takes each class in real time and answers doubts during it. Free recorded lessons "
                     "are on his YouTube channel." % T),
                    ("Which classes and exams are covered for %s students?" % name,
                     "Physics for Classes 9 to 12, IIT-JEE, NEET, board exams and %s." % cet["name"]),
                    FEES_FAQ, demo_faq(name)]
            fq = sec("<h2>Questions about online classes in %s</h2>%s" % (esc(name), faq_html(faqs)), cls="sec--white")
            more = sec("<h2>More for %s</h2>%s" % (esc(name), links([
                ("Physics teacher in " + name, city_path(city)), ("How online classes work", base),
                ("All cities", "/physics-teacher-near-me/")])))
            schema = [service_schema("Online physics classes for students in " + name, lede, path, "%s, %s, India" % (name, city["state"])),
                      crumb_schema(ocr, name, path), faq_schema(faqs)]
            return h + look + courses + prep + get + areas + fq + more + demo_box(area=name), schema

        name = city["name"]
        page(online_city_path(city), "city", ttl("Online Physics Classes in %s for 9–12, JEE & NEET" % name, " | " + T, " – " + BRAND),
             "Live online physics classes in %s with %s (%s) of %s. Join from home for Classes 9 to 12, IIT-JEE, NEET and %s. "
             "Book a demo class." % (name, T, TF, ALMA, city["cet"]["name"]),
             build, crumbs=ocr, here=name, nav=base)


# ================================================================== preview-only page
def reg_preview_note():
    def build():
        h = hero("This page is in the full site, not in the preview",
                 "The preview holds a sample of about 200 pages so it loads quickly. The complete site, with every "
                 "city, area and course page, is in the download.", buttons=False)
        return h + sec(links([("Back to the home page", "/"), ("Cities", "/physics-teacher-near-me/"), ("Courses", "/courses/")])), []
    page("/not-in-preview/", "core", "Not in the preview | %s" % BRAND, "This page is part of the full site.", build, noindex=True)


def register_all(preview=False):
    reg_home()
    reg_online()
    reg_about()
    reg_simple_pages()
    reg_courses()
    reg_notes()
    reg_cities()
    reg_online_cities()
    if preview:
        reg_preview_note()
