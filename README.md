# PhysicsTeach — website for SR Sir (S. Ranjan)

Website for **physicsteach.com**: 3,470 pages. Every page is a real HTML file in its own folder; nothing is generated
in the browser, so Google reads the full content of each page directly.

There are two parts, and the first works without the second:

```
site/            <- FRONTEND: the finished website. Runs on any hosting, including GoDaddy cPanel.
generator/       <- the source that builds site/ (Python 3, nothing to install)
backend/         <- BACKEND: saves demo requests (leads) and runs the admin panel at /admin/
render.yaml      <- settings for running the backend on Render
pages-panel.html <- searchable list of every page (also at /panel/ on the live site, hidden from Google)
build-report.json
```

## Backend and admin panel

The backend is a small Python app (Flask). It serves the website, saves every demo-form request, and gives the
owner an admin panel:

| In the admin panel | What it does |
|---|---|
| Leads | Every demo request: name, phone, class, area, the page it came from. Search, mark status, add a note, download as CSV. |
| Contact details | Phone, WhatsApp, email, address, demo button text, the numbers on the home page, Search Console and Analytics codes. |
| Cities and areas | Switch a city on or off, edit its text, add or remove areas and zones, add a new city. |
| Courses | Show or hide a course, edit its text and FAQs, choose which courses get a page per city and per area, add a course. |
| Page text | Home page heading and Google title/description, the fees answer, the questions and answers. |
| Publish | Rebuilds all pages with the saved changes. A change that would break the site is refused and the live site stays as it was. |

### Run it on your own computer

```
pip install -r backend/requirements.txt
python backend/app.py
```

Open http://localhost:8000/ for the website and http://localhost:8000/admin/ for the panel. Leads and changes are
kept in `backend/data/physicsteach.db` (a SQLite file, not committed to git).

### The admin ID and password

No password is stored in this repository. The first time the app runs it prints one line in its log:

```
No admin yet. Create one at  /admin/setup?code=...
```

Open that address, choose the admin ID and password, and the setup page closes for good. The password is stored
only as a salted hash. Change it later under Password in the panel. If it is forgotten, set the environment variable
`RESET_ADMIN=yes`, restart the app once, use the new setup link from the log, then remove the variable.

### Put it on Render

1. Render dashboard > **New > Blueprint** > choose this repository. `render.yaml` creates the web service and the database.
2. When it is live, open the service's **Environment** tab, copy the value of `SETUP_CODE`, and open
   `https://<your-service>.onrender.com/admin/setup?code=<that value>` to create the admin account.
3. To use the real domain, add `physicsteach.com` under the service's **Settings > Custom Domains** and point the
   domain's DNS at Render as it instructs.

Read the notes at the top of `render.yaml` first: on the free plan the service sleeps when idle and the free database
is deleted after 30 days, so use paid plans before real leads and search traffic depend on it. While the site is on a
test address such as `*.onrender.com`, the backend tells search engines not to index it, so the test copy never
competes with physicsteach.com.

| Environment variable | Purpose |
|---|---|
| `DATABASE_URL` | PostgreSQL connection string. Without it a local SQLite file is used. |
| `SECRET_KEY` | Signs the admin sign-in cookie. If missing, one is created and kept in the database. |
| `SETUP_CODE` | One-time code for creating the admin account. If missing, one is created and printed in the log. |
| `RESET_ADMIN` | Set to `yes` for one restart to remove the admin account. |
| `LEAD_API_URL`, `LEAD_ORIGINS` | Only if the HTML is hosted on a different address from the backend: the full address of `/api/lead`, and the site addresses allowed to post to it. |

Run it with **one** worker (`--workers 1 --threads 8`, as in `render.yaml`): the freshly built site lives in that process.

### How the two parts fit

- The admin panel never edits HTML. It saves changes in the database and hands them to `generator/build.py`
  (see `generator/overrides.py`), which rebuilds the whole site into a new folder. Only a build that passes goes live.
- After a restart the app rebuilds the last *published* changes, so an unfinished edit never appears by accident.
- `site/` in this repository is the site with no admin changes. It is what the backend serves until something is published,
  and it can still be uploaded as plain files to any hosting.
