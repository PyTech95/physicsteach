#!/usr/bin/env python3
"""Build the PhysicsTeach site.

    python3 generator/build.py                 -> full site in ./site (upload this folder)
    python3 generator/build.py --local         -> same site with relative links, opens from disk without a server
    python3 generator/build.py --preview       -> ~200-page sample with relative links (for sharing a quick look)

Needs only Python 3.8+. No packages to install.
"""
import argparse, hashlib, json, os, re, shutil, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import core                                   # noqa: E402
import pages                                  # noqa: E402
from core import CTX, PAGES, SITE, TODAY, layout, hero, sec, links   # noqa: E402
from config import NOINDEX_TIERS, CITY_LEVEL_COURSES                 # noqa: E402
from data_cities import CITIES                                       # noqa: E402
import panel                                                         # noqa: E402

TAGS = re.compile(r"<[^>]+>")
WORD = re.compile(r"[A-Za-z0-9'’+-]+")
CITY_NAMES = [""] + [c["name"] for c in CITIES]
CITY_BY_SLUG = {c["slug"]: i + 1 for i, c in enumerate(CITIES)}


def city_index(path):
    first = path.strip("/").split("/")[0]
    for prefix in ("physics-teacher-in-", "online-physics-classes-in-"):
        if first.startswith(prefix):
            return CITY_BY_SLUG.get(first[len(prefix):], 0)
    return 0


