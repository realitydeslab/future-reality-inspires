#!/usr/bin/env python3
"""Find the live URL of a page on a site: scans sitemap(s) and the pages' links for keyword matches.
Usage: python3 tools/findurl.py <site root> <keyword> [<keyword> ...]   (all keywords must appear in the URL or link text)"""
import re, sys, urllib.parse
sys.path.insert(0, __import__("os").path.dirname(__file__))
from check_media import _open

def get(u):
    try:
        with _open(u, timeout=25, tries=1) as r:
            return r.read(3_000_000).decode("utf-8", "replace"), r.geturl()
    except Exception as e:
        return "", ""

root, kws = sys.argv[1].rstrip("/"), [k.lower() for k in sys.argv[2:]]
seen, links = set(), {}
pages = [root + "/", root + "/sitemap.xml", root + "/sitemap_index.xml", root + "/wp-sitemap.xml"] + [root + "/" + p for p in ("projects", "work", "works", "portfolio", "index.php/work", "content/projects")]
i = 0
while i < len(pages) and i < 40:
    u = pages[i]; i += 1
    if u in seen: continue
    seen.add(u)
    body, final = get(u)
    if not body: continue
    for loc in re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", body):
        if loc.endswith(".xml"): pages.append(loc)
        else: links.setdefault(loc, "")
    for href, txt in re.findall(r'<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', body, re.S):
        full = urllib.parse.urljoin(final, href)
        if urllib.parse.urlparse(full).netloc.replace("www.", "") == urllib.parse.urlparse(root).netloc.replace("www.", ""):
            links.setdefault(full, re.sub(r"<[^>]+>|\s+", " ", txt).strip()[:80])
hits = [(l, t) for l, t in links.items() if all(k in (l + " " + t).lower() for k in kws)]
for l, t in hits[:10]: print(l, "|", t)
if not hits: print("NO HIT; scanned", len(links), "links")