- Hosting the plain files **without** the backend (for example GoDaddy cPanel): set `"lead_api": ""` in
  `generator/config.py` and rebuild. The demo form then only opens WhatsApp and nothing is stored.

## Put it live (GoDaddy cPanel)

1. Buy `physicsteach.com` and add hosting (any Linux/cPanel plan is enough; the site is plain HTML).
2. Turn on the free SSL certificate for the domain.
3. In cPanel > File Manager, open `public_html`. Upload a zip of everything **inside** `site/` and extract it there.
   Make sure hidden files are shown, so `.htaccess` comes across.
4. Open `https://physicsteach.com/`. Check one deep page too, for example
   `/physics-teacher-in-bangalore/koramangala/iit-jee-physics/`.

`.htaccess` forces https and the non-www address, sets caching and compression, and serves `404.html`.
On Netlify, Cloudflare Pages or Vercel, just point the project at the `site/` folder; `.htaccess` is ignored there.

## Google Search Console

1. Add `physicsteach.com` as a **Domain property** and verify it with the DNS record GoDaddy shows you.
   (Or paste the HTML-tag code into `gsc_verification` in `generator/config.py` and rebuild.)
2. Submit `https://physicsteach.com/sitemap.xml`. It is an index of 15 sitemaps: one for the main pages and one per city.
3. Use URL Inspection > Request indexing on the home page and the four focus-city pages.

### Launch in stages (recommended)

A brand-new domain that publishes 3,400 pages on day one usually gets most of them marked "Crawled - currently not indexed".
The area pages are built from a shared layout. Each one carries its own local paragraph, a different chapter, a
different set of practice questions, different study tips and a different worked example, so two area pages for the
same course in one city now share about 43% of their text (`python3 generator/check.py` prints the exact figure). Google's spam policies name mass location pages as a risk, so
earn trust first, then widen:

| Stage | When | `NOINDEX_TIERS` in `config.py` | Pages open to Google |
|---|---|---|---|
| 1 | Launch | `["locality", "locality-course"]` | 232: main pages, courses, notes, 14 cities, online-class city pages, city x course |
| 2 | When stage 1 is mostly indexed | `["locality-course"]` | 678: adds the 446 area pages |
| 3 | When stage 2 is mostly indexed | `[]` | all 3,470 |

Pages in a held-back tier are still built and still work for visitors; they carry `noindex` and stay out of the sitemap
until you open them. The download is built with `NOINDEX_TIERS = []` (everything open), as requested. Change one line
and rebuild to stage it.

What moves the needle after launch: real student reviews on a Google Business Profile, SR Sir's YouTube channel
linking to the site, and adding genuine local detail to the area pages over time.

## Change something and rebuild

```
python3 generator/build.py      # rebuilds ./site in a few seconds
python3 generator/check.py      # broken links, duplicate titles, sitemap coverage, page similarity
cd site && python3 -m http.server 8000     # then open http://localhost:8000 to look at it
```

Most everyday changes (contact details, cities, areas, courses, FAQs, headings) can be made in the admin panel without
touching these files. The files are the starting point the panel works from.

