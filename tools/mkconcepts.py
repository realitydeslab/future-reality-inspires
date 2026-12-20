#!/usr/bin/env python3
"""Write the concept stub files data/src/concepts_<x>.py from the supervisor's master list plan/seeds/concepts.txt.
Run once, before the concept workers start; it refuses to overwrite an existing file. The ids in the list are fixed."""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FAMS = {x[0]: x for x in json.loads((ROOT / "data" / "taxonomy.json").read_text())["families"]}


def parse():
    files, cur_file, cur_fam, seen = {}, None, None, set()
    for n, line in enumerate((ROOT / "notes" / "seeds" / "concepts.txt").read_text().splitlines(), 1):
        line = line.rstrip()
        if not line:
            continue
        if m := re.match(r"# file (\w)$", line):
            cur_file = m.group(1); files[cur_file] = []; continue
        if m := re.match(r"## (\w+)$", line):
            cur_fam = m.group(1)
            assert cur_fam in FAMS, f"line {n}: unknown family {cur_fam}"
            continue
        if line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split(" | ")]
        assert len(parts) == 4, f"line {n}: {len(parts)} fields: {line[:60]}"
        cid, en, zh, hint = parts
        assert re.fullmatch(r"[a-z0-9-]+", cid), f"line {n}: bad id {cid}"
        assert cid not in seen, f"line {n}: duplicate id {cid}"
        seen.add(cid)
        files[cur_file].append((cur_fam, cid, en, zh, hint))
    return files


def main():
    files = parse()
    for x, rows in files.items():
        fams = list(dict.fromkeys(r[0] for r in rows))
        out = [f'"""Concepts, file {x}: ' + ", ".join(f"{f} ({FAMS[f][1]})" for f in fams) + '.',
               "Stubs written by the supervisor (tools/mkconcepts.py) from plan/seeds/concepts.txt. Fill in every record; never change an id.",
               'See plan/concepts-spec-2026-12-18.md and data/src/_w.py (C, X)."""',
               "from _w import C, X", "", "CONCEPTS = ["]
        for f in fams:
            out.append(f" # ───── {f}: {FAMS[f][1]} / {FAMS[f][2]}")
            for fam, cid, en, zh, hint in rows:
                if fam != f:
                    continue
                out.append(f" # hint: {hint}")
                out.append(f" C({cid!r}, {json.dumps(en, ensure_ascii=False)}, {json.dumps(zh, ensure_ascii=False)}, {f!r},")
                out.append('   "",')
                out.append('   ""),')
        out += ["]", "", "DISTINCTIONS = [", "]", "", "LEADS = []", ""]
        p = ROOT / "data" / "src" / f"concepts_{x}.py"
        if p.exists() and "--force" not in sys.argv:
            print(f"{p.name} exists, not overwritten"); continue
        p.write_text("\n".join(out))
        print(f"{p.name}: {len(rows)} concepts in {len(fams)} families")
    print("total", sum(len(r) for r in files.values()))


if __name__ == "__main__":
    main()
