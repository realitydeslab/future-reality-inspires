#!/usr/bin/env python3
"""Turn the curated source lists (data/src/*.py) into research batches (data/raw/<field>.json).

Each source file sets FIELD and calls W(...) / O(...) (see data/src/_w.py). For every work this script
checks the record against an authoritative source and looks for an allowed image:

- the link must load (or the DOI / arXiv id resolves; build_data.py re-verifies DOI, arXiv and videos);
- books and fiction: Open Library search by title + author → first publication year, work page, cover;
- `wiki="Title"`: English Wikipedia → Wikidata (year, P18 image on Commons with its licence);
- `og=True` (default for projects, artefacts, exhibitions, games, organisations): og:image of the work's own page;
- `yt="query|channel"`: YouTube search, first hit whose channel contains <channel> (resolved id is cached).

Problems (title mismatch, dead link, year off by more than 1, no match) go to data/enrich_report.json for the curator.
People (PEOPLE in a source file) are checked against English Wikipedia / Wikidata: the page must be a human whose birth and
death years match; the Commons portrait is used only then. Milestones (EVENTS) have their url / wiki page checked.
Concepts, distinctions and models are passed through; build_data.py checks their references.

Several fields can be enriched at the same time by different processes: each field has its own cache shard
(data/cache/enrich-<field>.json, layered over the read-only v1 cache data/enrich_cache.json) and its own report
(data/reports/<field>.json), and requests to Wikipedia, Open Library, Crossref and YouTube are throttled across processes.
Usage: python3 tools/enrich.py <field> [field ...] [--recheck]
"""
import html as htmllib
import importlib.util
import json
import re
import sys
import fcntl
import signal
import os
import time
import urllib.parse
from collections import ChainMap
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check_media import _open, check_page  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC, RAW, ORGS = ROOT / "data" / "src", ROOT / "data" / "raw", ROOT / "data" / "orgs"
CACHE = ROOT / "data" / "enrich_cache.json"  # v1 cache: read-only base layer
CACHE_DIR = ROOT / "data" / "cache"
REPORT_DIR = ROOT / "data" / "reports"