| To change | Edit |
|---|---|
| Phone, WhatsApp, email, address, demo button wording, analytics | `generator/config.py` |
| SR Sir's portrait (About block) | put a 4:5 photo in `generator/assets/img/`, set `photo` in `config.py` |
| SR Sir at the blackboard (every page's top band) | put a standing cut-out with a transparent background (PNG or WebP, about 400 x 940) in `generator/assets/img/`, set `hero_photo` |
| Cities, areas, local exam text | `generator/data_cities.py` (add an area name to a list = new pages) |
| Courses, FAQs, blackboard problems | `generator/data_courses.py` |
| Chapter notes and formulas | `generator/data_chapters.py` |
| Practice questions, study tips (rotated across area pages) | `PRACTICE`, `TIPS` in `generator/data_courses.py` |
| Page layouts and wording | `generator/pages.py`, `generator/core.py` |
| Colours, fonts, spacing | `generator/assets/css/site.css` |

## How the pages add up

| Type | Count | Example |
|---|---|---|
| Main pages | 9 | `/`, `/online-physics-classes/`, `/about-sr-sir/` |
| Courses | 12 | `/courses/iit-jee-physics/`, `/courses/olympiad-physics/` |
| Chapter notes (Class 9-12) | 42 | `/physics-notes/class-11/laws-of-motion/` |
| Cities + hub | 15 | `/physics-teacher-in-pune/` |
| Online classes by city | 14 | `/online-physics-classes-in-noida/` |
| City x course | 140 | `/physics-teacher-in-mumbai/mht-cet-physics/` |
| Areas | 446 | `/physics-teacher-in-delhi/dwarka/` |
| Area x course | 2,792 | `/physics-teacher-in-bangalore/koramangala/neet-physics/` |

Bangalore, Pune, Mumbai and Delhi have 252 areas with 8 courses each. The other ten cities have 194 areas with 4 courses each.

## What is built in for search

- One `<h1>`, a unique title and a unique meta description on every page; canonical tag on every page
- Structured data: organisation and teacher (home), Course, Service with the area served, breadcrumbs, FAQ
- `sitemap.xml` index + per-city sitemaps, `robots.txt`, HTML sitemap, breadcrumbs, clean lowercase URLs
- Every page is reachable within three clicks of the home page
- Fast: no framework, one 30 KB stylesheet (8 KB compressed), 5 KB of script, fonts and illustrations served from the
  site itself, no third-party requests until a visitor presses play on a video
- Mobile first, with a fixed Call / WhatsApp bar on phones

## Confirm with SR Sir before launch

- **Photos.** The teacher, student and parent on the site are drawn illustrations, used until real photos arrive.
  Two real photos of SR Sir (a portrait, and a standing cut-out for the blackboard) will do more for the site than
  any design change. Set them in `config.py` and rebuild; no layout work is needed.
- **WhatsApp number.** The site uses +91 72778 55421 for both calls and WhatsApp. If WhatsApp is on a different number,
  change `whatsapp` in `config.py`.
- **Email.** Shows `info@physicsteachersanjiv.com` because that is the working address today. Swap it in `config.py`
  once an `@physicsteach.com` mailbox exists.
- **Demo class.** Buttons say "Book a demo class". If the demo is free, change `demo_label` to say so.
- **Online class details.** The site says every class is live and that doubts are taken during the class. It does not
  name the app (Zoom, Google Meet), say whether recordings are shared, or mention an offline batch in Patna. Tell me
  and I will add them to the Online Classes page.
- **Language of teaching.** Not stated anywhere. Students in Bangalore or Chennai will ask whether classes are in
  English, Hindi or both. Add a line once you know.
- **State exam pages** (MHT-CET, KCET, CUET, TG EAPCET, WBJEE, GUJCET, TN Board). His current site lists Classes 11-12,
  IIT-JEE, NEET, boards, foundation and B.Tech. These exams use the same Class 11-12 physics, so the pages were added.
  If he does not want them, remove `"state-cet"` in `config.py` and rebuild.
- **How classes run.** The five-step class description and course plans are written from the feature list on his
  current site (live classes, practice sets, mentor support, progress reports). Ask him to read them once.
- **Street address.** His Patna address appears on the Contact page. Set `show_address` to `False` to show only the city.
- **Testimonials and results.** None are on the site. The ones on the old site could not be verified, and invented or
  unverifiable reviews are a risk with Google and with parents. Add real ones, with permission, when you have them.
- **YouTube player.** Uses channel ID `UCyOUc7DmIJ5emlCIwuZGI6w`, read from the channel page. Press play on `/videos/`
  after launch to confirm it shows his uploads.
- **Chapter notes.** 37 chapters of formulas and key points carry his name. A quick read by him is worth it.
- **Exam facts.** JEE Main, NEET and CBSE figures match the currently notified patterns. Re-check each season.

## Fonts

Gabarito, Hind and Kalam, all under the SIL Open Font License, served from `assets/fonts/`.
