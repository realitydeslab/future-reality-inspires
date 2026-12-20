#!/usr/bin/env python3
"""Validate research batches (data/raw/*.json) and org files (data/orgs/*.json) against data/SCHEMA.md.

Usage: python3 tools/validate.py data/raw/<file>.json [...]   |   python3 tools/validate.py --all
Exit code 1 on errors. Warnings do not fail.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TAX = json.loads((ROOT / "data" / "taxonomy.json").read_text())
SUBS = {f["id"]: {s["id"] for s in f["subs"]} for f in TAX["fields"]}
MODES = {x[0] for x in TAX["modes"]}
LENSES = {x[0] for x in TAX["lenses"]}
KINDS = {x[0] for x in TAX["kinds"]}
STATUS = {x[0] for x in TAX["status"]}
OTYPES = {x[0] for x in TAX["org_types"]}
COLS = {c["id"] for c in TAX["collections"]}
IMG_KINDS = {"figure", "og", "press", "lab", "photo", "screenshot", "cover", "portrait"}
ID = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
HAN = re.compile(r"[一-鿿]")


def check_image(im, where, errs, warns):
    if isinstance(im, str):
        errs.append(f"{where}: image must be an object with url/kind/credit/licence/source")
        return
    for k in ("url", "kind", "credit", "licence", "source"):
        if not im.get(k):
            errs.append(f"{where}: image missing {k}")
    if im.get("kind") and im["kind"] not in IMG_KINDS:
        errs.append(f"{where}: image kind {im['kind']}")
    if im.get("kind") == "figure" and not re.search(r"CC|public domain", im.get("licence", ""), re.I):
        errs.append(f"{where}: figure without an open licence ({im.get('licence')})")
    u = im.get("url", "")
    if u.startswith("local:") and not (ROOT / u[6:]).exists():
        errs.append(f"{where}: local image not found {u}")


def check_work(w, errs, warns, seen):
    wid = w.get("id", "?")
    if not ID.match(wid):
        errs.append(f"{wid}: id must be kebab-case")
    if wid in seen:
        errs.append(f"{wid}: duplicate id (also in {seen[wid]})")
    for k in ("title", "year", "field", "sub", "kind", "status", "idea_en", "idea_zh", "verified"):
        if not w.get(k):
            errs.append(f"{wid}: missing {k}")
    if w.get("field") not in SUBS:
        errs.append(f"{wid}: unknown field {w.get('field')}")
    elif w.get("sub") not in SUBS[w["field"]]:
        errs.append(f"{wid}: unknown sub {w.get('sub')} for {w['field']}")
    for a in w.get("also") or []:
        if a not in SUBS or a == w.get("field"):
            errs.append(f"{wid}: bad also {a}")
    if w.get("kind") not in KINDS:
        errs.append(f"{wid}: unknown kind {w.get('kind')}")
    if w.get("status") not in STATUS:
        errs.append(f"{wid}: unknown status {w.get('status')}")
    for s in w.get("modes") or []:
        if s not in MODES:
            errs.append(f"{wid}: unknown mode {s}")
    for s in w.get("lenses") or []:
        if s not in LENSES:
            errs.append(f"{wid}: unknown lens {s}")
    for c in w.get("collections") or []:
        if c not in COLS:
            errs.append(f"{wid}: unknown collection {c}")
    pp = w.get("paper") or {}
    if w.get("kind") in ("paper", "review") and not (pp.get("url") or pp.get("doi") or pp.get("arxiv") or pp.get("pmid")):
        if w.get("source_url"):  # no DOI: the verified publisher/journal page stands in
            warns.append(f"{wid}: kind {w['kind']} has no DOI/arXiv; linked by its source page")
        else:
            errs.append(f"{wid}: kind {w['kind']} needs paper.url, doi, arxiv, pmid or a source page")
    p = w.get("paper") or {}
    if p and not (p.get("doi") or p.get("arxiv") or p.get("pmid") or p.get("url")):
        errs.append(f"{wid}: paper without doi/arxiv/pmid/url")
    for k in ("description", "idea_en", "method", "note"):
        if w.get(k) and HAN.search(w[k]):
            errs.append(f"{wid}: Chinese characters in English field {k}")
    for k in ("description_zh", "idea_zh", "method_zh", "note_zh"):
        if w.get(k) and not HAN.search(w[k]):
            errs.append(f"{wid}: {k} has no Chinese")
    if w.get("method") and not w.get("method_zh"):
        errs.append(f"{wid}: method without method_zh")
    if w.get("note") and not w.get("note_zh"):
        errs.append(f"{wid}: note without note_zh")
    for i, im in enumerate(w.get("images") or []):
        check_image(im, f"{wid} image {i}", errs, warns)
    if not (w.get("images") or (w.get("video") or {}).get("url")):
        warns.append(f"{wid}: no image or video (card will be typographic)")
    if (w.get("video") or {}) and not w["video"].get("url"):
        errs.append(f"{wid}: video without url")


def check_org(o, errs, warns, seen):
    oid = o.get("id", "?")
    if not ID.match(oid):
        errs.append(f"org {oid}: id must be kebab-case")
    if oid in seen:
        errs.append(f"org {oid}: duplicate id (also in {seen[oid]})")
    for k in ("people", "known_for", "fields"):  # the page calls .join() on these
        if k in o and not isinstance(o[k], list):
            errs.append(f"org {oid}: {k} must be a list")
    for k in ("name", "type", "description", "description_zh", "fields"):
        if not o.get(k):
            errs.append(f"org {oid}: missing {k}")
    if not o.get("url"):
        warns.append(f"org {oid}: no link")
    if o.get("type") not in OTYPES:
        errs.append(f"org {oid}: unknown type {o.get('type')}")
    for f in o.get("fields") or []:
        if f not in SUBS:
            errs.append(f"org {oid}: unknown field {f}")
    if o.get("description_zh") and not HAN.search(o["description_zh"]):
        errs.append(f"org {oid}: description_zh has no Chinese")
    if o.get("note") and not o.get("note_zh"):
        errs.append(f"org {oid}: note without note_zh")
    if o.get("image"):
        check_image(o["image"], f"org {oid} image", errs, warns)
    else:
        warns.append(f"org {oid}: no image")


def main():
    args = sys.argv[1:]
    files = sorted((ROOT / "data" / "raw").glob("*.json")) + sorted((ROOT / "data" / "orgs").glob("*.json")) if "--all" in args else [Path(a) for a in args]
    errs, warns = [], []
    seen_w, seen_o = {}, {}
    # ids already used by other batches count as duplicates too
    for f in sorted((ROOT / "data" / "raw").glob("*.json")):
        if f.resolve() not in [x.resolve() for x in files]:
            try:
                for w in json.loads(f.read_text()).get("works", []):
                    seen_w.setdefault(w.get("id"), f.name)
            except json.JSONDecodeError:
                pass
    for f in files:
        try:
            d = json.loads(f.read_text())
        except json.JSONDecodeError as e:
            errs.append(f"{f.name}: invalid JSON: {e}")
            continue
        for w in d.get("works", []):
            check_work(w, errs, warns, seen_w)
            seen_w[w.get("id")] = f.name
        for o in d.get("orgs", []):
            check_org(o, errs, warns, seen_o)
            seen_o[o.get("id")] = f.name
    for w in warns:
        print("warn ", w)
    for e in errs:
        print("ERROR", e)
    n = sum(len(json.loads(f.read_text()).get("works", [])) + len(json.loads(f.read_text()).get("orgs", [])) for f in files if f.exists())
    print(("✗" if errs else "✓"), f"{n} records, {len(errs)} errors, {len(warns)} warnings")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
