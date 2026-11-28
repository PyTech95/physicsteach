"""Site-wide settings. Change values here, then run:  python3 generator/build.py

Everything a non-developer is likely to need to change lives in this file.
"""

SITE = {
    # --- Domain -----------------------------------------------------------
    "base": "https://physicsteach.com",        # no trailing slash; used in canonicals + sitemaps
    "brand": "PhysicsTeach",

    # --- Teacher (facts taken from physicsteachersanjiv.com, Nov 2026) -----
    "teacher": "SR Sir",
    "teacher_full": "S. Ranjan",
    "alma": "IIT (ISM) Dhanbad",
    "grad_year": 2006,
    "since": 2007,
    "years": "19+",                             # update each year
    "students": "300+",                         # students guided to IIT-JEE / NEET (his figure)
    "base_city": "Patna",

    # --- Contact ----------------------------------------------------------
    "phone_display": "+91 72778 55421",
    "phone_tel": "+917277855421",
    "whatsapp": "917277855421",                 # same number is used for calls and WhatsApp
    "email": "info@physicsteachersanjiv.com",   # swap for an @physicsteach.com mailbox once it exists
    "address_lines": [
        "Arpana Bank Colony Phase 2, Ramjaypal Road",
        "Bailey Road, Danapur, Patna, Bihar",
    ],
    "show_address": True,                       # False hides the street address (city still shown)

    # --- YouTube ----------------------------------------------------------
    "youtube": "https://www.youtube.com/@Sanjiv.Physics",
    "yt_channel_id": "UCyOUc7DmIJ5emlCIwuZGI6w",  # used for the "latest uploads" player

    # --- Optional: fill in after launch -----------------------------------
    "gsc_verification": "",                     # Google Search Console HTML-tag code (content="...")
    "ga4_id": "",                               # e.g. "G-XXXXXXXXXX"
    "photo": "",                                # portrait for the About block, e.g. "img/sr-sir.jpg" (4:5, put it in generator/assets/img/)
    "hero_photo": "",                           # cut-out of SR Sir (transparent PNG/WebP, standing, about 400x940) shown at the blackboard
    "demo_label": "Book a demo class",          # change to "Book a free demo class" if the demo is free

    # --- Demo form --------------------------------------------------------
    # Where the demo form saves each request, as well as opening WhatsApp. "/api/lead" is the
    # backend in /backend. Set to "" if the HTML is hosted without the backend (WhatsApp only).
    "lead_api": "/api/lead",
}

# Wording that can be changed from the admin panel (Page text). These tokens are filled in
# for you: {brand} {teacher} {teacher_full} {alma} {grad_year} {since} {years} {students} {phone} {city}
TEXT = {
    "home_title": "{brand}: Online Physics Classes with {teacher} for IIT-JEE, NEET, 9–12",
    "home_desc": ("Live online physics classes with {teacher} ({teacher_full}), {alma} graduate teaching since {since}. "
                  "Classes 9 to 12, IIT-JEE, NEET and board exams. Book a demo class."),
    "home_h1": "Online physics classes for IIT-JEE, NEET and Classes 9 to 12",
    "home_lede": ("Taught live by {teacher} ({teacher_full}), an {alma} graduate who has taught physics since {since}. "
                  "The concept first, then numericals on the board, then your doubts."),
    "topbar": "Live online physics classes across India, by an {alma} graduate",
    "online_h1": "Live online physics classes with {teacher}",
    "online_lede": ("Join from home in any city. {teacher} ({teacher_full}), an {alma} graduate, teaches every class "
                    "live for Classes 9 to 12, IIT-JEE and NEET."),
    "about_lede": "Physics teacher. {alma}, class of {grad_year}. Teaching since {since}.",
    "fees_answer": "Fees depend on the class and the course. Call or WhatsApp {phone} for the current fee and batch details.",
    "demo_sub": "See how {teacher} teaches before you decide. Send your details on WhatsApp to fix a time, or call.",
}

# Courses generated for every locality in a focus city / every locality elsewhere.
# Remove "state-cet" here if SR Sir does not want city-specific entrance pages
# (MHT-CET, KCET, CUET, EAPCET, WBJEE, GUJCET, TN Board).
FOCUS_CITY_COURSES = [
    "class-9-physics", "class-10-physics", "class-11-physics", "class-12-physics",
    "iit-jee-physics", "neet-physics", "board-exam-physics", "state-cet",
]
OTHER_CITY_COURSES = ["class-11-physics", "class-12-physics", "iit-jee-physics", "neet-physics"]
CITY_LEVEL_COURSES = FOCUS_CITY_COURSES + ["foundation-physics", "olympiad-physics"]

# Staged indexing. Tiers: "core", "course", "notes", "city", "city-course",
# "locality", "locality-course". Any tier listed here is built with
# <meta name="robots" content="noindex,follow"> and left out of the sitemaps,
# so you can launch the strongest pages first and open the rest later.
NOINDEX_TIERS = []

# Changes saved from the admin panel (see overrides.py). Does nothing on a plain build.
from overrides import apply_site, course_lists   # noqa: E402
apply_site(SITE, TEXT)
FOCUS_CITY_COURSES, OTHER_CITY_COURSES, CITY_LEVEL_COURSES = course_lists(
    FOCUS_CITY_COURSES, OTHER_CITY_COURSES, CITY_LEVEL_COURSES)
