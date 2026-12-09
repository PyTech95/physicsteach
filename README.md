# PhysicsTeach — website and admin panel for SR Sir (S. Ranjan)

Website for **physicsteach.com**: 3,470 pages for online physics classes across 14 cities, a blog, and an admin panel.

| Part | Built with | Folder |
|---|---|---|
| Frontend (website + admin panel) | React 19 with Next.js 16 | `frontend/` |
| Backend (API) | Python, FastAPI | `backend/` |
| Database | MongoDB | (content is loaded from `backend/seed/`) |
| Hosting files for a VPS | nginx, systemd, publish script | `deploy/` |

Every public page is written out as a real HTML file when the site is built, so Google reads the full content of
each page directly. Nothing on the public pages waits for JavaScript.

## Folder structure

```
physicsteach/
├── frontend/                     React (Next.js)
│   ├── src/
│   │   ├── app/                  one folder per address
│   │   │   ├── (site)/           the public website: home, courses, notes, blog, cities, areas
│   │   │   └── admin/            the admin panel (sign in, leads, cities, courses, blog, publish…)
│   │   ├── views/                the page of each kind (HomePage, CoursePages, CityPages…)
│   │   ├── components/site/      header, footer, hero + blackboard, demo form, simulator…
│   │   ├── components/admin/     admin frame, form fields, API calls
│   │   ├── lib/                  content rules: page addresses, course naming, FAQs, SEO tags
│   │   ├── data/                 site-data.seed.json (content snapshot the build can fall back on)
│   │   └── styles/               site.css, admin.css
│   ├── public/assets/            images and fonts
│   ├── scripts/                  fetch-data (before build), postbuild (sitemaps), preview
│   └── package.json
├── backend/                      Python (FastAPI)
│   ├── app/
│   │   ├── main.py               the app: routes, start-up
│   │   ├── core/                 settings (.env), passwords and sign-in sessions
│   │   ├── db/                   MongoDB connection and indexes
│   │   ├── models/               shapes of the data the API accepts
│   │   ├── routers/              public.py, auth.py, admin.py
│   │   └── services/             leads, cities, courses, blog posts, site settings, publish, seed
│   ├── scripts/                  seed.py, create_admin.py
│   ├── seed/                     the site's starting content as JSON (cities, courses, notes, first blog posts…)
│   ├── tests/
│   └── requirements.txt
├── deploy/                       nginx.conf, physicsteach-api.service, publish.sh
└── README.md
```

## How the parts work together

1. **MongoDB** holds the content (cities, areas, courses, chapter notes, contact details, wording), the leads and the admin account.
2. The **backend** serves that content at `/api/public/site-data`, saves demo-form requests at `/api/leads`, and
   runs everything the admin panel does under `/api/admin/…`.
3. Building the **frontend** (`npm run build`) first copies the content from the backend, then writes every page to
   `frontend/out/` as HTML, plus `sitemap.xml`, one sitemap per city and `robots.txt`.
4. **nginx** serves those files and passes `/api/` to the backend.
5. In the **admin panel**, saving a change stores it in MongoDB. Pressing **Publish** runs `deploy/publish.sh`, which
   rebuilds the site and switches the live folder to the new build. If the build fails, the live site is left as it was.

## Run it on your own computer

You need Python 3.10 or newer (tested on 3.13), Node.js 20.9 or newer, and MongoDB running locally (or a MongoDB Atlas connection string).

```bash
# 1. backend  (first start loads the content into MongoDB)
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env            # set COOKIE_SECURE=false and ALLOWED_ORIGINS=http://localhost:3000
uvicorn app.main:app --reload --port 8000

# 2. frontend, in a second terminal
cd frontend
npm install
echo "NEXT_PUBLIC_API_URL=http://localhost:8000/api" > .env.local
npm run dev                     # http://localhost:3000  and  http://localhost:3000/admin/
```

To see the finished static site instead: `npm run build && npm run preview`.
API documentation (every route, try-it-out): http://localhost:8000/api/docs

## The admin ID and password

No password is stored in this repository. You create the admin account once, in either of two ways:

- **In the browser:** put a code of your choice in `SETUP_CODE` in `backend/.env`, restart the backend, and open
  `https://your-domain/admin/setup/?code=<that code>`. Choose the ID and password. The page stops working once an
  admin exists. (If `SETUP_CODE` is empty, the backend prints a setup link in its log on start.)
- **On the server:** `cd backend && python -m scripts.create_admin` asks for the ID and password in the terminal.

The password is kept only as a salted hash. Change it under **Password** in the panel. If it is forgotten:
`python -m scripts.create_admin --reset`.

What the panel does:

| Page | What it does |
|---|---|
| Leads | Every demo request: name, phone, class, area, the page it came from. Search, status, note, CSV download. |
| Contact details | Phone, WhatsApp, email, address, demo button text, home-page numbers, photos of SR Sir, Search Console and Analytics codes. |
| Cities and areas | Switch a city on or off, edit its text, add or remove zones and areas, add a city. |
| Courses | Show or hide a course, edit its text and FAQs, choose which get a page per city and per area, add a course. |
| Blog | Write, edit, publish and delete blog posts. Each published post becomes a page under `/blog/`. |
| Page text | Home page heading, Google title and description, the fees answer, the questions and answers. |
| Publish | Rebuilds all pages with the saved changes. |
| All pages | Search the list of every page on the site and open any of them. |

## Host it on a VPS (Ubuntu)

These steps assume the project lives in `/var/www/physicsteach` and a Linux user called `deploy` owns it.

**1. Install the software**

```bash
sudo apt update && sudo apt install -y nginx python3-venv git
```

- Node.js 20.9 or newer: https://nodejs.org/en/download (Ubuntu's own `nodejs` package is often too old).
- MongoDB Community on the VPS: https://www.mongodb.com/docs/manual/installation/
  or a MongoDB Atlas cluster, in which case you only need its connection string.

**2. Get the code**

```bash
sudo mkdir -p /var/www/physicsteach && sudo chown deploy:deploy /var/www/physicsteach
git clone https://github.com/PyTech95/physicsteach.git /var/www/physicsteach
```

**3. Backend**

```bash
cd /var/www/physicsteach/backend
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env && nano .env        # SECRET_KEY, SETUP_CODE, and MONGODB_URI if you use Atlas
sudo cp ../deploy/physicsteach-api.service /etc/systemd/system/
sudo systemctl daemon-reload && sudo systemctl enable --now physicsteach-api
curl http://127.0.0.1:8000/api/health    # should print {"status":"ok"}
```

The first start loads the 14 cities, 11 courses and 37 chapters into MongoDB by itself.

**4. Build the website**

```bash
cd /var/www/physicsteach && bash deploy/publish.sh
```

It prints `PUBLISHED 3470 pages` and creates `live`, the folder nginx serves. Measured on a 2-core machine: about
75 seconds and about 700 MB of memory for the build, so use a VPS with at least 2 GB of RAM (or add swap). Each build
is about 780 MB on disk; the two newest are kept in `releases/`.

**5. nginx and HTTPS**

```bash
sudo cp deploy/nginx.conf /etc/nginx/sites-available/physicsteach     # edit the domain inside if needed
sudo ln -s /etc/nginx/sites-available/physicsteach /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
```

Point the domain's A record at the VPS, then add the certificate with certbot: https://certbot.eff.org

**6. Create the admin account** (see above) and sign in at `https://physicsteach.com/admin/`.

**Updating the server after new code is pushed**

```bash
cd /var/www/physicsteach && git pull
backend/.venv/bin/pip install -r backend/requirements.txt && sudo systemctl restart physicsteach-api
(cd frontend && npm ci) && bash deploy/publish.sh
```

## Settings

`backend/.env` (see `backend/.env.example`):

| Variable | Purpose |
|---|---|
| `MONGODB_URI`, `MONGODB_DB` | Where MongoDB is. Default: `mongodb://127.0.0.1:27017`, database `physicsteach`. |
| `SECRET_KEY` | A long random string. If empty, one is created and kept in the database. |
| `SETUP_CODE` | One-time code for creating the admin account in the browser. |
| `COOKIE_SECURE` | `true` on the live https site. `false` only for http://localhost. |
| `ALLOWED_ORIGINS` | Only for local development with `npm run dev` (for example `http://localhost:3000`). |
| `PUBLISH_COMMAND` | What the Publish button runs. Empty = `bash deploy/publish.sh`. `off` = button switched off. |
| `SERVE_FRONTEND_DIR` | Optional: let the backend serve the built site too (a quick look without nginx). |

`frontend/.env.local` (see `frontend/.env.example`): `API_URL` (where the build reads content from) and
`NEXT_PUBLIC_API_URL` (where pages in the browser send requests; `/api` on the server).

## Commands

| Where | Command | What it does |
|---|---|---|
| `backend/` | `python -m scripts.seed` | Load the content into an empty database. |
| `backend/` | `python -m scripts.seed --reset` | Put the original cities, courses, notes and wording back (leads and admin are kept). |
| `backend/` | `python -m scripts.create_admin [--reset]` | Create the admin, or replace it. |
| `backend/` | `pip install -r requirements-dev.txt && pytest` | Run the API tests. |
| `frontend/` | `npm run dev` | Development server with live reload. |
| `frontend/` | `npm run build` | Sync content from the backend and write the site to `out/`. |
| root | `bash deploy/publish.sh` | Build and switch the live site (what the Publish button runs). |

## What has been tested, and what has not

- Every one of the 3,470 pages built by the React frontend was compared with the earlier static version of the
  site: title, description, canonical address, robots tag, schema.org data and the full text of the page all match
  (the only differences are the six places that show the new email address).
