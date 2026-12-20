#!/usr/bin/env python3
"""Check that media and paper links are real and live, and find images you may use.

Usage:
  python3 tools/check_media.py <url> [<url> ...]     # video (YouTube/Vimeo/X/mp4) or image URL
  python3 tools/check_media.py --doi <doi> [...]     # Crossref: title, authors, year, venue, type, licence (is_cc)
  python3 tools/check_media.py --arxiv <id> [...]    # arXiv abs page: title, authors, date, licence (is_cc)
  python3 tools/check_media.py --pmid <pmid> [...]   # PubMed E-utilities: title, journal, year, DOI, PMCID
  python3 tools/check_media.py --og <page-url>       # image candidates on a project / lab page (og:image first)
  python3 tools/check_media.py --figs <arXiv id | PMCxxxx>   # figures of an OPEN-LICENCE paper (CC BY etc.), with licence
  python3 tools/check_media.py --page <url>          # does a web page load (status, final URL, <title>)
Prints one JSON line per item with "ok".
"""
import html as htmllib
import json
import re
import sys
import time
import urllib.parse
import urllib.request

from check_video import UA, check as check_video, parse as parse_video

TRANSIENT = re.compile(r"HTTP Error (429|5\d\d)|timed out|Temporary failure|Connection reset|RemoteDisconnected|nodename nor servname|Name or service not known|getaddrinfo failed")
BOT_UA = {"User-Agent": "inspire-catalog-linkcheck/2.0 (static bibliography builder; low request rate)"}
CC = re.compile(r"creativecommons\.org/(licenses|publicdomain)/(by|by-sa|zero|mark)(/|-)", re.I)
CC_NC = re.compile(r"creativecommons\.org/licenses/by-nc", re.I)


def _open(url: str, headers: dict | None = None, timeout: int = 25, tries: int = 3):
    """urlopen with retry and backoff on rate limits and server errors."""
    base = BOT_UA if any(h in url for h in ("wikimedia.org", "wikipedia.org", "wikidata.org", "openlibrary.org", "crossref.org", "ncbi.nlm.nih.gov/entrez")) else UA
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={**base, **(headers or {})}), timeout=timeout)
        except Exception as e:  # noqa: BLE001 - retried only when transient
            if i == tries - 1 or not TRANSIENT.search(f"{type(e).__name__}: {e}"):
                raise
            time.sleep(3 * (i + 1))
    raise RuntimeError("unreachable")


def _text(url: str, limit: int = 2_000_000, headers: dict | None = None) -> str:
    with _open(url, headers) as r:
        return r.read(limit).decode("utf-8", "replace")


def transient(res: dict) -> bool:
    """A failure that says nothing about the link itself (rate limit, server hiccup, timeout)."""
    return not res.get("ok") and bool(TRANSIENT.search(res.get("error") or ""))


def licence_kind(url: str) -> str:
    """'cc-by' (any CC licence that allows reuse with credit, incl. NC for a non-commercial site), 'cc0', or ''."""
    if not url:
        return ""
    if re.search(r"publicdomain/zero|publicdomain/mark", url, re.I):
        return "cc0"
    m = re.search(r"creativecommons\.org/licenses/([a-z-]+)/([\d.]+)", url, re.I)
    return f"cc-{m.group(1).lower()}-{m.group(2)}" if m else ""


def _is_image(head: bytes) -> bool:
    return head.startswith((b"\x89PNG", b"\xff\xd8\xff", b"GIF8")) or (head[:4] == b"RIFF" and head[8:12] == b"WEBP")


def check_image(url: str) -> dict:
    """An image URL is ok when it answers 200/206 with an image content type (or image magic bytes)."""
    try:
        with _open(url, {"Range": "bytes=0-2047", "Accept": "image/avif,image/webp,image/*,*/*;q=0.8"}) as r:
            ctype = r.headers.get("Content-Type", "")
            head = r.read(16)
            ok = r.status in (200, 206) and (ctype.startswith("image/") or _is_image(head))
            return {"url": url, "ok": ok, "type": "image", "content_type": ctype, **({} if ok else {"error": f"content-type {ctype}"})}
    except Exception as e:  # noqa: BLE001
        return {"url": url, "ok": False, "type": "image", "error": f"{type(e).__name__}: {e}"}


def check_url(url: str) -> dict:
    if parse_video(url)[0] or re.search(r"\.(mp4|webm|mov)(\?|$)", url):
        return {**check_video(url), "type": "video"}
    return check_image(url)


def check_page(url: str) -> dict:
    try:
        with _open(url) as r:
            body = r.read(400_000).decode("utf-8", "replace")
            t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
            return {"url": url, "ok": r.status < 400, "type": "page", "status": r.status, "final_url": r.geturl(),
                    "title": htmllib.unescape(re.sub(r"\s+", " ", t.group(1))).strip()[:200] if t else ""}
    except Exception as e:  # noqa: BLE001
        code = getattr(e, "code", None)
        # many publishers answer scripts with 403 (bot wall) while the page works in a browser
        return {"url": url, "ok": False, "type": "page", "status": code, "error": f"{type(e).__name__}: {e}",
                **({"bot_wall": True} if code in (401, 403, 418, 429) else {})}


