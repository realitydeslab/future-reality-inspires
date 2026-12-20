"""Authoring helpers for the curated source lists (data/src/<field>.py). Not public.

W(sub, kind, year, title, creators, venue, url, idea_en, idea_zh, **kw) → one work in the data/SCHEMA.md format.
kw: doi, arxiv, isbn, also=[], modes=[], lenses=[], concept=("en", "zh"), desc=("en", "zh"), note=("en", "zh"),
    keywords=[], start=True, featured=True, amber=True, groups=[], id="…",
    and verification hints: wiki="Wikipedia title", yt="query|channel", img=[{url,kind,credit,licence,source}],
    og=False/True, cover=False, ol=False/True, ol_title="…", expect="text the page title must contain", year_ok=True, nolink=True,
    owner="credit owner for og images", date="YYYY-MM".
O(id, name, type, fields, based_en, based_zh, url, desc_en, desc_zh, **kw) → one group/person (kw: people, known_for, note, wiki, amber, image).
"""
import re
import unicodedata

FIELD = ""
_ids = set()


def slug(s: str, n: int = 4) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    words = [w for w in re.split(r"[^a-z0-9]+", s) if w and w not in {"the", "a", "an", "of", "and", "on", "in", "for", "to", "or"}]
    return "-".join(words[:n]) or "x"


ORG_WORDS = {"foundation", "laboratory", "lab", "institute", "society", "group", "productions", "studios", "unit", "agency",
             "council", "assembly", "office", "commission", "museum", "association", "research", "review", "network",
             "incorporated", "inc", "corporation", "associati", "factory", "exposition", "university", "international"}
PARTICLES = {"le", "van", "von", "de", "der", "den", "da", "di", "du", "la"}


def _surname(creators: str) -> str:
    first = re.sub(r"\(.*?\)|\bet al\.?|\beds?\.", "", creators or "anon")
    first = re.sub(r"(\w)&(\w)", r"\1\2", first).replace("'", "").replace("\u2019", "")
    first = re.split(r",| and | & |;", first)[0].strip()
    parts = [w for w in first.split() if w not in ("Jr.", "Jr", "Sr.")]
    if not parts:
        return "anon"
    if len(parts) > 1 and any(w.lower().strip(".") in ORG_WORDS for w in parts):  # an organisation: its name
        return "-".join([w for w in slug(" ".join(parts), 6).split("-") if w not in ORG_WORDS][:2]) or parts[0]
    i = len(parts) - 1
    while i > 1 and parts[i - 1].lower() in PARTICLES:  # Le Guin, van der Heijden
        i -= 1
    return "".join(parts[i:])


def _roman(s: str) -> str:
    """'郝景芳 (Hao Jingfang)' -> 'Hao Jingfang'; text without CJK is returned unchanged."""
    m = re.search(r"\(([^)]*[A-Za-z][^)]*)\)", s or "")
    return m.group(1) if m and re.search(r"[\u3040-\u9fff]", s) else s


def _idname(creators: str) -> str:
    r = _roman(creators)
    if r != creators:  # romanised Chinese / Japanese name: family name first
        return slug(r.split()[0] if r.split() else "anon", 1)
    sn = _surname(creators)
    return sn if re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)?", sn) else slug(sn.replace("-", ""), 1)


def _idtitle(title: str) -> str:
    return slug(_roman(title))


# readable ids where the creator is a body with a long name
ID_OVERRIDES = {
    "Better Images of AI": "betterimagesofai-2021",
    "Expo 2025 Osaka, Kansai": "expo-2025-osaka-kansai",
    "Afrofuturism: A History of Black Futures": "nmaahc-2023-afrofuturism-history-black-futures",
    "The Future Starts Here": "vam-2018-future-starts-here",
    "Cyberpunk 2077": "cdprojekt-2020-cyberpunk-2077",
    "The Futures Toolkit: Tools for Futures Thinking and Foresight Across UK Government": "go-science-2017-futures-toolkit",
    "Centre for Strategic Futures (Singapore)": "csf-2009-centre-strategic-futures-singapore",
    "Our Common Future": "brundtland-1987-our-common-future",
    "CCRU Writings 1997–2003": "ccru-2017-ccru-writings-1997-2003",
}


HINTS = ("cr", "wiki", "yt", "og", "cover", "ol", "ol_title", "expect", "year_ok", "nolink", "owner", "commons", "person", "pageimg", "wayback", "autoperson", "trusted", "checked")


def W(sub, kind, year, title, creators, venue, url, idea_en, idea_zh, **kw):
    wid = kw.pop("id", None) or ID_OVERRIDES.get(title) or f"{_idname(creators)}-{year}-{_idtitle(title)}"
    base, i = wid, 2
    while wid in _ids:
        wid, i = f"{base}-{i}", i + 1
    _ids.add(wid)
    w = {"id": wid, "title": title, "year": year, "authors": creators, "field": kw.pop("field", FIELD), "sub": sub, "kind": kind,
         "venue": venue, "source_url": url, "idea_en": idea_en, "idea_zh": idea_zh}
    for k in ("also", "modes", "lenses", "keywords", "groups"):
        v = kw.pop(k, None)
        if v:
            w[k] = v
    for k in ("concept", "desc", "note"):
        if kw.get(k):
            en, zh = kw.pop(k)
            name = {"desc": "description"}.get(k, k)
            w[name], w[name + "_zh"] = en, zh
    doi, arxiv = kw.pop("doi", ""), kw.pop("arxiv", "")
    if doi or arxiv:
        w["paper"] = {"doi": doi, "arxiv": arxiv, "venue": venue, "title": kw.pop("ptitle", title), "url": f"https://doi.org/{doi}" if doi else f"https://arxiv.org/abs/{arxiv}"}
        w["status"] = "preprint" if arxiv and not doi else "peer-reviewed" if kind == "paper" else "other"
    else:
        w["status"] = "other"
    cols = kw.pop("collections", [])
    if kw.pop("start", False):
        cols.append("start")
    if kw.pop("amber", False):
        cols.append("amber")
    if kw.pop("classic", False):
        cols.append("classic")
    if cols:
        w["collections"] = cols
    if kw.pop("featured", False):
        w["featured"] = True
    for k in ("isbn", "date", "video"):
        if kw.get(k):
            w[k] = kw.pop(k)
    if kw.get("img"):
        w["img"] = kw.pop("img")
    hint = {k: kw.pop(k) for k in HINTS if k in kw}
    if hint:
        w["_hint"] = hint
    if kw:
        raise TypeError(f"{wid}: unknown keys {sorted(kw)}")
    return w


def O(oid, name, otype, fields, based, based_zh, url, desc_en, desc_zh, **kw):
    o = {"id": oid, "name": name, "type": otype, "fields": fields, "based": based, "based_zh": based_zh, "url": url,
         "description": desc_en, "description_zh": desc_zh}
    if kw.get("note"):
        o["note"], o["note_zh"] = kw.pop("note")
    for k in ("people", "known_for", "amber", "image"):
        if k in kw:
            o[k] = kw.pop(k)
    for k in ("people", "known_for"):  # lists; a comma-separated string is split
        if isinstance(o.get(k), str):
            o[k] = [x.strip() for x in o[k].split(",") if x.strip()]
    hint = {k: kw.pop(k) for k in ("wiki", "og", "nolink") if k in kw}
    if hint:
        o["_hint"] = hint
    if kw:
        raise TypeError(f"{oid}: unknown keys {sorted(kw)}")
    return o
