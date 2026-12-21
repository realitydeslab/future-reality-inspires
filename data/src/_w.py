"""Authoring helpers for the curated source lists (data/src/<field>.py). Not public.

W(sub, kind, year, title, creators, venue, url, idea_en, idea_zh, **kw) → one work in the data/SCHEMA.md format.
kw: doi, arxiv, isbn, also=[], modes=[], lenses=[], concept=("en", "zh"), desc=("en", "zh"), note=("en", "zh"),
    keywords=[], start=True, featured=True, amber=True, groups=[], id="…",
    and verification hints: wiki="Wikipedia title", yt="query|channel", img=[{url,kind,credit,licence,source}],
    og=False/True, cover=False, ol=False/True, ol_title="…", expect="text the page title must contain", year_ok=True, nolink=True,
    owner="credit owner for og images", date="YYYY-MM".
O(id, name, type, fields, based_en, based_zh, url, desc_en, desc_zh, **kw) → one group (kw: people, known_for, note, wiki, amber, image, founded).
P(name, born, died, country, roles, fields, desc_en, desc_zh, **kw) → one person (kw: zh, wiki, url, known_for=[], id, portrait=False, amber).
C(id, en, zh, family, def_en, def_zh, **kw) → one concept (kw: by, year, source="work id", cite, url, field, see=[], vs=[], aka=[], aka_zh=[]).
X(id, en, zh, terms, intro_en, intro_zh, rows, **kw) → one distinction table; rows = [(aspect_en, aspect_zh, [(en, zh) per term])] (kw: sources=[], family).
M(id, en, zh, year, by, summary_en, summary_zh, **kw) → one model of the future (kw: parts, read, limits, sources=[], cite, url, family, diagram, field).
E(year, en, zh, text_en, text_zh, **kw) → one milestone (kw: kind, fields=[], work, url, wiki, id).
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


HINTS = ("cr", "wiki", "yt", "og", "cover", "ol", "ol_title", "expect", "year_ok", "nolink", "owner", "commons", "person", "pageimg", "wayback", "autoperson", "trusted", "checked", "logo")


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
    for k in ("people", "known_for", "amber", "image", "founded", "closed"):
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


ROLES = {"futurist", "theorist", "designer", "artist", "architect", "writer", "filmmaker", "musician", "scientist", "technologist", "forecaster", "organiser", "critic", "curator"}
_pids, _cids = set(), set()


def _pair(kw, k, o):
    if kw.get(k):
        o[k], o[k + "_zh"] = kw.pop(k)


def P(name, born, died, country, roles, fields, desc_en, desc_zh, **kw):
    """A person. born/died: years (None if unknown / living). roles: from ROLES. fields: field ids, most important first."""
    pid = kw.pop("id", None) or slug(_roman(name), 6)
    if pid in _pids:
        raise ValueError(f"duplicate person {pid}")
    _pids.add(pid)
    bad = set(roles) - ROLES
    if bad:
        raise ValueError(f"{pid}: unknown roles {sorted(bad)}")
    p = {"id": pid, "name": name, "born": born, "died": died, "country": country, "roles": list(roles), "fields": list(fields),
         "description": desc_en, "description_zh": desc_zh}
    for k in ("zh", "url", "known_for", "amber", "image", "works"):
        if kw.get(k):
            p[k] = kw.pop(k)
    hint = {k: kw.pop(k) for k in ("wiki", "portrait", "year_ok", "checked") if k in kw}
    if hint:
        p["_hint"] = hint
    if kw:
        raise TypeError(f"{pid}: unknown keys {sorted(kw)}")
    return p


def C(cid, en, zh, family, def_en, def_zh, **kw):
    """A concept (glossary term). family: a concept-family id from data/taxonomy.json. source: id of a work in this site that
    introduced or best explains the term; or cite="Author (year), Title" + url for a source that is not a work here."""
    if cid in _cids:
        raise ValueError(f"duplicate concept {cid}")
    _cids.add(cid)
    c = {"id": cid, "en": en, "zh": zh, "family": family, "def_en": def_en, "def_zh": def_zh}
    for k in ("by", "year", "source", "cite", "url", "field", "see", "vs", "aka", "aka_zh", "example", "example_zh"):
        if kw.get(k):
            c[k] = kw.pop(k)
    _pair(kw, "note", c)
    if kw:
        raise TypeError(f"{cid}: unknown keys {sorted(kw)}")
    return c


def X(xid, en, zh, terms, intro_en, intro_zh, rows, **kw):
    """A distinction: a side-by-side table of terms that are often confused. terms: concept ids, in column order.
    rows: [(aspect_en, aspect_zh, [(cell_en, cell_zh), ... one per term])]."""
    for r in rows:
        if len(r[2]) != len(terms):
            raise ValueError(f"{xid}: row {r[0]!r} has {len(r[2])} cells for {len(terms)} terms")
    x = {"id": xid, "en": en, "zh": zh, "terms": list(terms), "intro_en": intro_en, "intro_zh": intro_zh,
         "rows": [{"en": a, "zh": b, "cells": [{"en": c[0], "zh": c[1]} for c in cells]} for a, b, cells in rows]}
    for k in ("sources", "family", "takeaway_en", "takeaway_zh"):
        if kw.get(k):
            x[k] = kw.pop(k)
    if kw:
        raise TypeError(f"{xid}: unknown keys {sorted(kw)}")
    return x


def M(mid, en, zh, year, by, summary_en, summary_zh, **kw):
    """A model of the future (a diagram people use to think about futures). parts: [(en, zh, desc_en, desc_zh)].
    read/limits: (en, zh) pairs: how to read it, and what it is criticised for. sources: work ids. diagram: file stem in assets/models/."""
    m = {"id": mid, "en": en, "zh": zh, "year": year, "by": by, "summary_en": summary_en, "summary_zh": summary_zh}
    if kw.get("parts"):
        m["parts"] = [{"en": a, "zh": b, "desc_en": c, "desc_zh": d} for a, b, c, d in kw.pop("parts")]
    for k in ("read", "limits", "lineage"):
        _pair(kw, k, m)
    for k in ("sources", "cite", "url", "family", "diagram", "field", "see", "concepts"):
        if kw.get(k):
            m[k] = kw.pop(k)
    if kw:
        raise TypeError(f"{mid}: unknown keys {sorted(kw)}")
    return m


def E(year, en, zh, text_en, text_zh, **kw):
    """A milestone in the history of the future. kind: founding | publication | event | coinage | policy | technology."""
    e = {"id": kw.pop("id", None) or f"{year}-{slug(en, 5)}", "year": year, "en": en, "zh": zh, "text_en": text_en, "text_zh": text_zh,
         "kind": kw.pop("kind", "event")}
    for k in ("fields", "work", "url", "people", "org", "date"):
        if kw.get(k):
            e[k] = kw.pop(k)
    hint = {k: kw.pop(k) for k in ("wiki", "checked") if k in kw}
    if hint:
        e["_hint"] = hint
    if kw:
        raise TypeError(f"{e['id']}: unknown keys {sorted(kw)}")
    return e


def N(nid, lane, year, en, zh, by, parents, desc_en="", desc_zh="", **kw):
    """A node of the method family tree. lane: a lane id from LANES in data/src/methodtree.py. year: when the method took
    the form named here (integer; negative = BCE). by: who. parents: ids of the methods it grew out of (drawn as solid lines);
    weak=[ids]: looser influences (dashed lines). works: ids of works on this site that introduce or teach the method.
    concept / model: id of the glossary term or model for it. key=True: a main node (drawn larger)."""
    n = {"id": nid, "lane": lane, "year": year, "en": en, "zh": zh, "by": by, "parents": list(parents or []), "desc_en": desc_en, "desc_zh": desc_zh}
    for k in ("weak", "works", "concept", "model", "until", "aka", "aka_zh", "cite", "url", "key", "year_note"):
        if kw.get(k):
            n[k] = kw.pop(k)
    _pair(kw, "note", n)
    if kw:
        raise TypeError(f"{nid}: unknown keys {sorted(kw)}")
    return n


def Q(qid, en, zh, low_en, low_zh, high_en, high_zh, def_en="", def_zh="", **kw):
    """A quality of speculation: one dimension on which ways of making futures differ. low / high: the two poles.
    sources: ids of works on this site; cite: references not on the site (list of strings); concepts: glossary ids."""
    q = {"id": qid, "en": en, "zh": zh, "low_en": low_en, "low_zh": low_zh, "high_en": high_en, "high_zh": high_zh, "def_en": def_en, "def_zh": def_zh}
    for k in ("sources", "cite", "concepts", "ask_en", "ask_zh"):
        if kw.get(k):
            q[k] = kw.pop(k)
    _pair(kw, "example", q)
    _pair(kw, "note", q)
    if kw:
        raise TypeError(f"{qid}: unknown keys {sorted(kw)}")
    return q


def S(sid, branch, year, en, zh, by, parents, desc_en="", desc_zh="", **kw):
    """A school or lineage in the family tree of masters (data/src/lineage.py). branch: a BRANCHES id. year: when the school
    took shape. by: its masters, as text. parents: ids of schools it grew out of (solid); weak=[ids]: looser influence (dashed).
    kw: until, base (institution / city, en), base_zh, people=[person ids], orgs=[org ids], methods=[methodtree ids],
    teleology=[TELEOLOGIES ids], teleology_note=(en, zh), quality={quality id: 0..3}, quality_note=(en, zh),
    rtd=[RTD ids], rtd_note=(en, zh), venue=(en, zh), books=[work ids], cite=[full references], url, key=True, year_note."""
    s = {"id": sid, "lane": branch, "year": year, "en": en, "zh": zh, "by": by, "parents": list(parents or []), "desc_en": desc_en, "desc_zh": desc_zh}
    for k in ("weak", "until", "base", "base_zh", "people", "orgs", "methods", "teleology", "quality", "rtd", "books", "cite", "url", "key", "year_note"):
        if kw.get(k):
            s[k] = kw.pop(k)
    for k in ("teleology_note", "quality_note", "rtd_note", "venue"):
        _pair(kw, k, s)
    if kw:
        raise TypeError(f"{sid}: unknown keys {sorted(kw)}")
    return s


def L(a, b, kind, year, evidence, **kw):
    """A typed link between masters, groups and schools: a, b = person, org or school ids. kind: studied-with | taught |
    worked-in | co-authored | founded | cites-as-origin | influenced. year: int or "1994–2004". evidence: source opened (URL or ref)."""
    x = {"a": a, "b": b, "kind": kind, "year": year, "evidence": evidence}
    _pair(kw, "note", x)
    if kw:
        raise TypeError(f"{a}->{b}: unknown keys {sorted(kw)}")
    return x


def V(vid, group, en, zh, def_en, def_zh, **kw):
    """A verb of futuring in the Meta Future lexicon (data/src/metafuture.py). group: a GROUPS id. def: what the act is
    (30–70 words). kw: concepts=[glossary ids], ety=(en, zh) etymology, zh_words="预测、预报" (Chinese words for it),
    dims={dimension id: value id} on DIMENSIONS, by="who theorised it", vs=[other verb ids it is often confused with],
    vs_note=(en, zh) how it differs from them, example=(en, zh), fails=(en, zh) how it goes wrong or is checked,
    sources=[work ids], cite=[full references], key=True."""
    v = {"id": vid, "group": group, "en": en, "zh": zh, "def_en": def_en, "def_zh": def_zh}
    for k in ("concepts", "zh_words", "dims", "by", "vs", "sources", "cite", "key", "url"):
        if kw.get(k):
            v[k] = kw.pop(k)
    for k in ("ety", "vs_note", "example", "fails"):
        _pair(kw, k, v)
    if kw:
        raise TypeError(f"{vid}: unknown keys {sorted(kw)}")
    return v


def LV(lid, order, en, zh, def_en, def_zh, **kw):
    """A level on the ladder of anticipation (who or what runs ahead of the present: cell, brain, animal, person, society,
    science, machine, meta). order: 0.. bottom to top. kw: examples=[(en, zh)], concepts=[ids], sources=[work ids],
    cite=[full references], by="who described it", meta=(en, zh) what 'predicting the prediction' means at this level."""
    x = {"id": lid, "order": order, "en": en, "zh": zh, "def_en": def_en, "def_zh": def_zh}
    for k in ("concepts", "sources", "cite", "by", "url"):
        if kw.get(k):
            x[k] = kw.pop(k)
    if kw.get("examples"):
        x["examples"] = [{"en": a, "zh": b} for a, b in kw.pop("examples")]
    _pair(kw, "meta", x)
    if kw:
        raise TypeError(f"{lid}: unknown keys {sorted(kw)}")
    return x