def check_doi(doi: str) -> dict:
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi.strip())
    try:
        with _open(f"https://api.crossref.org/works/{urllib.parse.quote(doi)}") as r:
            m = json.loads(r.read())["message"]
        year = next((m[k]["date-parts"][0][0] for k in ("published-print", "published-online", "issued", "created") if m.get(k, {}).get("date-parts", [[None]])[0][0]), None)
        lic = [x.get("URL", "") for x in m.get("license", [])]
        cc = next((u for u in lic if CC.search(u) or CC_NC.search(u)), "")
        authors = [" ".join(filter(None, [a.get("given"), a.get("family")])) or a.get("name", "") for a in m.get("author", [])]
        return {"doi": doi, "ok": True, "type": "doi", "title": htmllib.unescape(re.sub(r"<[^>]+>", "", (m.get("title") or [""])[0])),
                "authors": authors[:6] + (["…"] if len(authors) > 6 else []), "n_authors": len(authors),
                "year": year, "venue": (m.get("container-title") or [""])[0] or (m.get("institution") or [{}])[0].get("name", ""),
                "crossref_type": m.get("type"), "preprint": m.get("type") == "posted-content" or m.get("subtype") == "preprint",
                "licence": cc or (lic[0] if lic else ""), "is_cc": bool(cc), "url": f"https://doi.org/{doi}"}
    except Exception as e:  # noqa: BLE001
        try:  # not a Crossref DOI: DataCite (figshare, repositories) or any registered handle
            with _open(f"https://api.datacite.org/dois/{urllib.parse.quote(doi)}") as r:
                a = json.loads(r.read())["data"]["attributes"]
            return {"doi": doi, "ok": True, "type": "doi", "title": (a.get("titles") or [{}])[0].get("title", ""),
                    "authors": [c.get("name", "") for c in a.get("creators", [])][:6], "year": a.get("publicationYear"),
                    "venue": a.get("publisher", ""), "crossref_type": "datacite", "preprint": False, "licence": "", "is_cc": False, "url": f"https://doi.org/{doi}"}
        except Exception:  # noqa: BLE001
            return {"doi": doi, "ok": False, "type": "doi", "error": f"{type(e).__name__}: {e}"}


def _arxiv_id(aid: str) -> str:
    aid = re.sub(r"^https?://(export\.)?arxiv\.org/(abs|pdf|html)/", "", aid.strip()).removesuffix(".pdf")
    return re.sub(r"v\d+$", "", aid)


def check_arxiv(aid: str) -> dict:
    """Read the arXiv abs page (the export API is often rate-limited): title, authors, date, licence, journal ref."""
    aid = _arxiv_id(aid)
    try:
        page = _text(f"https://arxiv.org/abs/{aid}", 400_000)
        meta = lambda n: [htmllib.unescape(x) for x in re.findall(rf'<meta name="{n}" content="([^"]*)"', page)]  # noqa: E731
        title = (meta("citation_title") or [""])[0]
        if not title:
            return {"arxiv": aid, "ok": False, "type": "arxiv", "error": "not found"}
        date = (meta("citation_date") or meta("citation_online_date") or [""])[0]
        lic = re.search(r'abs-license"><a href="([^"]+)"', page)
        jref = re.search(r'<td class="tablecell jref">(.*?)</td>', page, re.S)
        authors = meta("citation_author")
        time.sleep(1.0)
        lu = lic.group(1) if lic else ""
        return {"arxiv": aid, "ok": True, "type": "arxiv", "title": re.sub(r"\s+", " ", title).strip(),
                "authors": authors[:6] + (["…"] if len(authors) > 6 else []), "n_authors": len(authors),
                "year": int(date[:4]) if date[:4].isdigit() else None, "date": date.replace("/", "-"),
                "licence": lu, "is_cc": bool(CC.search(lu) or CC_NC.search(lu)),
                "journal_ref": re.sub(r"\s+", " ", jref.group(1)).strip() if jref else "", "url": f"https://arxiv.org/abs/{aid}"}
    except Exception as e:  # noqa: BLE001
        return {"arxiv": aid, "ok": False, "type": "arxiv", "error": f"{type(e).__name__}: {e}"}