def throttle(host: str, gap: float) -> None:
    """At most one request per `gap` seconds to `host`, across all enrich processes on this machine."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    with open(CACHE_DIR / f".throttle-{host}", "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try:
            f.seek(0)
            try:
                last = float(f.read() or 0)
            except ValueError:
                last = 0.0
            wait = last + gap - time.time()
            if wait > 0:
                time.sleep(wait)
            f.seek(0)
            f.truncate()
            f.write(str(time.time()))
            f.flush()
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)


def write_atomic(path: Path, text_: str) -> None:
    tmp = path.with_suffix(path.suffix + f".tmp{os.getpid()}")
    tmp.write_text(text_)
    os.replace(tmp, path)

TODAY = time.strftime("%Y-%m-%d")
OG_KINDS = {"project", "artefact", "exhibition", "game", "organisation", "video", "event", "method", "policy", "journal"}
BOOKISH = {"book", "fiction", "theory"}


def norm(s: str) -> str:
    s = htmllib.unescape(s or "").lower()
    s = re.sub(r"[‘’'`]", "", s)
    return re.sub(r"[^a-z0-9一-鿿 ]+", " ", s).strip()


def similar(a: str, b: str) -> float:
    a, b = norm(a), norm(b)
    if not a or not b:
        return 0.0
    if a in b or b in a:
        return 1.0
    a1, b1 = a.split(":")[0], b.split(":")[0]
    return max(SequenceMatcher(None, a, b).ratio(), SequenceMatcher(None, norm(a1), norm(b1)).ratio())


def jget(url: str, headers: dict | None = None):
    with _open(url, headers, timeout=40) as r:
        return json.loads(r.read())


def text(url: str, limit: int = 600_000) -> tuple[str, str, int]:
    with _open(url, {"Accept-Language": "en"}, timeout=40) as r:
        return r.read(limit).decode("utf-8", "replace"), r.geturl(), r.status


# ---------- sources ----------
def wayback(url: str) -> dict:
    try:
        d = jget("https://archive.org/wayback/available?url=" + urllib.parse.quote(url, safe=""))
        snap = d.get("archived_snapshots", {}).get("closest") or {}
        if snap.get("available") and str(snap.get("status")) == "200":
            return {"ok": True, "url": snap["url"].replace("http://web.archive.org", "https://web.archive.org"), "timestamp": snap.get("timestamp")}
        return {"ok": False, "_final": True, "error": "no snapshot"}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "error": str(e)}


def related(w: dict, pinfo: dict) -> bool:
    """Does the loaded page look like it is about this work (guards against squatted domains and wrong pages)?"""
    hay = norm(" ".join(pinfo.get(k) or "" for k in ("title", "og_title", "site_name", "body")))
    toks = {t for t in norm(w["title"]).split() if len(t) >= 5} | {t for t in norm(w.get("authors", "")).split() if len(t) >= 5} | {t for t in norm(w.get("venue", "")).split() if len(t) >= 5}
    return not toks or any(t in hay for t in toks)


def page_info(url: str) -> dict:
    """Load a page: status, final url, title, og:image (absolute)."""
    try:
        body, final, status = text(url)
    except Exception as e:  # noqa: BLE001
        res = check_page(url)
        return {"ok": False, "error": res.get("error") or str(e), "bot_wall": res.get("bot_wall", False)}
    t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    metas = {}
    for m in re.finditer(r"<meta\s+[^>]*>", body, re.I):
        tag = m.group(0)
        k = re.search(r'(?:property|name)\s*=\s*["\']([^"\']+)["\']', tag, re.I)
        v = re.search(r'content\s*=\s*["\']([^"\']*)["\']', tag, re.I)
        if k and v:
            metas.setdefault(k.group(1).lower(), htmllib.unescape(v.group(1)))
    og = metas.get("og:image") or metas.get("og:image:url") or metas.get("twitter:image") or metas.get("twitter:image:src") or ""
    if og:
        # repair malformed og:image values some sites publish
        m2 = re.search(r"https?://.*(https?://.+)$", og)
        if m2:  # "https://hosthttps://host//x.jpg"
            og = m2.group(1)
        host = urllib.parse.urlsplit(final).netloc
        if host and og.startswith(host + "/"):  # "www.host/static/x.png" without scheme
            og = "https://" + og
        og = urllib.parse.urljoin(final, og)
        og = re.sub(r"(?<!:)//+", "/", og)
    imgs = []
    for m in re.finditer(r"<img\b[^>]*>", body[:600_000], re.I):
        tag = m.group(0)
        src = re.search(r'\b(?:data-src|src)\s*=\s*["\']([^"\']+)["\']', tag, re.I)
        if not src or src.group(1).startswith("data:"):
            continue
        u = urllib.parse.urljoin(final, htmllib.unescape(src.group(1)))
        if re.search(r"(?i)logo|icon|sprite|avatar|spacer|pixel|badge|button|banner|\.svg|\.gif|wayback|archive\.org/static|gravatar|emoji|/flags?/", u):
            continue
        wd = re.search(r'width\s*=\s*["\']?(\d+)', tag)
        if wd and int(wd.group(1)) < 200:
            continue
        imgs.append(u)
        if len(imgs) >= 6:
            break
    plain = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", body[:300_000], flags=re.S | re.I)
    return {"ok": status < 400, "status": status, "final_url": final, "og_image": og, "imgs": imgs, "body": re.sub(r"\s+", " ", plain)[:20000],
            "title": htmllib.unescape(re.sub(r"\s+", " ", t.group(1))).strip()[:220] if t else "",
            "og_title": metas.get("og:title", ""), "site_name": metas.get("og:site_name", "")}


def surname_of(author: str) -> str:
    a = re.sub(r"\(.*?\)|\bet al\.?|\beds?\.", "", author or "")
    a = re.split(r",| and | & |;", a)[0].strip()
    parts = a.split()
    return parts[-1] if parts else ""


def _fold(x: str) -> str:
    import unicodedata
    return unicodedata.normalize("NFKD", x or "").encode("ascii", "ignore").decode().lower()


def _ol_pick(docs: list, title: str, surname: str):
    best, score = None, 0.0
    main = re.split(r"[:(]", title)[0]
    for doc in docs:
        s = similar(re.sub(r"^(the|a|an) ", "", norm(doc.get("title", ""))), re.sub(r"^(the|a|an) ", "", norm(main)))
        if surname and not any(_fold(surname) in _fold(a) for a in doc.get("author_name", [])):
            s -= 0.4
        s += min(doc.get("edition_count", 0), 40) / 400
        if doc.get("cover_i"):
            s += 0.02
        if s > score:
            best, score = doc, s
    return best, score


def openlibrary(title: str, author: str) -> dict:
    surname = surname_of(author)
    main = re.split(r"[:(]", title)[0].strip()
    fields = "key,title,subtitle,author_name,first_publish_year,cover_i,publisher,isbn,edition_count"
    queries = [{"title": main, **({"author": surname} if surname else {})}, {"q": f"{re.sub(r'^(The|A|An) ', '', main)} {surname}".strip()}]
    docs, best, score = [], None, 0.0
    for q in queries:
        try:
            throttle("openlibrary", 0.4)
            d = jget("https://openlibrary.org/search.json?" + urllib.parse.urlencode({**q, "limit": "10", "fields": fields}))
        except Exception as e:  # noqa: BLE001
            return {"ok": False, "error": str(e)}
        docs = d.get("docs", [])
        best, score = _ol_pick(docs, title, surname)
        if best and score >= 0.75:
            break
    if not best or score < 0.75:
        return {"ok": False, "error": "no Open Library match", "candidates": [(x.get("title"), x.get("author_name"), x.get("first_publish_year")) for x in docs[:3]]}
    return {"ok": True, "title": best.get("title"), "authors": best.get("author_name", [])[:4], "year": best.get("first_publish_year"),
            "url": f"https://openlibrary.org{best['key']}", "cover_i": best.get("cover_i"), "score": round(score, 2)}


def crossref_find(title: str, author: str, year) -> dict:
    """Find a DOI by title (+ first author surname); accept only a close title match within ±1 year."""
    surname = surname_of(author)
    q = {"query.bibliographic": title, "rows": "6"}
    if surname:
        q["query.author"] = surname
    try:
        throttle("crossref", 0.2)
        d = jget("https://api.crossref.org/works?" + urllib.parse.urlencode(q))
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "error": str(e)}
    for it in d["message"]["items"]:
        t = (it.get("title") or [""])[0]
        y = next((it[k]["date-parts"][0][0] for k in ("published-print", "published-online", "issued") if it.get(k, {}).get("date-parts", [[None]])[0][0]), None)
        if similar(t, title) >= 0.92 and (not year or not y or abs(y - year) <= 1):
            return {"ok": True, "doi": it["DOI"].lower(), "title": t, "year": y, "venue": (it.get("container-title") or [""])[0], "type": it.get("type")}
    return {"ok": False, "_final": True, "error": "no Crossref match", "candidates": [((x.get("title") or [""])[0][:80], x.get("DOI")) for x in d["message"]["items"][:3]]}


def commons_meta(filename: str) -> dict:
    fn = filename.replace(" ", "_")
    d = jget("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(
        {"action": "query", "titles": f"File:{fn}", "prop": "imageinfo", "iiprop": "url|extmetadata|size", "iiurlwidth": "1200", "format": "json"}))
    page = next(iter(d["query"]["pages"].values()))
    ii = (page.get("imageinfo") or [{}])[0]
    md = ii.get("extmetadata", {})
    g = lambda k: re.sub(r"<[^>]+>", "", htmllib.unescape(md.get(k, {}).get("value", ""))).strip()  # noqa: E731
    return {"url": ii.get("thumburl") or ii.get("url"), "page": ii.get("descriptionurl"), "licence": g("LicenseShortName"),
            "artist": g("Artist")[:120], "nonfree": g("NonFree"), "w": ii.get("width"), "h": ii.get("height")}


import threading
_WLOCK = threading.Lock()


def wiki(title: str) -> dict:
    with _WLOCK:
        throttle("wikimedia", 0.35)
        return _wiki(title)


def _wiki(title: str) -> dict:
    lang = "en"
    m = re.match(r"^([a-z]{2,3}):(.+)$", title)
    if m and m.group(1) in {"zh", "ja", "fr", "de", "it", "es", "ru", "ko", "pt", "nl", "pl", "sv", "fi"}:
        lang, title = m.group(1), m.group(2)
    try:
        d = jget(f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(
            {"action": "query", "titles": title, "prop": "pageprops|info", "inprop": "url", "redirects": "1", "format": "json"}))
        page = next(iter(d["query"]["pages"].values()))
        if "missing" in page:
            return {"ok": False, "error": "no such Wikipedia page"}
        qid = page.get("pageprops", {}).get("wikibase_item")
        res = {"ok": True, "title": page["title"], "url": page.get("fullurl"), "qid": qid,
               "description": page.get("pageprops", {}).get("wikibase-shortdesc", "")}
        if qid:
            ent = jget(f"https://www.wikidata.org/wiki/Special:EntityData/{qid}.json")["entities"][qid]
            cl = ent.get("claims", {})
            def val(p):
                return [c["mainsnak"].get("datavalue", {}).get("value") for c in cl.get(p, []) if c["mainsnak"].get("datavalue")]
            years = [int(v["time"][1:5]) for p in ("P577", "P571", "P1191", "P580") for v in val(p) if isinstance(v, dict) and v.get("time", "")[1:5].isdigit()]
            res["year"] = min(years) if years else None
            res["human"] = any((v or {}).get("id") == "Q5" for v in val("P31"))
            yr = lambda p_: next((int(v["time"][1:5]) * (-1 if v["time"].startswith("-") else 1) for v in val(p_) if isinstance(v, dict) and v.get("time", "")[1:5].isdigit()), None)  # noqa: E731
            res["born"], res["died"] = yr("P569"), yr("P570")
            img = (val("P18") or val("P154") or val("P3383") or [None])[0]
            if img:
                cm = commons_meta(img)
                if cm.get("url") and not cm.get("nonfree"):
                    res["image"] = cm
        return res
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "error": f"{type(e).__name__}: {e}"}


UA_YT = {"Accept-Language": "en"}


def youtube(spec: str) -> dict:
    """spec = "<query>|<channel substring>[|<channel2>...]" → first video whose channel matches."""
    q, *chans = spec.split("|")
    try:
        throttle("youtube", 1.0)
        body, _, _ = text("https://www.youtube.com/results?search_query=" + urllib.parse.quote(q), 3_000_000)
        m = re.search(r"var ytInitialData = (\{.*?\});</script>", body)
        data = json.loads(m.group(1))
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "error": f"{type(e).__name__}: {e}"}
    hits = []

    def walk(x):
        if isinstance(x, dict):
            if "videoRenderer" in x:
                v = x["videoRenderer"]
                hits.append({"id": v["videoId"], "title": "".join(r["text"] for r in v["title"]["runs"]),
                             "channel": "".join(r["text"] for r in v.get("ownerText", {}).get("runs", []))})
            for y in x.values():
                walk(y)
        elif isinstance(x, list):
            for y in x:
                walk(y)
    walk(data)
    for h in hits[:12]:
        if not chans or any(c.lower() in h["channel"].lower() for c in chans):
            return {"ok": True, **h, "url": f"https://www.youtube.com/watch?v={h['id']}"}
    return {"ok": False, "error": "no video from the expected channel", "candidates": hits[:4]}


# ---------- main ----------
def load_src(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(SRC))
    import _w
    _w._ids.clear(); _w._pids.clear(); _w._cids.clear()
    spec.loader.exec_module(mod)
    return mod


def cached(cache: dict, key: str, fn, *a, recheck=False):
    if not recheck and key in cache and (cache[key].get("ok") or cache[key].get("_final")):
        return cache[key]
    res = fn(*a)
    cache[key] = res
    return res


def enrich(w: dict, cache: dict, recheck: bool) -> tuple[dict, list]:
    probs, checks, images = [], [], list(w.pop("img", []) or [])
    hint = w.pop("_hint", {})
    kind = w["kind"]
    # 1. the main link
    url = w.get("source_url") or ""
    pinfo = {}
    if url and not hint.get("nolink"):
        pinfo = cached(cache, f"page:{url}", page_info, url, recheck=recheck)
        if not pinfo.get("ok") and not pinfo.get("bot_wall") and hint.get("wayback", True):
            wb = cached(cache, f"wb:{url}", wayback, url, recheck=recheck)
            if wb.get("ok"):
                pinfo = cached(cache, f"page:{wb['url']}", page_info, wb["url"], recheck=recheck)
                if pinfo.get("ok"):
                    probs.append({"what": "archived", "url": url, "archive": wb["url"]})
                    w["source_url"] = url = wb["url"]
                    checks.append("wayback")
        if pinfo.get("ok") and not related(w, pinfo) and not hint.get("expect") and not hint.get("trusted"):  # trusted: curator checked a JS-rendered page
            probs.append({"what": "page-unrelated", "url": url, "got": pinfo.get("title")})
            pinfo = {"ok": False}
        if pinfo.get("ok"):
            checks.append("page")
            if hint.get("expect") and not any(norm(hint["expect"]) in norm(pinfo.get(k, "")) for k in ("title", "og_title", "site_name")):
                probs.append({"what": "page-title", "url": url, "got": pinfo.get("title"), "expect": hint["expect"]})
        elif pinfo.get("bot_wall"):
            checks.append("page(bot-wall)")
        elif pinfo.get("error"):
            probs.append({"what": "dead-link", "url": url, "error": pinfo.get("error")})
    # 1b. papers without a DOI: look it up on Crossref
    if kind == "paper" and not (w.get("paper") or {}).get("doi") and not (w.get("paper") or {}).get("arxiv") and hint.get("cr", True):
        cr = cached(cache, f"cr:{w['title']}|{w.get('authors', '')}", crossref_find, w["title"], w.get("authors", ""), w.get("year"), recheck=recheck)
        if cr.get("ok"):
            w["paper"] = {"doi": cr["doi"], "arxiv": "", "venue": w.get("venue") or cr.get("venue"), "title": cr["title"], "url": f"https://doi.org/{cr['doi']}"}
            w["status"] = "peer-reviewed"
            checks.append("crossref")
        else:
            probs.append({"what": "crossref", "error": cr.get("error"), "candidates": cr.get("candidates")})
    # 2. bibliographic source for books
    ol = {}
    if hint.get("ol", kind in BOOKISH and not (w.get("paper") or {}).get("doi")):
        ol = cached(cache, f"ol:{w['title']}|{w.get('authors', '')}", openlibrary, hint.get("ol_title") or w["title"], w.get("authors", ""), recheck=recheck)
        if ol.get("ok"):
            checks.append("openlibrary")
            if ol.get("year") and w.get("year") and abs(ol["year"] - w["year"]) > 1 and not hint.get("year_ok"):
                probs.append({"what": "year", "mine": w["year"], "openlibrary": ol["year"], "ol": ol["url"]})
            if not url:
                w["source_url"] = ol["url"]
        else:
            probs.append({"what": "openlibrary", "error": ol.get("error"), "candidates": ol.get("candidates")})
    # 3. Wikipedia / Wikidata
    wk = {}
    if hint.get("wiki"):
        wk = cached(cache, f"wiki:{hint['wiki']}", wiki, hint["wiki"], recheck=recheck)
        if wk.get("ok") and similar(re.sub(r"\s*\(.*?\)", "", hint["wiki"]), re.sub(r"\s*\(.*?\)", "", wk.get("title", ""))) < 0.6:
            probs.append({"what": "wiki-mismatch", "asked": hint["wiki"], "got": wk.get("title")})
            wk = {}
        if wk.get("ok"):
            checks.append("wikipedia")
            if wk.get("year") and w.get("year") and abs(wk["year"] - w["year"]) > 1 and not hint.get("year_ok"):
                probs.append({"what": "year", "mine": w["year"], "wikidata": wk["year"], "wiki": wk["url"]})
            if not w.get("source_url"):
                w["source_url"] = wk["url"]
        else:
            probs.append({"what": "wiki", "error": wk.get("error"), "title": hint["wiki"]})
    # 4. video
    if hint.get("yt"):
        yt = cached(cache, f"yt:{hint['yt']}", youtube, hint["yt"], recheck=recheck)
        if yt.get("ok"):
            w["video"] = {"url": yt["url"], "credit": yt["channel"]}
        else:
            probs.append({"what": "youtube", "spec": hint["yt"], "error": yt.get("error"), "candidates": yt.get("candidates")})
    # 5. images, in order of preference
    owner = hint.get("owner") or pinfo.get("site_name") or re.sub(r"^www\.", "", urllib.parse.urlparse(re.sub(r"^https://web\.archive\.org/web/\d+/", "", url)).netloc)
    if hint.get("og", kind != "paper" and "doi.org/" not in url or kind in BOOKISH) and pinfo.get("og_image") and not re.search(r"logo|favicon|default|placeholder|/w110/", pinfo["og_image"], re.I):
        k = "cover" if kind in BOOKISH else "og"
        images.append({"url": pinfo["og_image"], "kind": k, "credit": f"© {owner}", "licence": f"© {owner}, from the {'publisher' if k == 'cover' else 'project'} page", "source": pinfo.get("final_url", url)})
    if not images and hint.get("pageimg", kind in OG_KINDS | {"film", "video", "essay"}) and pinfo.get("imgs") and not pinfo.get("og_image"):
        images.append({"url": pinfo["imgs"][0], "kind": "og", "credit": f"© {owner}", "licence": f"© {owner}, from the project page" + (" (archived)" if "web.archive.org" in url else ""), "source": pinfo.get("final_url", url)})
    if hint.get("commons", True) and wk.get("image") and (hint.get("logo") or not re.search(r"(?i)logo|wordmark|\.svg|signature|icon", wk["image"].get("page") or "")) and not wk.get("human"):
        cm = wk["image"]
        images.append({"url": cm["url"], "kind": "photo", "credit": (cm.get("artist") or "Wikimedia Commons")[:100], "licence": cm.get("licence") or "see Commons", "source": cm.get("page")})
    if hint.get("cover", kind in BOOKISH) and ol.get("cover_i"):
        images.append({"url": f"https://covers.openlibrary.org/b/id/{ol['cover_i']}-L.jpg", "kind": "cover",
                       "credit": f"Cover of {w['title']}" + (f" ({ol['year']})" if ol.get("year") else ""), "licence": "© the publisher; cover via Open Library", "source": ol["url"]})
    if hint.get("person"):
        pw = cached(cache, f"wiki:{hint['person']}", wiki, hint["person"], recheck=recheck)
        if pw.get("image"):
            cm = pw["image"]
            images.append({"url": cm["url"], "kind": "portrait", "credit": f"{pw['title']}, photo: " + (cm.get("artist") or "Wikimedia Commons")[:90], "licence": cm.get("licence") or "see Commons", "source": cm.get("page")})
        elif not pw.get("ok"):
            probs.append({"what": "person-wiki", "title": hint["person"], "error": pw.get("error")})
    if not images and not w.get("video") and not hint.get("person") and hint.get("autoperson", False) and w.get("authors"):
        name = re.sub(r"\(.*?\)|\bet al\.?", "", re.split(r",| and | & |;", w["authors"])[0]).strip()
        if len(name.split()) >= 2 and not re.search(r"(?i)univers|institut|foundation|commission|council|government|society|press|lab|studio|nasa|unesco|nesta|rand|gartner|shell|united|parliament|ministry|office|centre|center|project|elsevier|wiley|sage|emerald|springer", name):
            pw = cached(cache, f"wiki:{name}", wiki, name, recheck=recheck)
            desc = (pw.get("description") or "").lower()
            if pw.get("image") and pw.get("human") and re.search(r"futur|sociolog|philosoph|writer|author|design|scien|econom|artist|research|professor|academ|theor|historian|critic|novel|architect|psycholog|anthropolog|politic|engineer|scholar|film|journalist|poet|editor|strateg|planner|musician|curator|game", desc):
                cm = pw["image"]
                images.append({"url": cm["url"], "kind": "portrait", "credit": f"{pw['title']}, photo: " + (cm.get("artist") or "Wikimedia Commons")[:90], "licence": cm.get("licence") or "see Commons", "source": cm.get("page")})
    seen, imgs = set(), []
    for im in images:
        if im["url"] not in seen:
            seen.add(im["url"])
            imgs.append(im)
    w["images"] = imgs[:3]
    if hint.get("checked"):  # a check made by hand against a named authoritative page (see the source file comment)
        checks.append(hint["checked"])
    w["verified"] = (", ".join(checks) or "curator") + f" {TODAY}"
    w["_check"] = {"page_title": pinfo.get("title"), "ol": {k: ol.get(k) for k in ("title", "authors", "year", "url")} if ol.get("ok") else None,
                   "wiki": {k: wk.get(k) for k in ("title", "year", "description")} if wk.get("ok") else None}
    if not w["images"] and not w.get("video"):
        probs.append({"what": "no-visual"})
    return w, probs


def enrich_person(p: dict, cache, recheck: bool) -> tuple[dict, list]:
    """Check a person against Wikipedia/Wikidata; attach the Commons portrait only when the identity is confirmed."""
    hint, probs = p.pop("_hint", {}), []
    title = hint.get("wiki") or p["name"]
    wk = cached(cache, f"wikip:{title}", wiki, title, recheck=recheck)
    if wk.get("ok") and not wk.get("human"):
        probs.append({"what": "not-a-person", "asked": title, "got": wk.get("title"), "description": wk.get("description")})
        wk = {}
    if wk.get("ok"):
        same = True
        for k in ("born", "died"):
            mine, theirs = p.get(k), wk.get(k)
            if mine and theirs and abs(mine - theirs) > 1 and not hint.get("year_ok"):
                probs.append({"what": k, "mine": mine, "wikidata": theirs, "wiki": wk.get("url")})
                same = False
            elif theirs and not mine and k == "born":
                p[k] = theirs
            elif theirs and not mine and k == "died":
                p[k] = theirs
        confirmed = same and (bool(p.get("born") and wk.get("born")) or bool(hint.get("wiki")))
        p["wiki"], p["qid"] = wk.get("url"), wk.get("qid")
        if confirmed and wk.get("image") and hint.get("portrait", True) and not p.get("image"):
            cm = wk["image"]
            p["image"] = {"url": cm["url"], "kind": "portrait", "credit": f"{wk['title']}, photo: " + (cm.get("artist") or "Wikimedia Commons")[:90],
                          "licence": cm.get("licence") or "see Commons", "source": cm.get("page")}
        p["verified"] = ("wikipedia" if same else "curator") + f" {TODAY}"
    else:
        if wk.get("error") or not wk:
            probs.append({"what": "person-wiki", "title": title, "error": wk.get("error", "not a person page")})
        ok = False
        if p.get("url"):
            pi = cached(cache, f"page:{p['url']}", page_info, p["url"], recheck=recheck)
            ok = bool(pi.get("ok") or pi.get("bot_wall"))
            if not ok:
                probs.append({"what": "dead-link", "url": p["url"], "error": pi.get("error")})
        p["verified"] = (hint.get("checked") or ("page" if ok else "curator")) + f" {TODAY}"
    if not p.get("image"):
        probs.append({"what": "no-portrait"})
    return p, probs


def enrich_event(e: dict, cache, recheck: bool) -> tuple[dict, list]:
    hint, probs, checks = e.pop("_hint", {}), [], []
    if hint.get("wiki"):
        wk = cached(cache, f"wiki:{hint['wiki']}", wiki, hint["wiki"], recheck=recheck)
        if wk.get("ok"):
            checks.append("wikipedia")
            e.setdefault("url", wk.get("url"))
        else:
            probs.append({"what": "wiki", "title": hint["wiki"], "error": wk.get("error")})
    elif e.get("url"):
        pi = cached(cache, f"page:{e['url']}", page_info, e["url"], recheck=recheck)
        if pi.get("ok"):
            checks.append("page")
        elif pi.get("bot_wall"):
            checks.append("page(bot-wall)")
        else:
            probs.append({"what": "dead-link", "url": e["url"], "error": pi.get("error")})
    if hint.get("checked"):
        checks.append(hint["checked"])
    if not checks and not e.get("work"):
        probs.append({"what": "unsourced-milestone"})
    e["verified"] = (", ".join(checks) or ("work" if e.get("work") else "curator")) + f" {TODAY}"
    return e, probs


def clean_url(u: str) -> str:
    """Drop tracking and session parameters: utm_*, and nature.com's error=cookies_not_supported&code=…"""
    sp = urllib.parse.urlsplit(u)
    if not sp.query:
        return u
    q = urllib.parse.parse_qsl(sp.query, keep_blank_values=True)
    cookie = any(k == "error" and v == "cookies_not_supported" for k, v in q)
    keep = [(k, v) for k, v in q if not k.startswith("utm_") and not (cookie and k in ("error", "code"))]
    if len(keep) == len(q):
        return u
    return urllib.parse.urlunsplit(sp._replace(query=urllib.parse.urlencode(keep, safe=":/,")))


