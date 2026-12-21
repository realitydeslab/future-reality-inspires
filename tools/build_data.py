#!/usr/bin/env python3
"""Build the Future Reality Inspire dataset (v2) from data/raw/*.json, data/orgs/*.json and data/src/*.py.

- Reads only the batches that have a v2 source file in data/src/ (stale v1 raw files are ignored).
- Dedupes works by id, DOI, arXiv id and by title + year + first author (merging also / collections / images).
- Merges people by id and Wikidata QID, links people and groups to works, places milestones in eras.
- Loads the glossary (concepts, distinction tables), the models (with their SVG diagrams), the method family tree and the
  qualities of speculation straight from data/src/, drops references to records that do not exist, and writes data/glossary.json.
- Verifies papers (Crossref, arXiv abs page, PubMed) and videos; results cached in data/media_cache.json.
- Downloads every allowed image and video poster, resizes it to at most 800 px wide and stores it as
  assets/img/<hash>.webp, so the site never hotlinks and works from any base path. Dead images are dropped.
- Writes data/entries.json (full), data/entries.js (window.NRI, what the first screen needs), data/details.json,
  catalog.md, catalog.zh.md, llms.txt, data/dropped.json, data/leads.json; busts cache keys in index.html.

Usage: python3 tools/build_data.py [--recheck] [--offline]
"""
import hashlib
import io
import json
import logging
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check_video import UA  # noqa: E402

logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
RAW, ORGS, SRC, META = D / "raw", D / "orgs", D / "src", D / "meta"
CACHE, ADDED, UPDATES, OVERRIDES = D / "media_cache.json", D / "added.json", D / "updates.json", D / "overrides.json"
IMG = ROOT / "assets" / "img"
MAX_W = 800


def _doi(p: dict) -> str:
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", (p or {}).get("doi", "").strip()).lower()


def _similar(a: str, b: str) -> float:
    norm = lambda s: " ".join(re.sub(r"[^a-z0-9 ]", " ", (s or "").lower()).split())  # noqa: E731
    a, b = norm(a), norm(b)
    return 1.0 if a and b and (a in b or b in a) else SequenceMatcher(None, a, b).ratio()


def _video(v: dict | None) -> dict:
    from check_video import parse  # noqa: PLC0415
    v = dict(v or {})
    url = v.get("url", "")
    if not url:
        return {}
    plat, vid = parse(url)
    if plat:
        v["platform"], v["id"] = plat, vid
    elif re.search(r"\.(mp4|webm|mov)(\?|$)", url):
        v["platform"], v["id"] = "mp4", url
    else:
        return {}
    return v


def _check_mp4(url: str) -> dict:
    """Direct video file: ok when it answers with a video content type (used by check_video)."""
    try:
        req = urllib.request.Request(url, headers={**UA, "Range": "bytes=0-1"})
        with urllib.request.urlopen(req, timeout=20) as r:
            ctype = r.headers.get("Content-Type", "")
            ok = r.status in (200, 206) and (ctype.startswith("video/") or ctype == "application/octet-stream")
            return {"url": url, "ok": ok, "platform": "mp4", "id": url, "content_type": ctype}
    except Exception as e:  # noqa: BLE001
        return {"url": url, "ok": False, "platform": "mp4", "id": url, "error": str(e)}


from enrich import clean_url, no_utm  # noqa: E402


def _img(x) -> dict:
    im = {"url": x} if isinstance(x, str) else dict(x or {})
    # arXiv HTML figures: https://arxiv.org/html/<id>/<id>vN/... is a 404; the real path drops the first <id>/
    im["url"] = re.sub(r"(arxiv\.org/html/)(\d{4}\.\d{4,5})/(\2v\d+/)", r"\1\3", im.get("url", ""))
    # no tracking or session parameters in stored image URLs
    im["url"] = clean_url(im["url"])
    return im


