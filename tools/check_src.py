#!/usr/bin/env python3
"""Lint one curated source list before enriching it.  Usage: python3 tools/check_src.py <stem> [--quiet]
Checks taxonomy ids, vocabularies, text lengths, missing Chinese, duplicates inside the file and against the other source files."""
import importlib.util
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "src"
sys.path.insert(0, str(SRC))
import _w  # noqa: E402

TAX = json.loads((ROOT / "data" / "taxonomy.json").read_text())
SUBS = {f["id"]: {s["id"] for s in f["subs"]} for f in TAX["fields"]}
KINDS, LENSES, MODES = ({x[0] for x in TAX[k]} for k in ("kinds", "lenses", "modes"))
OTYPES, FAMS = {x[0] for x in TAX["org_types"]}, {x[0] for x in TAX["families"]}
EKINDS = {"founding", "publication", "event", "coinage", "policy", "technology"}
CJK = re.compile(r"[一-鿿]")


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").lower()
    s = re.split(r"[:(（]", s)[0]
    return re.sub(r"[^a-z0-9一-鿿]+", " ", re.sub(r"^(the|a|an) ", "", s.strip())).strip()


def load(path):
    _w._ids.clear(); _w._pids.clear(); _w._cids.clear()
    spec = importlib.util.spec_from_file_location("src_" + path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    stem = sys.argv[1]
    errs, warns = [], []
    others = {}
    for p in sorted(SRC.glob("*.py")):
        if p.name.startswith("_") or p.stem == stem:
            continue
        try:
            others[p.stem] = load(p)
        except Exception as e:  # noqa: BLE001
            warns.append(f"(could not load {p.name}: {type(e).__name__}: {e})")
    mod = load(SRC / f"{stem}.py")
    works = getattr(mod, "WORKS", [])
    all_ids = {w["id"] for m in others.values() for w in getattr(m, "WORKS", [])} | {w["id"] for w in works}
    other_titles = {}
    for name, m in others.items():
        for w in getattr(m, "WORKS", []):
            other_titles.setdefault((norm(w["title"]), w.get("year")), (name, w["id"]))
    seen = {}
    for w in works:
        i = w["id"]
        if w["field"] not in SUBS:
            errs.append(f"{i}: unknown field {w['field']}")
        elif w["sub"] not in SUBS[w["field"]]:
            errs.append(f"{i}: unknown sub-field {w['field']}/{w['sub']} (valid: {sorted(SUBS[w['field']])})")
        if w["kind"] not in KINDS:
            errs.append(f"{i}: unknown kind {w['kind']}")
        for k, vocab in (("lenses", LENSES), ("modes", MODES), ("also", set(SUBS))):
            bad = set(w.get(k) or []) - vocab
            if bad:
                errs.append(f"{i}: unknown {k} {sorted(bad)}")
        if not isinstance(w.get("year"), int):
            errs.append(f"{i}: year must be an integer")
        if not w.get("authors"):
            warns.append(f"{i}: no creators")
        en, zh = w.get("idea_en", ""), w.get("idea_zh", "")
        if not en or not zh:
            errs.append(f"{i}: idea_en and idea_zh are required")
        if len(en.split()) > 32:
            warns.append(f"{i}: idea_en has {len(en.split())} words (max 28)")
        if zh and not CJK.search(zh):
            errs.append(f"{i}: idea_zh has no Chinese")
        if len(zh) > 75:
            warns.append(f"{i}: idea_zh has {len(zh)} characters (max 60)")
        if re.search(r"(?i)\b(groundbreaking|seminal|delves?|explores?|landmark)\b", en):
            warns.append(f"{i}: idea_en uses a stock word ({re.search(r'(?i)groundbreaking|seminal|delves?|explores?|landmark', en).group(0)})")
        key = (norm(w["title"]), w.get("year"))
        if key in seen:
            errs.append(f"{i}: duplicate of {seen[key]} in this file")
        seen[key] = i
        if key in other_titles:
            warns.append(f"{i}: also in {other_titles[key][0]}.py as {other_titles[key][1]}: keep one (the owner field), list the other field in its `also`")
        if "utm_" in (w.get("source_url") or ""):
            errs.append(f"{i}: tracking parameters in url")
    for p in getattr(mod, "PEOPLE", []):
        bad = set(p["fields"]) - set(SUBS)
        if bad or not p["fields"]:
            errs.append(f"person {p['id']}: bad fields {sorted(bad)}")
        if not CJK.search(p.get("description_zh", "")):
            errs.append(f"person {p['id']}: description_zh has no Chinese")
        if len(p.get("description", "").split()) > 34:
            warns.append(f"person {p['id']}: description has {len(p['description'].split())} words (max 30)")
    oids = Counter(o["id"] for o in getattr(mod, "ORGS", []))
    for o in getattr(mod, "ORGS", []):
        if o["type"] not in OTYPES:
            errs.append(f"group {o['id']}: unknown type {o['type']} (valid: {sorted(OTYPES)})")
        bad = set(o["fields"]) - set(SUBS)
        if bad or not o["fields"]:
            errs.append(f"group {o['id']}: bad fields {sorted(bad)}")
        if oids[o["id"]] > 1:
            errs.append(f"group {o['id']}: duplicate id")
    for e in getattr(mod, "EVENTS", []):
        if e["kind"] not in EKINDS:
            errs.append(f"milestone {e['id']}: unknown kind {e['kind']} (valid: {sorted(EKINDS)})")
        bad = set(e.get("fields") or []) - set(SUBS)
        if bad:
            errs.append(f"milestone {e['id']}: bad fields {sorted(bad)}")
        if e.get("work") and e["work"] not in all_ids:
            errs.append(f"milestone {e['id']}: work {e['work']} not found")
        if not CJK.search(e.get("zh", "")):
            errs.append(f"milestone {e['id']}: zh has no Chinese")
    cids = {c["id"] for m in list(others.values()) + [mod] for c in getattr(m, "CONCEPTS", [])}
    for c in getattr(mod, "CONCEPTS", []):
        if c["family"] not in FAMS:
            errs.append(f"concept {c['id']}: unknown family {c['family']}")
        if not c["def_en"].strip() or not c["def_zh"].strip():
            errs.append(f"concept {c['id']}: not written yet (def_en / def_zh empty)")
            continue
        if not CJK.search(c["def_zh"]):
            errs.append(f"concept {c['id']}: def_zh has no Chinese")
        if len(c["def_en"].split()) < 12:
            warns.append(f"concept {c['id']}: def_en is very short ({len(c['def_en'].split())} words)")
        if not c.get("by") and not c.get("year"):
            warns.append(f"concept {c['id']}: no by / year (say who introduced the term and when, or by='traditional')")
        if (c.get("example") and not c.get("example_zh")) or (c.get("example_zh") and not c.get("example")):
            errs.append(f"concept {c['id']}: example needs both languages")
        if c.get("source") and c["source"] not in all_ids:
            errs.append(f"concept {c['id']}: source work {c['source']} not found (use an id from data/src, or cite= and url=)")
        if not c.get("source") and not c.get("cite"):
            warns.append(f"concept {c['id']}: no source or cite")
        for k in ("see", "vs"):
            for r in c.get(k) or []:
                if r not in cids:
                    errs.append(f"concept {c['id']}: {k} → unknown concept {r}")
        if len(c["def_en"].split()) > 70:
            warns.append(f"concept {c['id']}: def_en has {len(c['def_en'].split())} words (max 60)")
    xids = Counter(x["id"] for x in getattr(mod, "DISTINCTIONS", []))
    for x in getattr(mod, "DISTINCTIONS", []):
        if xids[x["id"]] > 1:
            errs.append(f"distinction {x['id']}: duplicate id")
        for t in x["terms"]:
            if t not in cids:
                errs.append(f"distinction {x['id']}: unknown concept {t}")
        if len(x["rows"]) < 3:
            warns.append(f"distinction {x['id']}: only {len(x['rows'])} rows")
        if not x.get("takeaway_en") or not x.get("takeaway_zh"):
            warns.append(f"distinction {x['id']}: no takeaway_en / takeaway_zh")
        if not x.get("sources"):
            warns.append(f"distinction {x['id']}: no sources")
        for r in x["rows"]:
            for t, cell in zip(x["terms"], r["cells"]):
                if not cell["en"].strip() or not CJK.search(cell["zh"] or ""):
                    errs.append(f"distinction {x['id']}: row {r['en']!r}, column {t}: empty cell or no Chinese")
                elif len(cell["en"].split()) > 34:
                    warns.append(f"distinction {x['id']}: row {r['en']!r}, column {t}: {len(cell['en'].split())} words (max 30)")
    for m in getattr(mod, "MODELS", []):
        for sid in m.get("sources") or []:
            if sid not in all_ids:
                errs.append(f"model {m['id']}: source work {sid} not found")
        if m.get("diagram") and not (ROOT / "assets" / "models" / f"{m['diagram']}.svg").exists():
            errs.append(f"model {m['id']}: assets/models/{m['diagram']}.svg not found")
    mids = {m["id"] for mm in list(others.values()) + [mod] for m in getattr(mm, "MODELS", [])}
    nodes = getattr(mod, "METHODS", [])
    if nodes:
        lanes = {x[0] for x in getattr(mod, "LANES", [])}
        nid = Counter(n["id"] for n in nodes)
        year = {n["id"]: n["year"] for n in nodes}
        for n in nodes:
            i = n["id"]
            if nid[i] > 1:
                errs.append(f"method {i}: duplicate id")
            if n["lane"] not in lanes:
                errs.append(f"method {i}: unknown lane {n['lane']}")
            if not isinstance(n["year"], int):
                errs.append(f"method {i}: year must be an integer")
            for k in ("parents", "weak"):
                for r in n.get(k) or []:
                    if r not in nid:
                        errs.append(f"method {i}: {k} → unknown method {r}")
                    elif isinstance(n["year"], int) and year[r] > n["year"]:
                        warns.append(f"method {i} ({n['year']}): {k} {r} is later ({year[r]})")
            for wid in n.get("works") or []:
                if wid not in all_ids:
                    errs.append(f"method {i}: work {wid} not found")
            if n.get("concept") and n["concept"] not in cids:
                errs.append(f"method {i}: unknown concept {n['concept']}")
            if n.get("model") and n["model"] not in mids:
                warns.append(f"method {i}: model {n['model']} not (yet) in data/src/models_*.py")
            if not n["desc_en"].strip() or not n["desc_zh"].strip():
                errs.append(f"method {i}: not written yet (desc_en / desc_zh empty)")
            elif not CJK.search(n["desc_zh"]):
                errs.append(f"method {i}: desc_zh has no Chinese")
            elif len(n["desc_en"].split()) > 60:
                warns.append(f"method {i}: desc_en has {len(n['desc_en'].split())} words (max 50)")
            if not n.get("works") and not n.get("cite"):
                warns.append(f"method {i}: no works and no cite")
        quals = getattr(mod, "QUALITIES", [])
        for q in quals:
            if not q["def_en"].strip() or not CJK.search(q["def_zh"] or ""):
                errs.append(f"quality {q['id']}: not written yet (def_en / def_zh)")
            for c in q.get("concepts") or []:
                if c not in cids:
                    errs.append(f"quality {q['id']}: unknown concept {c}")
            for wid in q.get("sources") or []:
                if wid not in all_ids:
                    errs.append(f"quality {q['id']}: source work {wid} not found")
            if not q.get("sources") and not q.get("cite"):
                warns.append(f"quality {q['id']}: no sources and no cite")
        rows = {r[0]: r for r in getattr(mod, "MATRIX_METHODS", [])}
        matrix = getattr(mod, "MATRIX", {})
        for rid, r in rows.items():
            for x in r[3]:
                if x not in nid:
                    errs.append(f"matrix row {rid}: unknown method {x}")
            if rid not in matrix:
                errs.append(f"matrix row {rid}: no scores")
            elif len(matrix[rid]) != len(quals) or any(v not in (0, 1, 2, 3) for v in matrix[rid]):
                errs.append(f"matrix row {rid}: needs {len(quals)} scores, each 0 to 3")
        for rid in matrix:
            if rid not in rows:
                errs.append(f"matrix: scores for unknown row {rid}")
        print(f"methods {len(nodes)} in {len(lanes)} lanes, qualities {len(quals)}, matrix rows {len(matrix)}")
    if "--quiet" not in sys.argv:
        for fld in sorted({w["field"] for w in works}):
            ws = [w for w in works if w["field"] == fld]
            print(f"{fld}: {len(ws)} works, classic {sum('classic' in (w.get('collections') or []) for w in ws)}, start {sum('start' in (w.get('collections') or []) for w in ws)}")
            for s in [s["id"] for f in TAX["fields"] if f["id"] == fld for s in f["subs"]]:
                sub = [w for w in ws if w["sub"] == s]
                print(f"  {s:16s} {len(sub):4d}  " + " ".join(f"{k}:{n}" for k, n in Counter(w["kind"] for w in sub).most_common()))
        print(f"people {len(getattr(mod, 'PEOPLE', []))}, groups {len(getattr(mod, 'ORGS', []))}, milestones {len(getattr(mod, 'EVENTS', []))}, "
              f"concepts {len(getattr(mod, 'CONCEPTS', []))}, distinctions {len(getattr(mod, 'DISTINCTIONS', []))}, models {len(getattr(mod, 'MODELS', []))}")
    for w in warns:
        print("warn ", w)
    for e in errs:
        print("ERROR", e)
    print(f"{len(errs)} errors, {len(warns)} warnings")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