def no_utm(x):
    """Strip tracking parameters from every URL in a record."""
    if isinstance(x, dict):
        return {k: no_utm(v) for k, v in x.items()}
    if isinstance(x, list):
        return [no_utm(v) for v in x]
    if isinstance(x, str) and x.startswith("http") and ("utm_" in x or "cookies_not_supported" in x):
        return clean_url(x)
    return x


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    recheck = "--recheck" in sys.argv
    base = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    RAW.mkdir(parents=True, exist_ok=True)
    ORGS.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    files = [p for p in sorted(SRC.glob("*.py")) if not p.name.startswith("_") and (not args or p.stem in args)]
    for p in files:
        shard = CACHE_DIR / f"enrich-{p.stem}.json"
        own = json.loads(shard.read_text()) if shard.exists() else {}
        cache = ChainMap(own, base)
        stop = threading.Event()

        def flush(own=own, shard=shard):
            try:
                write_atomic(shard, json.dumps(dict(own), ensure_ascii=False, indent=0))
            except RuntimeError:  # dict changed size during iteration: next round
                pass

        def flusher():
            while not stop.wait(20):
                flush()

        threading.Thread(target=flusher, daemon=True).start()
        signal.signal(signal.SIGTERM, lambda *_: (flush(), sys.exit(143)))
        mod = load_src(p)
        works, orgs = list(getattr(mod, "WORKS", [])), list(getattr(mod, "ORGS", []))
        people, events = list(getattr(mod, "PEOPLE", [])), list(getattr(mod, "EVENTS", []))
        print(f"{p.stem}: {len(works)} works, {len(orgs)} orgs, {len(people)} people, {len(events)} milestones", flush=True)
        with ThreadPoolExecutor(max_workers=5) as ex:
            out = list(ex.map(lambda w: enrich(w, cache, recheck), works))
            pout = list(ex.map(lambda x: enrich_person(x, cache, recheck), people))
            eout = list(ex.map(lambda x: enrich_event(x, cache, recheck), events))
        probs = {w["id"]: pr for w, pr in out if pr}
        probs.update({"person:" + x["id"]: pr for x, pr in pout if pr})
        probs.update({"event:" + x["id"]: pr for x, pr in eout if pr})
        for w, _ in out:
            w.pop("_check", None) if not probs.get(w["id"]) else None
        write_atomic(RAW / f"{p.stem}.json", json.dumps({
            "batch": p.stem, "works": [no_utm(w) for w, _ in out], "people": [no_utm(x) for x, _ in pout], "events": [no_utm(x) for x, _ in eout],
            "concepts": getattr(mod, "CONCEPTS", []), "distinctions": getattr(mod, "DISTINCTIONS", []), "models": getattr(mod, "MODELS", []),
            "methods": getattr(mod, "METHODS", []), "qualities": getattr(mod, "QUALITIES", []), "meta": getattr(mod, "META", {}),
            "leads": getattr(mod, "LEADS", []), "dropped": getattr(mod, "DROPPED", [])}, ensure_ascii=False, indent=1))
        oo = []
        for o in orgs:
            hint = o.pop("_hint", {})
            if o.get("url") and not hint.get("nolink"):
                pi = cached(cache, f"page:{o['url']}", page_info, o["url"], recheck=recheck)
                if not pi.get("ok") and not pi.get("bot_wall"):
                    probs["org:" + o["id"]] = [{"what": "org-dead-link", "url": o["url"], "error": pi.get("error")}]
                if not o.get("image") and pi.get("og_image") and hint.get("og", True) and not re.search(r"favicon|placeholder", pi["og_image"], re.I):
                    owner = pi.get("site_name") or o["name"]
                    o["image"] = {"url": pi["og_image"], "kind": "lab", "credit": f"© {owner}", "licence": f"© {owner}, from their site", "source": pi.get("final_url")}
            if hint.get("wiki") and not o.get("image"):
                wk = cached(cache, f"wiki:{hint['wiki']}", wiki, hint["wiki"], recheck=recheck)
                if wk.get("image"):
                    cm = wk["image"]
                    o["image"] = {"url": cm["url"], "kind": "photo", "credit": (cm.get("artist") or "Wikimedia Commons")[:100], "licence": cm.get("licence"), "source": cm.get("page")}
            oo.append(o)
        write_atomic(ORGS / f"{p.stem}.json", json.dumps({"batch": p.stem, "orgs": no_utm(oo)}, ensure_ascii=False, indent=1))
        n_vis = sum(bool(w["images"] or w.get("video")) for w, _ in out)
        kinds = {}
        for pr in probs.values():
            for x in pr:
                kinds[x["what"]] = kinds.get(x["what"], 0) + 1
        print(f"  works with image or video {n_vis}/{len(out)}; people with portrait {sum(bool(x.get('image')) for x, _ in pout)}/{len(pout)}; "
              f"records with problems {len(probs)}: {kinds}", flush=True)
        stop.set()
        write_atomic(shard, json.dumps(own, ensure_ascii=False, indent=0))
        write_atomic(REPORT_DIR / f"{p.stem}.json", json.dumps(probs, ensure_ascii=False, indent=1))
        print(f"  report: data/reports/{p.stem}.json", flush=True)


if __name__ == "__main__":
    main()