def load_src(stem: str):
    import importlib.util  # noqa: PLC0415
    if str(SRC) not in sys.path:
        sys.path.insert(0, str(SRC))
    import _w  # noqa: PLC0415
    _w._ids.clear(); _w._pids.clear(); _w._cids.clear()
    spec = importlib.util.spec_from_file_location("src_" + stem, SRC / f"{stem}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


CURATED = ("title", "year", "authors", "field", "sub", "kind", "venue", "idea_en", "idea_zh", "also", "modes", "lenses", "collections", "groups",
           "concept", "concept_zh", "description", "description_zh", "note", "note_zh", "featured", "date", "keywords")
STALE, UNENRICHED, SRC_ORGS, HELD = [], [], {}, []
# works already published (the last build); unenriched source records that were never published are held back, so that
# half-finished source lists do not reach the site unchecked. --include-unchecked lets them through.
_PREV = json.loads((D / "entries.json").read_text())["works"] if (D / "entries.json").exists() else []
_tnorm = lambda t: re.sub(r"\W+", " ", (t or "").lower()).strip()  # noqa: E731
PUBLISHED = {w["id"] for w in _PREV}
PUBLISHED_TITLES = {_tnorm(w.get("title")): w["id"] for w in _PREV}
INCLUDE_UNCHECKED = "--include-unchecked" in sys.argv


def v2_stems() -> set:
    return {p.stem for p in SRC.glob("*.py") if not p.name.startswith("_")}


def _merge_person(cur: dict, p: dict) -> None:
    for k in ("fields", "roles"):
        cur[k] = list(dict.fromkeys((cur.get(k) or []) + (p.get(k) or [])))
    better = (p.get("verified", "").startswith("wiki") and not cur.get("verified", "").startswith("wiki"))
    for k, v in p.items():
        if k in ("fields", "roles", "id"):
            continue
        if v and (not cur.get(k) or (better and k in ("born", "died", "wiki", "qid", "image", "verified", "country"))):
            cur[k] = v


def load() -> tuple[list, list, list, list, list, list]:
    works, leads, dropped, orgs, people, events = [], [], [], {}, {}, []
    stems = v2_stems()
    for f in sorted(RAW / f"{x}.json" for x in stems):
        try:
            d = json.loads(f.read_text()) if f.exists() else {}
        except json.JSONDecodeError as e:
            log.error("SKIP %s: invalid JSON (%s)", f.name, e)
            continue
        # the source file is the truth for everything a curator writes; the raw file adds what enrich found (images, video,
        # identifiers, checks). Raw records whose id is no longer in the source file are stale and skipped.
        try:
            mod = load_src(f.stem)
        except Exception as e:  # noqa: BLE001
            log.error("SKIP %s: source file does not load (%s: %s)", f.stem, type(e).__name__, e)
            continue
        src = {k: {x["id"]: x for x in getattr(mod, k.upper(), [])} for k in ("works", "people", "events", "orgs")}
        SRC_ORGS[f.stem] = src["orgs"]
        raw_ids = set()
        for w in no_utm(d.get("works", [])):
            sw = src["works"].get(w.get("id"))
            if not sw:
                STALE.append(f"{f.stem}:{w.get('id')}")
                continue
            raw_ids.add(w["id"])
            for k in CURATED:
                if sw.get(k) not in (None, "", []):
                    w[k] = sw[k]
                elif k not in ("status",):
                    w.pop(k, None)
            if not w.get("source_url") and sw.get("source_url"):
                w["source_url"] = sw["source_url"]
            works.append({**w, "video": _video(w.get("video")), "images": [_img(i) for i in w.get("images") or []], "batch": f.stem})
        for sw in src["works"].values():  # in the source file but not enriched yet: shown without media, marked unchecked
            if sw["id"] not in raw_ids:
                UNENRICHED.append(f"{f.stem}:{sw['id']}")
                if PUBLISHED and sw["id"] not in PUBLISHED and _tnorm(sw.get("title")) not in PUBLISHED_TITLES and not INCLUDE_UNCHECKED:
                    HELD.append(f"{f.stem}:{sw['id']}")  # never published and never checked: held back until enriched
                    continue
                w = {k: v for k, v in sw.items() if k not in ("_hint", "img", "video")}
                works.append({**w, "video": {}, "images": [], "verified": f"curator {date.today()}", "batch": f.stem})
        for k, pool in (("people", people), ("events", None)):
            for x in no_utm(d.get(k, [])):
                sx = src[k].get(x.get("id"))
                if not sx:
                    continue
                for kk, v in sx.items():
                    if kk not in ("_hint", "image") and v not in (None, "", []):
                        x[kk] = v
                if pool is not None:
                    _merge_person(pool.setdefault(x["id"], {"id": x["id"], "batch": f.stem}), x)
                else:
                    events.append({**x, "batch": f.stem})
        leads += [{**x, "batch": f.stem} for x in d.get("leads", [])]
        dropped += [{**x, "batch": f.stem} for x in d.get("dropped", [])]
    for f in sorted(ORGS.glob("*.json")):
        if f.stem not in stems:
            continue
        try:
            d = json.loads(f.read_text())
        except json.JSONDecodeError as e:
            log.error("SKIP %s: invalid JSON (%s)", f.name, e)
            continue
        for o in no_utm(d.get("orgs", [])):
            if o.get("id") and o["id"] in SRC_ORGS.get(f.stem, {}):
                for kk, v in SRC_ORGS[f.stem][o["id"]].items():
                    if kk not in ("_hint", "image") and v not in (None, "", []):
                        o[kk] = v
                cur = orgs.setdefault(o["id"], {})
                for k, v in o.items():
                    if k in ("fields", "people") and cur.get(k):
                        cur[k] = list(dict.fromkeys(cur[k] + (v or [])))
                    elif v and not cur.get(k):
                        cur[k] = v
        dropped += [{**x, "batch": f.stem} for x in d.get("dropped", [])]
    # the same person entered under two ids (two spellings) but the same Wikidata item: keep the first, merge the rest
    by_qid, merged = {}, {}
    for pid, p in list(people.items()):
        q = p.get("qid")
        if q and q in by_qid:
            _merge_person(people[by_qid[q]], p)
            merged[pid] = by_qid[q]
            del people[pid]
        elif q:
            by_qid[q] = pid
    if merged:
        log.info("people merged by Wikidata id: %s", merged)
    return works, leads, dropped, list(orgs.values()), list(people.values()), events


def _tkey(w: dict) -> str:
    t = re.split(r"[:(（]", (w.get("title") or "").lower())[0]
    t = re.sub(r"^(the|a|an) ", "", " ".join(re.sub(r"[^a-z0-9\u4e00-\u9fff ]", " ", t).split()))
    a = re.sub(r"[^a-z\u4e00-\u9fff]", "", re.split(r"[,;&(（]| and ", (w.get("authors") or "").lower())[0].strip().split(" ")[-1] if w.get("authors") else "")
    return f"ty:{t}:{w.get('year')}:{a}" if len(t) > 3 else ""


def _weight(w: dict) -> int:
    return 4 * bool(w.get("images") or w.get("video")) + 2 * bool(w.get("description")) + bool(w.get("paper")) + ("classic" in (w.get("collections") or []))


MERGES, ALIAS = [], {}
# published ids whose record was folded into another one by hand (old id → kept id), so old links keep working
MANUAL_ALIAS = {"ayewa-2014-black-quantum-futurism": "phillips-2016-black-quantum-futurism-theory"}


def dedupe(works: list) -> list:
    out, index = [], {}
    for w in sorted(works, key=lambda w: -_weight(w)):  # the richer record of a pair is kept; sort is stable
        p = w.get("paper") or {}
        keys = [f"id:{w.get('id')}"] + ([f"doi:{_doi(p)}"] if _doi(p) else []) + ([f"arxiv:{p['arxiv']}"] if p.get("arxiv") else []) + ([_tkey(w)] if _tkey(w) else [])
        cur = next((index[k] for k in keys if k in index and (k.startswith(("id:", "ty:")) or _similar(index[k]["title"], w["title"]) > 0.8)), None)
        if cur is None:
            out.append(w)
            cur = w
        else:
            log.info("  merge duplicate %s (%s) -> %s (%s)", w["id"], w["batch"], cur["id"], cur["batch"])
            MERGES.append({"kept": cur["id"], "kept_batch": cur["batch"], "merged": w["id"], "merged_batch": w["batch"], "title": w["title"]})
            ALIAS[w["id"]] = cur["id"]
            cur["people_ids"] = list(dict.fromkeys((cur.get("people_ids") or []) + (w.get("people_ids") or [])))
            if w.get("concept") and not cur.get("concept"):
                cur["concept"], cur["concept_zh"] = w["concept"], w.get("concept_zh", "")
            seen = {i["url"] for i in cur["images"]}
            cur["images"] = (cur["images"] + [i for i in w["images"] if i["url"] not in seen])[:4]
            cur["also"] = sorted(set(cur.get("also") or []) | set(w.get("also") or []) | ({w.get("field")} - {cur.get("field")}))
            cur["collections"] = list(dict.fromkeys((cur.get("collections") or []) + (w.get("collections") or [])))
            cur["groups"] = list(dict.fromkeys((cur.get("groups") or []) + (w.get("groups") or [])))
            for k, v in w.items():
                if v and not cur.get(k):
                    cur[k] = v
        for k in keys:
            index.setdefault(k, cur)
    return out


# ---------- verification ----------
def verify(works: list, orgs: list, cache: dict, recheck: bool) -> None:
    from check_media import check_arxiv, check_doi, check_pmid, transient  # noqa: PLC0415
    from check_video import check as check_video  # noqa: PLC0415
    jobs = {}
    for w in works:
        v, p = w["video"], w.get("paper") or {}
        if v.get("url"):
            jobs[f"video:{v['platform']}:{v['id']}"] = (check_video, v["url"])
        if _doi(p) and not _doi(p).startswith("10.48550/"):  # arXiv DataCite DOIs: verified via the arXiv id
            jobs[f"doi:{_doi(p)}"] = (check_doi, _doi(p))
        if p.get("arxiv"):
            jobs[f"arxiv:{p['arxiv']}"] = (check_arxiv, p["arxiv"])
        if p.get("pmid"):
            jobs[f"pmid:{p['pmid']}"] = (check_pmid, str(p["pmid"]))
    todo = {k: v for k, v in jobs.items() if recheck or not cache.get(k, {}).get("ok") or cache[k].get("unverified")}
    log.info("verifying %d ids/videos (%d cached)", len(todo), len(jobs) - len(todo))

    def run(item):
        key, (fn, arg) = item
        return key, fn(arg)

    # arXiv pages are rate-limited: run them serially, the rest in parallel
    ax = {k: v for k, v in todo.items() if k.startswith(("arxiv:", "pmid:"))}
    rest = {k: v for k, v in todo.items() if k not in ax}
    with ThreadPoolExecutor(max_workers=6) as ex:
        results = list(ex.map(run, rest.items()))
    results += [run(i) for i in ax.items()]
    for k, res in results:
        if transient(res):
            res = {**res, "ok": True, "unverified": True}
            log.warning("  unverified (transient): %s — %s", k, res.get("error"))
        cache[k] = res


def apply_checks(w: dict, cache: dict, problems: list) -> None:
    v = w["video"]
    video_ok = ""
    if v.get("url"):
        res = cache.get(f"video:{v['platform']}:{v['id']}", {})
        if res.get("ok"):
            v["embeddable"] = res.get("embeddable", True)
            v["_poster"] = (f"https://i.ytimg.com/vi/{v['id']}/maxresdefault.jpg" if v["platform"] == "youtube" else "") or res.get("thumbnail") or ""
            v["_poster_alt"] = f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg" if v["platform"] == "youtube" else (res.get("thumbnail") or "")
            if not v.get("credit") and res.get("author"):
                v["credit"] = res["author"]
            video_ok = "" if res.get("unverified") else v["platform"]
        else:
            problems.append({"id": w["id"], "what": "video", "url": v["url"], "error": res.get("error")})
            w["video"] = {}
    p = dict(w.get("paper") or {})
    vlabels = [video_ok] if video_ok else []
    for key, label in ((f"doi:{_doi(p)}" if _doi(p) and not _doi(p).startswith("10.48550/") else "", "doi"), (f"arxiv:{p.get('arxiv')}" if p.get("arxiv") else "", "arxiv"),
                       (f"pmid:{p.get('pmid')}" if p.get("pmid") else "", "pmid")):
        if not key:
            continue
        res = cache.get(key, {})
        if not res.get("ok"):
            problems.append({"id": w["id"], "what": label, "key": key, "error": res.get("error")})
            p.pop(label, None)
            continue
        if res.get("title") and _similar(res["title"], p.get("title") or w["title"]) < 0.5:
            problems.append({"id": w["id"], "what": f"{label}-title-mismatch", "key": key, "source_title": res["title"], "title": p.get("title") or w["title"]})
        else:
            vlabels.append(label)
        if label == "doi":
            p["url"] = p.get("url") or res["url"]
            p["venue"] = p.get("venue") or res.get("venue", "")
        elif label == "arxiv":
            p["url"] = p.get("url") or res["url"]
        else:
            p["url"] = p.get("url") or res["url"]
    w["paper"] = p if p.get("url") else {}
    if vlabels:  # record the registry checks next to the page checks enrich made
        v = (w.get("verified") or "").strip()
        checks, _, day = v.rpartition(" ") if v else ("", "", str(date.today()))
        rest = [c for c in checks.split(", ") if c and c != "curator" and c not in vlabels]
        w["verified"] = ", ".join(vlabels + rest) + f" {day}"


# ---------- local images ----------
def _fetch(url: str) -> bytes:
    if url.startswith("local:"):
        return (ROOT / url[6:]).read_bytes()
    from check_media import _open  # noqa: PLC0415
    with _open(url, {"Accept": "image/webp,image/jpeg,image/png,image/gif;q=0.9,*/*;q=0.5"}, timeout=40) as r:
        return r.read(25_000_000)


def localize(url: str, cache: dict) -> dict | None:
    """Download, downscale to ≤ 800 px wide, save as WebP. Returns {src, w, h} or None. Cached by URL."""
    key = f"loc:{url}"
    hit = cache.get(key)
    if hit and hit.get("src") and (ROOT / hit["src"]).exists():
        if not hit.get("c"):
            try:
                from PIL import Image  # noqa: PLC0415
                hit["c"] = "#%02x%02x%02x" % Image.open(ROOT / hit["src"]).convert("RGB").resize((1, 1), Image.BOX).getpixel((0, 0))
            except Exception:  # noqa: BLE001
                hit["c"] = "#888888"
        return hit
    if hit and hit.get("failed") and not url.startswith("local:") and "429" not in hit.get("error", "") and "Connection refused" not in hit.get("error", ""):
        return None
    from PIL import Image  # noqa: PLC0415
    Image.MAX_IMAGE_PIXELS = 400_000_000
    try:
        raw = _fetch(url)
        im = Image.open(io.BytesIO(raw))
        im.seek(0)
        im = im.convert("RGBA") if im.mode in ("P", "LA", "RGBA") else im.convert("RGB")
        if im.mode == "RGBA":  # flatten transparency on white (figures are drawn for white paper)
            bg = Image.new("RGB", im.size, (255, 255, 255))
            bg.paste(im, mask=im.split()[3])
            im = bg
        if im.width < 120 or im.height < 80:
            raise ValueError(f"too small {im.size}")
        from PIL import ImageStat  # noqa: PLC0415
        if ImageStat.Stat(im.convert("L")).stddev[0] < 2.5:  # an all-black or all-white placeholder cover
            raise ValueError("blank image")
        if im.width > MAX_W:
            im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
        name = hashlib.sha1(url.encode()).hexdigest()[:16] + ".webp"
        IMG.mkdir(parents=True, exist_ok=True)
        im.save(IMG / name, "WEBP", quality=78, method=5)
        res = {"src": f"assets/img/{name}", "w": im.width, "h": im.height,
               "c": "#%02x%02x%02x" % im.convert("RGB").resize((1, 1), Image.BOX).getpixel((0, 0))}
    except Exception as e:  # noqa: BLE001
        res = {"failed": True, "error": f"{type(e).__name__}: {e}"}
    cache[key] = res
    return res if res.get("src") else None


def localize_all(works: list, orgs: list, cache: dict, problems: list, people: list = ()) -> None:
    urls = set()
    for w in works:
        urls |= {i["url"] for i in w["images"] if i.get("url")}
        if w["video"].get("_poster"):
            urls |= {w["video"]["_poster"], w["video"]["_poster_alt"]} - {""}
    for o in list(orgs) + list(people):
        if (o.get("image") or {}).get("url"):
            urls.add(o["image"]["url"])
    todo = [u for u in urls if not (cache.get(f"loc:{u}", {}).get("src") and (ROOT / cache[f"loc:{u}"]["src"]).exists())]
    log.info("images: %d (%d to download)", len(urls), len(todo))
    slow = [u for u in todo if "wikimedia.org" in u or "web.archive.org" in u]  # rate-limited hosts: one at a time
    with ThreadPoolExecutor(max_workers=8) as ex:
        list(ex.map(lambda u: localize(u, cache), [u for u in todo if u not in slow]))
    for u in slow:
        localize(u, cache)
        time.sleep(1.5)
    for w in works:
        good = []
        for i in w["images"]:
            loc = localize(i["url"], cache)
            if loc:
                good.append({**i, **loc})
            else:
                problems.append({"id": w["id"], "what": "image", "url": i["url"], "error": cache.get(f"loc:{i['url']}", {}).get("error")})
        w["images"] = good
        v = w["video"]
        if v:
            loc = localize(v.pop("_poster", ""), cache) if v.get("_poster") else None
            alt = v.pop("_poster_alt", "")
            loc = loc or (localize(alt, cache) if alt else None)
            if loc:
                v["poster"], v["pw"], v["ph"] = loc["src"], loc["w"], loc["h"]
    for o in list(orgs) + list(people):
        if (o.get("image") or {}).get("url"):
            loc = localize(o["image"]["url"], cache)
            if loc:
                o["image"] = {**o["image"], **loc}
            else:
                problems.append({"id": o["id"], "what": "org-image", "url": o["image"]["url"]})
                o.pop("image")


def stamp_added(works: list, today: str) -> list:
    ledger = json.loads(ADDED.read_text()) if ADDED.exists() else {}
    for w in works:
        w["added"] = ledger.setdefault(w["id"], today)
    ADDED.write_text(json.dumps(ledger, indent=0, ensure_ascii=False, sort_keys=True))
    notes = {n["date"]: n for n in (json.loads(UPDATES.read_text()) if UPDATES.exists() else [])}
    dates = sorted({w["added"] for w in works}, reverse=True)
    return [{**notes.get(d, {}), "date": d, "n": sum(w["added"] == d for w in works)} for d in dates]


CORE = ("id", "title", "year", "added", "field", "sub", "also", "kind", "status", "modes", "lenses", "collections",
        "groups", "people", "authors", "venue", "idea_en", "idea_zh", "concept", "concept_zh", "cid", "keywords", "featured", "date")


def _svg(stem: str) -> str:
    f = ROOT / "assets" / "models" / f"{stem}.svg"
    if not f.exists():
        return ""
    t = f.read_text()
    t = re.sub(r"<style>.*?</style>", "", t, flags=re.S)  # the shared style lives in assets/app.css
    t = re.sub(r"<\?xml[^>]*\?>|<!--.*?-->", "", t, flags=re.S)
    return re.sub(r">\s+<", "><", t).strip()


def load_glossary(work_ids: set, problems: list) -> dict:
    concepts, dists, models, tree, lineage, meta, quality = {}, {}, {}, {}, {}, {}, {}
    files = sorted(SRC.glob("*.py"), key=lambda p: (not p.stem.startswith(("concepts_", "models_", "methodtree")), p.stem != "methodtree", p.stem))
    for f in files:
        if f.name.startswith("_"):
            continue
        try:
            mod = load_src(f.stem)
        except Exception as e:  # noqa: BLE001
            log.error("glossary: cannot load %s: %s: %s", f.name, type(e).__name__, e)
            continue
        for c in getattr(mod, "CONCEPTS", []):
            if c["def_en"].strip() and c["def_zh"].strip():
                concepts.setdefault(c["id"], dict(c))
        for x in getattr(mod, "DISTINCTIONS", []):
            dists.setdefault(x["id"], dict(x))
        for m in getattr(mod, "MODELS", []):
            models.setdefault(m["id"], dict(m))
        if f.stem == "methodtree":
            quals = getattr(mod, "QUALITIES", [])
            tree = {"lanes": [dict(zip(("id", "en", "zh", "desc_en", "desc_zh"), x)) for x in mod.LANES],
                    "methods": [dict(n) for n in mod.METHODS if n["desc_en"].strip()],
                    "all_methods": len(mod.METHODS),
                    "qualities": [dict(q) for q in quals if q["def_en"].strip()],
                    "matrix": [{"id": r[0], "en": r[1], "zh": r[2], "methods": r[3], "scores": mod.MATRIX.get(r[0], [])} for r in mod.MATRIX_METHODS]
                    if all(q["def_en"].strip() for q in quals) else []}
        elif f.stem.startswith("methodtree_") and tree:
            # extra lanes and nodes kept in their own files (methodtree_<topic>.py); LANES_BEFORE puts lanes above the main ones
            have = {l["id"] for l in tree["lanes"]}
            for key, top in (("LANES_BEFORE", True), ("LANES", False)):
                new = [dict(zip(("id", "en", "zh", "desc_en", "desc_zh"), x)) for x in getattr(mod, key, []) if x[0] not in have]
                have |= {l["id"] for l in new}
                tree["lanes"] = new + tree["lanes"] if top else tree["lanes"] + new
            seen = {n["id"] for n in tree["methods"]}
            for n in getattr(mod, "METHODS", []):
                if n["id"] in seen:
                    problems.append({"id": n["id"], "what": "method-duplicate", "missing": f.stem})
                    continue
                tree["all_methods"] += 1
                if n["desc_en"].strip():
                    tree["methods"].append(dict(n))
                    seen.add(n["id"])
        if f.stem in ("metafuture", "metafuture_b"):  # the Meta Future line: verbs of futuring, the ladder, the orders
            for k in ("GROUPS", "DIMENSIONS", "VERBS", "LEVELS", "ORDERS"):
                if getattr(mod, k, None):
                    meta[k.lower()] = [dict(x) if isinstance(x, dict) else x for x in getattr(mod, k)]
        if f.stem == "quality" and tree:
            # the Quality of Speculation chapter: more qualities (appended after the 17 in methodtree.py, with their matrix
            # scores in MATRIX_MORE), the families that group them, the criteria each tradition uses, and the tensions
            extra = [dict(q) for q in getattr(mod, "QUALITIES", []) if q["def_en"].strip() and q["id"] not in {x["id"] for x in tree["qualities"]}]
            more = getattr(mod, "MATRIX_MORE", {})
            n0 = len(tree["qualities"])
            tree["qualities"] += extra
            for r in tree["matrix"]:
                sc = list(more.get(r["id"], []))
                r["scores"] = r["scores"][:n0] + (sc + [None] * len(extra))[:len(extra)]
            quality = {k.lower(): [dict(x) if isinstance(x, dict) else x for x in getattr(mod, k, [])] for k in ("FAMILIES", "CRITERIA", "TENSIONS")}
        if f.stem == "lineage":
            lineage = {k.lower(): [dict(x) if isinstance(x, dict) else x for x in getattr(mod, k, [])]
                       for k in ("BRANCHES", "SCHOOLS", "MASTERS", "LINKS", "TELEOLOGIES", "RTD")}

    def wid(x):
        x = ALIAS.get(x, x)
        return x if x in work_ids else None

    def refs(owner, ids, pool, what):
        good = [i for i in ids or [] if i in pool]
        for i in set(ids or []) - set(good):
            problems.append({"id": owner, "what": f"{what}-ref", "missing": i})
        return good

    for c in concepts.values():
        if c.get("source"):
            w = wid(c["source"])
            if not w:
                problems.append({"id": c["id"], "what": "concept-source", "missing": c["source"]})
                c.pop("source")
            else:
                c["source"] = w
        for k in ("see", "vs"):
            if c.get(k):
                c[k] = refs(c["id"], c[k], concepts, f"concept-{k}")
    for x in list(dists.values()):
        missing = [t for t in x["terms"] if t not in concepts]
        if missing:
            problems.append({"id": x["id"], "what": "distinction-terms", "missing": missing})
            del dists[x["id"]]
            continue
        x["sources"] = [wid(z) or z for z in x.get("sources") or []]
    for m in models.values():
        m["sources"] = [w for w in (wid(z) for z in m.get("sources") or []) if w]
        m["concepts"] = refs(m["id"], m.get("concepts"), concepts, "model-concept")
        m["svg"] = _svg(m.get("diagram") or m["id"])
        if not m["svg"]:
            problems.append({"id": m["id"], "what": "model-diagram", "missing": m.get("diagram")})
    if tree:
        ids = {n["id"] for n in tree["methods"]}
        for n in tree["methods"]:
            n["parents"], n["weak"] = [i for i in n["parents"] if i in ids], [i for i in n.get("weak") or [] if i in ids]
            n["works"] = [w for w in (wid(z) for z in n.get("works") or []) if w]
            if n.get("concept") and n["concept"] not in concepts:
                n.pop("concept")
            if n.get("model") and n["model"] not in models:
                n.pop("model")
        for q in tree["qualities"]:
            q["concepts"] = [i for i in q.get("concepts") or [] if i in concepts]
            q["sources"] = [w for w in (wid(z) for z in q.get("sources") or []) if w]
        for r in tree["matrix"]:
            r["methods"] = [i for i in r["methods"] if i in ids]
    fam = [x[0] for x in json.loads((D / "taxonomy.json").read_text())["families"]]
    clist = sorted(concepts.values(), key=lambda c: (fam.index(c["family"]) if c["family"] in fam else 99, c["en"].lower()))
    return {"concepts": clist, "distinctions": list(dists.values()), "models": list(models.values()), **tree, **({"lineage": lineage} if lineage else {}), **({"metafuture": meta} if meta else {}), **({"quality": quality} if quality else {})}


def _names(s: str) -> list:
    """'刘慈欣 (Liu Cixin), Ken Liu (tr.) & others' → ['刘慈欣', 'liu cixin', 'ken liu', …]"""
    out = []
    for part in re.split(r",|;|&|\band\b|/|、|，", s or ""):
        for bit in re.split(r"[()（）]", part):
            bit = re.sub(r"\b(tr|ed|eds|dir|et al|trans|with)\b\.?", "", bit, flags=re.I).strip(" .:").lower()
            if len(bit) > 1:
                out.append(bit)
    return out


def link_people(works: list, people: list, orgs: list) -> None:
    index = {}
    for p in people:
        for n in [p["name"], p.get("zh", "")] + list(p.get("aka") or []):
            for bit in _names(n):
                index.setdefault(bit, p["id"])
    wid = {w["id"] for w in works}
    explicit = {}
    for p in people:
        for x in p.get("works") or []:
            x = ALIAS.get(x, x)
            if x in wid:
                explicit.setdefault(x, []).append(p["id"])
    for w in works:
        ids = [index[n] for n in _names(w.get("authors", "")) if n in index] + explicit.get(w["id"], [])
        if ids:
            w["people"] = list(dict.fromkeys(ids))
    for p in people:
        p["n_works"] = sum(p["id"] in (w.get("people") or []) for w in works)
        p.pop("works", None)
    for o in orgs:
        o["people_ids"] = [index[n] for nm in o.get("people") or [] for n in _names(nm)[:1] if n in index]


def write_split(data: dict, gloss: dict) -> None:
    stamp = str(int(time.time()))
    core_w, det = [], {}
    for w in data["works"]:
        c = {k: w[k] for k in CORE if w.get(k)}
        if w.get("video"):
            c["video"] = {k: w["video"][k] for k in ("platform", "id", "url", "poster", "pw", "ph", "embeddable") if k in w["video"]}
        if w.get("images"):
            c["images"] = [{k: w["images"][0][k] for k in ("src", "w", "h", "c", "kind") if w["images"][0].get(k)}]
        if w.get("paper"):
            c["paper"] = {k: w["paper"][k] for k in ("url", "venue") if w["paper"].get(k)}
        core_w.append(c)
        det[w["id"]] = {k: w[k] for k in ("description", "description_zh", "method", "method_zh", "note", "note_zh", "images", "paper",
                                          "video", "source_url", "code_url", "demo_url", "data_url", "date", "isbn", "verified", "flags") if w.get(k)}
    img = lambda o: ({"image": {k: o["image"][k] for k in ("src", "w", "h", "c") if o["image"].get(k)}} if o.get("image", {}).get("src") else {})  # noqa: E731
    orgs_core = [{**{k: o[k] for k in ("id", "name", "type", "fields", "amber", "founded", "closed", "based", "based_zh", "n_works") if o.get(k)}, **img(o)} for o in data["orgs"]]
    people_core = [{**{k: p[k] for k in ("id", "name", "zh", "born", "died", "country", "roles", "fields", "n_works", "amber") if p.get(k)}, **img(p)} for p in data["people"]]
    events_core = [{k: e[k] for k in ("id", "year", "en", "zh", "kind", "fields", "work", "era", "date") if e.get(k) is not None and e.get(k) != []} for e in data["events"]]
    counts = {"concepts": len(gloss["concepts"]), "distinctions": len(gloss["distinctions"]), "models": len(gloss["models"]),
              "methods": len(gloss.get("methods") or []), "qualities": len(gloss.get("qualities") or [])}
    core = {"generated": data["generated"], "taxonomy": data["taxonomy"], "updates": data["updates"], "counts": counts, "works": core_w,
            "orgs": orgs_core, "people": people_core, "events": events_core, "eras": data["eras"], "meta": data["meta"], "aliases": data.get("aliases", {}), "highlights": data.get("highlights", []),
            "details": f"data/details.json?v={stamp}", "glossary": f"data/glossary.json?v={stamp}"}
    (D / "entries.js").write_text("window.NRI = " + json.dumps(core, ensure_ascii=False, separators=(",", ":")) + ";\n")
    (D / "details.json").write_text(json.dumps({"works": det, "orgs": data["orgs"], "people": data["people"], "events": data["events"]}, ensure_ascii=False, separators=(",", ":")))
    (D / "glossary.json").write_text(json.dumps(gloss, ensure_ascii=False, separators=(",", ":")))


def main() -> None:
    recheck, offline = "--recheck" in sys.argv, "--offline" in sys.argv
    tax = json.loads((D / "taxonomy.json").read_text())
    subs = {f["id"]: {s["id"] for s in f["subs"]} for f in tax["fields"]}
    works, leads, dropped_src, orgs, people, events = load()
    ov = json.loads(OVERRIDES.read_text()) if OVERRIDES.exists() else {}
    works = dedupe(works)
    works = [w for w in works if w["id"] not in set(ov.get("drop_works", []))]
    for w in works:
        w.update(ov.get("patch_works", {}).get(w["id"], {}))
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    if not offline:
        verify(works, orgs, cache, recheck)
    problems, kept, dropped = [], [], []
    for w in works:
        if w.get("field") not in subs or w.get("sub") not in subs[w["field"]]:
            dropped.append({"id": w["id"], "why": f"unknown field/sub {w.get('field')}/{w.get('sub')}"})
            continue
        apply_checks(w, cache, problems)
        w.pop("_check", None)  # enrich's working notes stay in data/raw, not in the public files
        w.pop("_hint", None)
        if w.get("kind") in ("paper", "review") and not w["paper"] and not w.get("source_url"):
            dropped.append({"id": w["id"], "why": "paper could not be verified"})
            continue
        w["also"] = [a for a in w.get("also") or [] if a in subs and a != w["field"]]
        kept.append(w)
    for x in list(people) + orgs + events:
        x.pop("_hint", None); x.pop("_check", None)
        x["fields"] = [f for f in x.get("fields") or [] if f in subs]
    if not offline:
        localize_all(kept, orgs, cache, problems, people)
    else:
        for w in kept:
            w["images"] = [{**i, **cache[f"loc:{i['url']}"]} for i in w["images"] if cache.get(f"loc:{i['url']}", {}).get("src")]
            v = w["video"]
            for k in ("_poster", "_poster_alt"):
                u = v.pop(k, "") if v else ""
                if u and cache.get(f"loc:{u}", {}).get("src") and not v.get("poster"):
                    v["poster"], v["pw"], v["ph"] = (cache[f"loc:{u}"][x] for x in ("src", "w", "h"))
        for o in orgs + list(people):
            loc = cache.get(f"loc:{(o.get('image') or {}).get('url')}", {})
            if loc.get("src"):
                o["image"] = {**o["image"], **loc}
            else:
                o.pop("image", None)
    if not offline:  # an offline build never writes the cache (it may run beside an online one)
        CACHE.write_text(json.dumps(cache, indent=0, ensure_ascii=False))
    org_ids = {o["id"] for o in orgs}
    for w in kept:
        w["groups"] = [g for g in w.get("groups") or [] if g in org_ids]
        if not w["video"]:
            w.pop("video")
    link_people(kept, people, orgs)
    for o in orgs:
        o["n_works"] = sum(o["id"] in (w.get("groups") or []) for w in kept)
    kept.sort(key=lambda w: (-(w.get("featured") is True), -(w.get("year") or 0), w.get("date", ""), w["title"]))
    ids = {w["id"] for w in kept}
    # milestones: one per id, in an era, linked to a work that exists
    seen, evs = set(), []
    for e in sorted(events, key=lambda e: (e["year"], e.get("date", ""), e["id"])):
        if e["id"] in seen or not isinstance(e.get("year"), int):
            continue
        seen.add(e["id"])
        if e.get("work"):
            e["work"] = ALIAS.get(e["work"], e["work"])
            if e["work"] not in ids:
                problems.append({"id": e["id"], "what": "milestone-work", "missing": e.pop("work")})
        e["era"] = next((x["id"] for x in tax["eras"] if x["from"] <= e["year"] <= x["to"]), tax["eras"][-1]["id"])
        e.pop("batch", None)
        evs.append(e)
    gloss = load_glossary(ids, problems)
    # works that introduced a glossary term point to it
    label = {}
    for c in gloss["concepts"]:
        for n in [c["en"]] + list(c.get("aka") or []):
            label.setdefault(re.sub(r"\s*\(.*?\)", "", n).strip().lower(), c["id"])
    for w in kept:
        cid = label.get(re.sub(r"\s*\(.*?\)", "", w.get("concept") or "").strip().lower())
        if cid:
            w["cid"] = cid
        w.pop("batch", None)
    meta = {}
    for f in sorted(META.glob("*.json")) if META.exists() else []:
        if f.stem in subs:
            try:
                meta[f.stem] = json.loads(f.read_text())
            except json.JSONDecodeError as e:
                log.error("meta %s: %s", f.name, e)
    eras = json.loads((META / "_eras.json").read_text()) if (META / "_eras.json").exists() else {}
    updates = stamp_added(kept, date.today().isoformat())
    orgs.sort(key=lambda o: (not o.get("amber"), o["name"].lower()))
    people.sort(key=lambda p: (not p.get("amber"), -(p.get("n_works") or 0), p["name"].lower()))
    for p in people:
        p.pop("batch", None)
    data = {"generated": date.today().isoformat(), "taxonomy": tax, "updates": updates, "works": kept, "orgs": orgs, "people": people,
            "events": evs, "eras": eras, "meta": meta}
    # Highlights / 精选: hand-picked sections of classics (data/src/highlights.py); ids that are not on the site are dropped
    if (SRC / "highlights.py").exists():
        hl, kid = load_src("highlights"), {w["id"] for w in kept}
        data["highlights"] = []
        for sec in getattr(hl, "SECTIONS", []):
            ws = [ALIAS.get(x, x) for x in sec.get("works", [])]
            miss = [x for x in ws if x not in kid]
            if miss:
                log.info("  highlights %s: not on the site: %s", sec["id"], miss[:8])
            data["highlights"].append({**sec, "works": [x for x in dict.fromkeys(ws) if x in kid]})
    prev = {w["id"] for w in json.loads((D / "entries.json").read_text())["works"]} if (D / "entries.json").exists() else set()
    by_title = {_tnorm(w.get("title")): w["id"] for w in kept}
    for old in prev - ids - set(ALIAS):  # an id that changed while the title stayed: keep old links working
        t = next((_tnorm(w.get("title")) for w in _PREV if w["id"] == old), None)
        if t and t in by_title:
            ALIAS[old] = by_title[t]
            log.info("  id changed: %s -> %s", old, by_title[t])
    ALIAS.update({k: v for k, v in MANUAL_ALIAS.items() if v in ids and k not in ids})
    removed = sorted(prev - ids - set(ALIAS))
    if removed:
        log.warning("works REMOVED since the last build (%d): %s", len(removed), removed[:20])
    # old ids that were published and now live under another id: kept across builds so old links keep working
    old_alias = json.loads((D / "entries.json").read_text()).get("aliases", {}) if (D / "entries.json").exists() else {}
    aliases = {**old_alias, **{k: v for k, v in ALIAS.items() if k in prev}}
    for k in list(aliases):
        v, hops = aliases[k], 0
        while v in aliases and v not in ids and hops < 10:
            v, hops = aliases[v], hops + 1
        if v in ids and k not in ids:
            aliases[k] = v
        else:
            aliases.pop(k)
    data["aliases"] = dict(sorted(aliases.items()))
    (D / "entries.json").write_text(json.dumps({**data, "glossary": {k: v for k, v in gloss.items()}}, indent=1, ensure_ascii=False))
    write_split(data, gloss)
    (D / "leads.json").write_text(json.dumps(leads, indent=1, ensure_ascii=False))
    (D / "dropped.json").write_text(json.dumps({"build_dropped": dropped, "media_problems": problems, "research_dropped": dropped_src,
                                                "removed_since_last_build": removed, "merged_duplicates": MERGES}, indent=1, ensure_ascii=False))
    try:
        from markdown_export import catalog_md, llms_txt  # noqa: PLC0415
        (ROOT / "catalog.md").write_text(catalog_md(data, "en"))
        (ROOT / "catalog.zh.md").write_text(catalog_md(data, "zh"))
        (ROOT / "llms.txt").write_text(llms_txt(data))
    except Exception as e:  # noqa: BLE001
        log.error("catalog export failed: %s: %s", type(e).__name__, e)
    try:  # static pages, sitemap, robots, JSON-LD and the prerendered home page for search engines and AI crawlers
        import seo_export  # noqa: PLC0415
        seo_export.main()
    except Exception as e:  # noqa: BLE001
        log.error("seo export failed: %s: %s", type(e).__name__, e)
    index = ROOT / "index.html"
    if index.exists():
        stamp = str(int(time.time()))
        index.write_text(re.sub(r'(assets/(?:app|i18n|export)\.(?:js|css)|data/entries\.js)(\?v=\d+)?"', rf'\1?v={stamp}"', index.read_text()))
    if not offline and "--no-prune" not in sys.argv:  # prune images no longer referenced
        used = {w["video"]["poster"] for w in kept if w.get("video", {}).get("poster")} | {i["src"] for w in kept for i in w["images"]} \
            | {o["image"]["src"] for o in orgs + people if o.get("image", {}).get("src")}
        for f in IMG.glob("*.webp") if IMG.exists() else []:
            if f"assets/img/{f.name}" not in used:
                f.unlink()
    vis = sum(bool(w["images"] or w.get("video")) for w in kept)
    log.info("works=%d (visual %d = %.0f%%, video %d, images %d, paper %d) groups=%d people=%d (portrait %d) milestones=%d dropped=%d merged=%d problems=%d",
             len(kept), vis, 100 * vis / max(1, len(kept)), sum(bool(w.get("video")) for w in kept), sum(bool(w["images"]) for w in kept),
             sum(bool(w["paper"]) for w in kept), len(orgs), len(people), sum(bool(p.get("image")) for p in people), len(evs), len(dropped), len(MERGES), len(problems))
    log.info("glossary: concepts=%d distinctions=%d models=%d (diagram %d) methods=%d/%d qualities=%d", len(gloss["concepts"]), len(gloss["distinctions"]),
             len(gloss["models"]), sum(bool(m.get("svg")) for m in gloss["models"]), len(gloss.get("methods") or []), gloss.get("all_methods", 0), len(gloss.get("qualities") or []))
    if HELD:
        log.info("held back (never published, not enriched yet): %d %s", len(HELD), dict(__import__("collections").Counter(x.split(":")[0] for x in HELD)))
    if STALE or UNENRICHED:
        log.info("stale raw records skipped: %d; source records not enriched yet: %d %s", len(STALE), len(UNENRICHED),
                 dict(__import__("collections").Counter(x.split(":")[0] for x in UNENRICHED)))
    log.info("by field: %s", " ".join(f"{f}={sum(w['field'] == f for w in kept)}" for f in subs))


if __name__ == "__main__":
    main()
