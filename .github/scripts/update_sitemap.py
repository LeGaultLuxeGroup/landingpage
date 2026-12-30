"""Add any indexable page missing from sitemap.xml. Never touches existing entries
except to drop pages whose file is gone or that now redirect."""
import glob, json, re
from html.parser import HTMLParser

BASE = "https://legaultluxegroup.com/"

class Head(HTMLParser):
    canonical = None
    noindex = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "link" and (a.get("rel") or "").lower() == "canonical":
            self.canonical = self.canonical or a.get("href")
        if tag == "meta" and (a.get("name") or "").lower() in ("robots", "googlebot"):
            self.noindex |= "noindex" in (a.get("content") or "").lower()

redirects = {r["source"].strip("/") for r in json.load(open("vercel.json")).get("redirects", [])}
wanted, problems = set(), []
for f in sorted(glob.glob("*.html")):
    slug = "" if f == "index.html" else f[:-5]
    h = Head(); h.feed(open(f, encoding="utf-8").read())
    if h.noindex or (slug and slug in redirects):
        continue
    if h.canonical != BASE + slug:
        problems.append(f"{f}: canonical is {h.canonical!r}, expected {BASE + slug!r}")
        if h.canonical:
            continue  # deliberately points elsewhere: not a sitemap page
    wanted.add(BASE + slug)

s = open("sitemap.xml", encoding="utf-8").read()
have = set(re.findall(r"<loc>\s*(.*?)\s*</loc>", s))
for u in sorted(have - wanted):
    s = re.sub(r"[ \t]*<url>\s*<loc>\s*%s\s*</loc>.*?</url>\n?" % re.escape(u), "", s, flags=re.S)
    print("removed", u)
new = sorted(wanted - have)
s = s.replace("</urlset>", "".join(
    f"  <url>\n    <loc>{u}</loc>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n"
    for u in new) + "</urlset>")
for u in new: print("added", u)
open("sitemap.xml", "w", encoding="utf-8").write(s)
for p in problems: print("::warning::" + p)