- The API tests (`backend/tests/`) pass. They run on **mongomock**, an in-memory stand-in for MongoDB.
- The site, the demo form, the whole admin panel and Publish were driven in a real browser against that same stand-in.
- **Not yet done: a run against a real MongoDB server.** The code uses only everyday MongoDB operations (find, insert,
  update, delete, count, indexes), but the first start on your server is the first real one. Step 3 above ends with a
  health check for that reason; also open `/api/public/site-data` once and confirm it lists the cities.

## Search engines

- Each page has one `<h1>`, its own title and description, a canonical tag, and schema.org data (organisation and
  teacher, Course, Service with the area served, breadcrumbs, FAQ).
- `sitemap.xml` is an index of 15 sitemaps (main pages + one per city). They are rebuilt on every publish from the
  pages that actually exist. `robots.txt` keeps `/admin/` and `/api/` out.
- **Search Console:** the property `https://physicsteach.com/` has been added and is verified by the file
  `frontend/public/google9990a932c8f3fa4e.html` (keep it). After the next publish press Verify in Search Console.
  (The HTML-tag method also works: paste the code under Contact details > Google Search Console code and publish.) Submit `https://physicsteach.com/sitemap.xml`. (A Domain property verified by a DNS record
  also works and needs nothing on the site.)
- **Google Analytics (GA4):** the property "physicsteach.com" exists (Measurement ID `G-EFLG4P7B6Y`, set in
  `frontend/.env.production`), so the tag is on every page after the next publish. To use a different property, paste
  its `G-…` ID under Contact details > Google Analytics ID and press Publish; the admin value wins. Besides page views,
  the site then sends three events: `generate_lead` (demo form sent), `click_call` and `click_whatsapp`. Mark
  `generate_lead` as a key event in Analytics to count enquiries.
- **Blog:** posts are written in the admin panel (Blog) in plain text with a few marks for headings, lists, tips,
  formulas and links; the editor shows them. A post appears on the site after it is marked Published and the site is
  published. Five starter posts are added to the database the first time the backend starts with this version.
- **Launching in stages (recommended for a new domain):** a new domain that opens 3,400 location pages on day one
  usually sees most of them "Crawled - currently not indexed", and Google's spam policies name mass location pages as a
  risk. `frontend/src/lib/config.js` has `NOINDEX_TIERS`; list `"locality"` and `"locality-course"` there to launch
  with the 232 strongest pages, then remove them step by step as pages get indexed. Held-back pages still work for
  visitors; they carry `noindex` and stay out of the sitemaps.

| Type of page | Count | Example |
|---|---|---|
| Main pages | 9 | `/`, `/online-physics-classes/`, `/about-sr-sir/` |
| Courses | 12 | `/courses/iit-jee-physics/` |
| Chapter notes (Class 9-12) | 42 | `/physics-notes/class-11/laws-of-motion/` |
| Blog (list + posts) | 6 to start | `/blog/how-to-solve-physics-numericals/` |
| Cities + list | 15 | `/physics-teacher-in-pune/` |
| Online classes by city | 14 | `/online-physics-classes-in-noida/` |
| Course in a city | 140 | `/physics-teacher-in-mumbai/mht-cet-physics/` |
| Areas | 446 | `/physics-teacher-in-delhi/dwarka/` |
| Course in an area | 2,792 | `/physics-teacher-in-bangalore/koramangala/neet-physics/` |

## Confirm with SR Sir before launch

- **Email.** The site now shows `info@physicsteach.com`. Make sure that mailbox exists and is read.
- **Photos.** The teacher, student and parent are illustrations. Two real photos of SR Sir (a portrait, and a standing
  cut-out for the blackboard) will do more for the site than any design change. Copy them into
  `frontend/public/assets/img/`, write their names under Contact details > Photos of SR Sir, and publish.
- **WhatsApp number.** +91 72778 55421 is used for calls and WhatsApp. Change it under Contact details if WhatsApp is on another number.
- **Demo class.** Buttons say "Book a demo class". If the demo is free, change the button text under Contact details.
- **Online class details.** The site does not name the app (Zoom, Google Meet), say whether recordings are shared, or
  mention an offline batch in Patna. It also does not say whether classes are in English, Hindi or both.
- **State exam and Olympiad pages.** Added because they use the same Class 11-12 physics. Hide either course under Courses if he does not teach it.
- **Testimonials and results.** None are on the site. Add real ones, with permission, when you have them.
- **Chapter notes and exam facts.** 37 chapters carry his name, and exam patterns change each season. A read-through by him is worth it.
- **Blog posts.** The five starter posts are published under the site's name, not his. Ask him to read them, and put
  his name in the Author box of any post he has checked or written.

## Fonts

Gabarito, Hind and Kalam, all under the SIL Open Font License, served from `frontend/public/assets/fonts/`.