def check_pmid(pmid: str) -> dict:
    pmid = re.sub(r"\D", "", pmid)
    time.sleep(0.5)  # NCBI allows ~3 requests/s without a key
    try:
        d = json.loads(_text(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pmid}&retmode=json"))
        r = d["result"].get(pmid)
        if not r or r.get("error"):
            return {"pmid": pmid, "ok": False, "type": "pmid", "error": "not found"}
        ids = {a["idtype"]: a["value"] for a in r.get("articleids", [])}
        time.sleep(0.4)
        return {"pmid": pmid, "ok": True, "type": "pmid", "title": htmllib.unescape(r.get("title", "")).rstrip("."),
                "authors": [a["name"] for a in r.get("authors", [])][:6], "journal": r.get("fulljournalname") or r.get("source"),
                "year": int(r.get("pubdate", "0")[:4] or 0) or None, "pubtype": r.get("pubtype"), "doi": ids.get("doi", ""),
                "pmcid": ids.get("pmc", ""), "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"}
    except Exception as e:  # noqa: BLE001
        return {"pmid": pmid, "ok": False, "type": "pmid", "error": f"{type(e).__name__}: {e}"}


def og_images(page: str) -> dict:
    """Image candidates on a page: og:image, twitter:image, then large-looking <img> sources."""
    try:
        html = _text(page, 800_000)
    except Exception as e:  # noqa: BLE001
        return {"url": page, "ok": False, "error": f"{type(e).__name__}: {e}"}
    found: list[str] = []
    for pat in (r'<meta[^>]+(?:property|name)=["\'](?:og:image(?::secure_url)?|twitter:image(?::src)?)["\'][^>]+content=["\']([^"\']+)',
                r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+(?:property|name)=["\'](?:og:image|twitter:image)["\']',
                r'<img[^>]+src=["\']([^"\']+)["\']', r'<video[^>]+poster=["\']([^"\']+)["\']'):
        for m in re.findall(pat, html, re.I):
            u = urllib.parse.urljoin(page, htmllib.unescape(m))
            if u.startswith("http") and u not in found and not re.search(r"(logo|icon|avatar|sprite|pixel|badge|\.svg)", u, re.I):
                found.append(u)
    vids = list(dict.fromkeys(re.findall(r'(?:youtube\.com/embed/|youtube-nocookie\.com/embed/|youtu\.be/|youtube\.com/watch\?v=)([\w-]{11})', html)))
    mp4 = list(dict.fromkeys(urllib.parse.urljoin(page, m) for m in re.findall(r'(?:src|href)=["\']([^"\']+\.mp4)', html)))
    checked = [check_image(u) for u in found[:10]]
    return {"url": page, "ok": any(c["ok"] for c in checked), "candidates": [c["url"] for c in checked if c["ok"]],
            "youtube": [f"https://www.youtube.com/watch?v={v}" for v in vids[:5]], "mp4": mp4[:5]}


def figures(ident: str) -> dict:
    """Figure URLs of an open-licence paper: arXiv (HTML version) or PubMed Central. Returns the licence; use figures
    ONLY when is_cc is true, and credit them (authors, venue, licence)."""
    ident = ident.strip()
    if re.match(r"(?i)^PMC\d+$", ident):
        num = ident[3:]
        try:
            xml = _text(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={num}&retmode=xml")
            lic = re.search(r"<ali:license_ref[^>]*>([^<]+)<", xml) or re.search(r'<license[^>]+xlink:href="([^"]+)"', xml) \
                or re.search(r'xlink:href="(https?://creativecommons\.org/[^"]+)"', xml)
            lu = lic.group(1) if lic else ""
            page = _text(f"https://pmc.ncbi.nlm.nih.gov/articles/PMC{num}/")
            figs = list(dict.fromkeys(re.findall(r'https://cdn\.ncbi\.nlm\.nih\.gov/pmc/blobs/[^"\s]+?\.(?:jpg|png|gif|webp)', page)))
            return {"id": ident, "ok": bool(figs), "licence": lu, "is_cc": bool(CC.search(lu) or CC_NC.search(lu)),
                    "figures": figs[:8], "source": f"https://pmc.ncbi.nlm.nih.gov/articles/PMC{num}/"}
        except Exception as e:  # noqa: BLE001
            return {"id": ident, "ok": False, "error": f"{type(e).__name__}: {e}"}
    aid = _arxiv_id(ident)
    meta = check_arxiv(aid)
    try:
        with _open(f"https://arxiv.org/html/{aid}") as r:
            base, page = r.geturl(), r.read(3_000_000).decode("utf-8", "replace")
        figs = [urllib.parse.urljoin(base, m) for m in re.findall(r'<img[^>]+src="([^"]+\.(?:png|jpe?g|gif))"', page, re.I)]
        figs = [f for f in dict.fromkeys(figs) if "static.arxiv.org" not in f and "/icons/" not in f]
    except Exception as e:  # noqa: BLE001
        figs = []
        meta["html_error"] = f"{type(e).__name__}: {e}"
    return {"id": aid, "ok": bool(figs), "licence": meta.get("licence", ""), "is_cc": meta.get("is_cc", False), "title": meta.get("title"),
            "figures": figs[:8], "source": f"https://arxiv.org/html/{aid}"}


if __name__ == "__main__":
    args = sys.argv[1:]
    fn = check_url
    modes = {"--doi": check_doi, "--arxiv": check_arxiv, "--pmid": check_pmid, "--og": og_images, "--figs": figures, "--page": check_page}
    for a in args:
        if a in modes:
            fn = modes[a]
            continue
        print(json.dumps(fn(a), ensure_ascii=False), flush=True)