def write(out, rel, content):
    full = os.path.join(out, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return len(content.encode("utf-8"))


def preview_set():
    """A small, representative sample: every page type, all four focus cities."""
    s = {p for p, d in PAGES.items() if d["tier"] in ("core", "course", "city")}
    s |= {p for p, d in PAGES.items() if d["tier"] == "notes" and (p.count("/") < 4 or "/class-11/" in p)}
    s |= {"/physics-notes/class-12/current-electricity/", "/physics-notes/class-10/electricity/", "/physics-notes/class-9/motion/"}
    for c in CITIES:
        first = c["zones"][0]["areas"][0]
        s.add(pages.area_path(c, first))
        if c["focus"]:
            for cs in ("iit-jee-physics", "neet-physics", "state-cet"):
                if cs in CITY_LEVEL_COURSES:
                    s.add(pages.cc_path(c, cs))
            for a in [z["areas"][0] for z in c["zones"][1:3]]:
                s.add(pages.area_path(c, a))
            for cs in pages.area_courses(c):
                s.add(pages.ac_path(c, first, cs))
    return s


def sitemap_xml(urls):
    body = "".join("<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n" % (SITE["base"], p, TODAY) for p in urls)
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % body


def write_sitemaps(out):
    groups = {"main": []}
    for c in CITIES:
        groups[c["slug"]] = []
    for path, p in PAGES.items():
        if p["noindex"] or p["tier"] in NOINDEX_TIERS:
            continue
        key = "main"
        if path.startswith("/physics-teacher-in-"):
            key = path.split("/")[1][len("physics-teacher-in-"):]
        groups[key].append(path)
    names = []
    for key, urls in groups.items():
        if not urls:
            continue
        name = "sitemap-%s.xml" % key
        write(out, name, sitemap_xml(urls))
        names.append((name, len(urls)))
    index = "".join("<sitemap><loc>%s/%s</loc><lastmod>%s</lastmod></sitemap>\n" % (SITE["base"], n, TODAY) for n, _ in names)
    write(out, "sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</sitemapindex>\n' % index)
    return names


HTACCESS = """# PhysicsTeach - Apache settings (GoDaddy cPanel, most shared hosting)
Options -Indexes
ErrorDocument 404 /404.html

<IfModule mod_rewrite.c>
RewriteEngine On
# One address only: https, no www
RewriteCond %{HTTPS} off [OR]
RewriteCond %{HTTP_HOST} ^www\\. [NC]
RewriteRule ^ https://__HOST__%{REQUEST_URI} [L,R=301]
</IfModule>

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json application/xml image/svg+xml
</IfModule>

<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType text/html "access plus 1 hour"
ExpiresByType text/css "access plus 1 year"
ExpiresByType application/javascript "access plus 1 year"
ExpiresByType font/woff2 "access plus 1 year"
ExpiresByType image/svg+xml "access plus 1 year"
ExpiresByType image/png "access plus 1 year"
</IfModule>

<IfModule mod_headers.c>
Header set X-Content-Type-Options "nosniff"
Header set Referrer-Policy "strict-origin-when-cross-origin"
</IfModule>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="")
    ap.add_argument("--preview", action="store_true", help="sample of ~200 pages with relative links")
    ap.add_argument("--local", action="store_true", help="full site with relative links (opens from disk)")
    ap.add_argument("--report", default="", help="write the build report to this file and leave the project folder untouched "
                                                 "(used by the admin panel when it rebuilds the site)")
    args = ap.parse_args()
    out = args.out or os.path.join(ROOT, "preview" if args.preview else ("site-local" if args.local else "site"))
    t0 = time.time()

    CTX["preview"] = args.preview or args.local
    h = hashlib.md5()
    for rel in ("css/site.css", "js/app.js"):
        with open(os.path.join(HERE, "assets", rel), "rb") as f:
            h.update(f.read())
    CTX["ver"] = h.hexdigest()[:8]

    pages.register_all(preview=args.preview)
    CTX["pset"] = (preview_set() | {"/not-in-preview/"}) if args.preview else set(PAGES)

    if os.path.isdir(out):
        shutil.rmtree(out)
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(out, "assets"))

    sizes, tiers, titles, descs, inventory = [], {}, {}, {}, []
    for path, p in PAGES.items():
        if path not in CTX["pset"]:
            continue
        CTX["cur"] = path
        main_html, schema = p["build"]()
        sizes.append(write(out, path.strip("/") + ("/" if path.strip("/") else "") + "index.html", layout(p, main_html, schema)))
        tiers[p["tier"]] = tiers.get(p["tier"], 0) + 1
        inventory.append([path, p["title"], panel.TYPES.index(p["tier"]), city_index(path),
                          len(WORD.findall(TAGS.sub(" ", main_html)))])
        titles.setdefault(p["title"], []).append(path)
        descs.setdefault(p["desc"], []).append(path)

    maps = []
    if not CTX["preview"]:
        CTX["cur"] = "/"
        p404 = dict(path="/404.html", tier="core", title="Page not found | %s" % SITE["brand"],
                    desc="This page could not be found.", crumbs=[], here="", nav=None, noindex=True)
        body = hero("That page is not here", "The link may be old or mistyped. These will get you back on track.", buttons=False) + sec(
            links([("Home", "/"), ("Courses", "/courses/"), ("Chapter notes", "/physics-notes/"),
                   ("Cities", "/physics-teacher-near-me/"), ("Contact", "/contact/")]))
        write(out, "404.html", layout(p404, body, []))
        maps = write_sitemaps(out)
        write(out, "robots.txt", "User-agent: *\nAllow: /\nDisallow: /panel/\nDisallow: /admin/\nDisallow: /api/\n\nSitemap: %s/sitemap.xml\n" % SITE["base"])
        write(out, "panel/index.html", panel.render(inventory, CITY_NAMES, "", "Open any page from its title."))
        if not args.report:
            write(ROOT, "pages-panel.html", panel.render(
                inventory, CITY_NAMES, SITE["base"], "Links open on %s once the site is live." % SITE["base"].split("//")[1]))
        write(out, ".htaccess", HTACCESS.replace("__HOST__", SITE["base"].split("//")[1]))

    dup_t = {k: v for k, v in titles.items() if len(v) > 1}
    dup_d = {k: v for k, v in descs.items() if len(v) > 1}
    report = dict(built=TODAY, pages=len(sizes), by_tier=tiers, avg_kb=round(sum(sizes) / len(sizes) / 1024, 1),
                  total_mb=round(sum(sizes) / 1024 / 1024, 1), sitemaps=maps,
                  duplicate_titles=len(dup_t), duplicate_descriptions=len(dup_d), seconds=round(time.time() - t0, 1))
    if args.report:
        with open(args.report, "w") as f:
            json.dump(report, f, indent=2)
    elif not CTX["preview"]:
        with open(os.path.join(ROOT, "build-report.json"), "w") as f:
            json.dump(report, f, indent=2)
    print(json.dumps(report, indent=2))
    if dup_t or dup_d:
        print("WARNING: duplicates found", list(dup_t.items())[:3], list(dup_d.items())[:3])


if __name__ == "__main__":
    main()
