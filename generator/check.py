#!/usr/bin/env python3
"""Checks the built site in ./site. Run after build.py:  python3 generator/check.py

Verifies: every internal link resolves, one <h1> per page, unique titles /
descriptions / h1s, canonical tags, valid JSON-LD, sitemap coverage, and
reports how similar the location pages are to each other.
"""
import json, os, re, sys, random
from collections import Counter

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site")
BASE = "https://physicsteach.com"

pages = {}
for d, _, files in os.walk(ROOT):
    if "index.html" in files:
        rel = os.path.relpath(d, ROOT)
        path = "/" if rel == "." else "/" + rel.replace(os.sep, "/") + "/"
        if path == "/panel/":          # the pages panel is a tool, not a site page
            continue
        pages[path] = open(os.path.join(d, "index.html"), encoding="utf-8").read()

problems = []
titles, descs, h1s, words = Counter(), Counter(), Counter(), {}
tlen, dlen = [], []
TAG = re.compile(r"<[^>]+>")
for path, html in pages.items():
    t = re.search(r"<title>(.*?)</title>", html).group(1)
    d = re.search(r'<meta name="description" content="(.*?)">', html).group(1)
    h = [TAG.sub("", x) for x in re.findall(r"<h1>(.*?)</h1>", html)]
    titles[t] += 1; descs[d] += 1; tlen.append(len(t)); dlen.append(len(d))
    if len(h) != 1:
        problems.append("%s has %d h1" % (path, len(h)))
    else:
        h1s[h[0]] += 1
    can = re.search(r'<link rel="canonical" href="(.*?)">', html).group(1)
    if can != BASE + path:
        problems.append("%s canonical is %s" % (path, can))
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            json.loads(block)
        except Exception as e:
            problems.append("%s bad JSON-LD: %s" % (path, e))
    for href in re.findall(r'href="([^"]+)"', html):
        if href.startswith(("http", "mailto:", "tel:", "#")):
            continue
        target = href.split("?")[0].split("#")[0]
        if target.startswith("/assets/"):
            if not os.path.exists(os.path.join(ROOT, target.lstrip("/"))):
                problems.append("%s -> missing asset %s" % (path, target))
        elif target not in pages:
            problems.append("%s -> broken link %s" % (path, target))
    if 'href="#book"' in html and 'id="book"' not in html:
        problems.append("%s links to #book but has no form" % path)
    if re.search(r"%\(|%s|\bNone\b|\{\w+\}", TAG.sub(" ", html.split("</head>")[1])):
        problems.append("%s has leftover template text" % path)
    main = html.split('<main id="main">')[1].split("</main>")[0]
    words[path] = re.findall(r"[A-Za-z0-9'’+-]+", TAG.sub(" ", main))

# sitemaps
sm = set()
for f in os.listdir(ROOT):
    if f.startswith("sitemap-") and f.endswith(".xml"):
        sm.update(re.findall(r"<loc>(.*?)</loc>", open(os.path.join(ROOT, f)).read()))
missing = [p for p in pages if BASE + p not in sm]
extra = [u for u in sm if u[len(BASE):] not in pages]


def shingles(ws, n=5):
    return {" ".join(ws[i:i + n]) for i in range(len(ws) - n + 1)}


def sim(a, b):
    A, B = shingles(words[a]), shingles(words[b])
    return len(A & B) / max(1, len(A | B))


random.seed(7)
lc = [p for p in pages if p.count("/") == 4 and p.startswith("/physics-teacher-in-")]
same_course_same_city, same_course_other_city, same_area_other_course = [], [], []
for _ in range(400):
    a = random.choice(lc)
    city, area, course = a.strip("/").split("/")
    sib = [p for p in lc if p != a and p.startswith("/%s/" % city) and p.endswith("/%s/" % course)]
    oth = [p for p in lc if not p.startswith("/%s/" % city) and p.endswith("/%s/" % course)]
    crs = [p for p in lc if p != a and p.startswith("/%s/%s/" % (city, area))]
    if sib: same_course_same_city.append(sim(a, random.choice(sib)))
    if oth: same_course_other_city.append(sim(a, random.choice(oth)))
    if crs: same_area_other_course.append(sim(a, random.choice(crs)))
avg = lambda xs: round(100 * sum(xs) / max(1, len(xs)))
wc = sorted(len(w) for w in words.values())

print("pages:", len(pages))
print("words per page: min %d, median %d, max %d" % (wc[0], wc[len(wc) // 2], wc[-1]))
print("title length: median %d, max %d, over 70 chars: %d" % (sorted(tlen)[len(tlen) // 2], max(tlen), sum(1 for x in tlen if x > 70)))
print("description length: min %d, median %d, max %d" % (min(dlen), sorted(dlen)[len(dlen) // 2], max(dlen)))
print("duplicate titles: %d | duplicate descriptions: %d | duplicate h1: %d" % (
    sum(1 for v in titles.values() if v > 1), sum(1 for v in descs.values() if v > 1), sum(1 for v in h1s.values() if v > 1)))
print("sitemap: %d urls, %d pages missing, %d stale" % (len(sm), len(missing), len(extra)))
print("text overlap between location pages (5-word shingles, 100%% = identical):")
print("  same course, two areas of one city: %d%%" % avg(same_course_same_city))
print("  same course, two different cities:  %d%%" % avg(same_course_other_city))
print("  same area, two different courses:   %d%%" % avg(same_area_other_course))
print("problems:", len(problems))
for p in problems[:25]:
    print("  -", p)
sys.exit(1 if problems else 0)
