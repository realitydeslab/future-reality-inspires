#!/usr/bin/env python3
"""One-off: move the v1 source lists (data/src_v1/*.py) into the v2 taxonomy as data/src/<field>.py seed files.
Every v1 work keeps its id. Field/sub come from MAP (old field/sub -> new), then RULES by year/kind, then TITLE overrides.
Run once; the field files are then edited by hand."""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V1, SRC = ROOT / "data" / "src_v1", ROOT / "data" / "src"
sys.path.insert(0, str(V1))

MAP = {
 ("futures", "pioneers"): ("futures", "founders"), ("futures", "theory"): ("futures", "schools"), ("futures", "global"): ("planetary", "worldmodels"),
 ("futures", "field"): ("futures", "handbooks"),
 ("foresight", "scenarios"): ("methods", "scenarios"), ("foresight", "forecasting"): ("methods", "forecasting"), ("foresight", "scanning"): ("methods", "scanning"),
 ("foresight", "frameworks"): ("methods", "frameworks"), ("foresight", "government"): ("institutions", "government"),
 ("anticipation", "systems"): ("theory", "anticipation"), ("anticipation", "prophecy"): ("hyperstition", "prophecy"), ("anticipation", "expectations"): ("theory", "expectations"),
 ("anticipation", "imaginaries"): ("theory", "imaginaries"), ("anticipation", "longterm"): ("planetary", "deeptime"),
 ("speculative", "radical"): ("speculative", "precursors"), ("speculative", "dunneraby"): ("speculative", "rca"), ("speculative", "practice"): ("speculative", "after"),
 ("speculative", "theory"): ("speculative", "theory"), ("speculative", "critique"): ("speculative", "critique"),
 ("designfiction", "origins"): ("designfiction", "origins"), ("designfiction", "nfl"): ("designfiction", "artefacts"), ("designfiction", "hci"): ("designfiction", "hci"),
 ("designfiction", "vision"): ("designfiction", "vision"),
 ("experiential", "experiential"): ("experiential", "xf"), ("experiential", "participatory"): ("methods", "visioning"), ("experiential", "games"): ("experiential", "games"),
 ("experiential", "enactment"): ("experiential", "enactment"), ("experiential", "exhibitions"): ("experiential", "exhibitions"), ("experiential", "worldbuilding"): ("experiential", "worldbuilding"),
 ("sftheory", "poetics"): ("sfstudies", "poetics"), ("sftheory", "utopia"): ("utopia", "studies"), ("sftheory", "fabulation"): ("sfstudies", "critical"),
 ("sftheory", "futurology"): ("sfstudies", "futurology"),
 ("sfworks", "foundations"): ("sflit", "proto"), ("sfworks", "golden"): ("sflit", "golden"), ("sfworks", "cyberpunk"): ("sflit", "cyberpunk"),
 ("sfworks", "climate"): ("sflit", "climate"), ("sfworks", "global"): ("sflit", "world"),
 ("screen", "classic"): ("screen", "film-early"), ("screen", "cyber"): ("screen", "film-late"), ("screen", "near"): ("screen", "film-now"),
 ("screen", "design"): ("screen", "design"), ("screen", "media"): ("screen", "games"),
 ("futurisms", "avant"): ("futurisms", "avant"), ("futurisms", "afro"): ("futurisms", "afro"), ("futurisms", "indigenous"): ("futurisms", "indigenous"),
 ("futurisms", "global"): ("futurisms", "global"), ("futurisms", "hopeful"): ("futurisms", "hopeful"), ("futurisms", "accel"): ("hyperstition", "ccru"),
 ("theory", "time"): ("theory", "time"), ("theory", "culture"): ("theory", "lost"), ("theory", "tech"): ("ai", "singularity"),
 ("practice", "prototyping"): ("sfmethod", "prototyping"), ("practice", "commissions"): ("sfmethod", "commissions"), ("practice", "sfscience"): ("sfmethod", "sfscience"),
 ("ai", "narratives"): ("ai", "narratives"), ("ai", "forecasting"): ("ai", "forecasting"), ("ai", "hyperstition"): ("hyperstition", "loop"), ("ai", "generative"): ("ai", "generative"),
}
OLD2NEW_FIELD = {"foresight": "methods", "anticipation": "theory", "sftheory": "sfstudies", "sfworks": "sflit", "practice": "sfmethod"}


def rules(w, f, s):
    y, k, t = w.get("year") or 0, w["kind"], w["title"]
    cjk = bool(re.search(r"[\u4e00-\u9fff]", t)) and not re.search(r"[\u3040-\u30ff]", t)
    if (f, s) == ("speculative", "rca") or (f, s) == ("speculative", "after"):
        if k in ("book", "paper", "essay"):
            return f, "theory"
        return f, "critical" if y < 2005 else "rca" if y <= 2015 else "after"
    if f == "sflit" and s in ("proto", "golden", "cyberpunk"):
        if cjk:
            return f, "chinese"
        return f, "proto" if y <= 1925 else "golden" if y <= 1959 else "newwave" if y <= 1983 else "cyberpunk" if y <= 2005 else "contemporary"
    if f == "sflit" and s == "world" and cjk:
        return f, "chinese"
    if f == "screen" and s.startswith("film"):
        return f, "film-early" if y <= 1976 else "film-late" if y <= 1999 else "film-now"
    if (f, s) == ("screen", "games"):
        return f, "music" if k in ("music", "video") else "games" if k == "game" else "film-early" if y <= 1976 else "film-late"
    if (f, s) == ("utopia", "studies") and k == "fiction":
        return f, "utopias"
    return f, s


TITLE = {  # title prefix -> (field, sub)
 "The Discovery of the Future": ("history", "early"), "Colonizing the future": ("futures", "global"), "The Future: Images and Processes": ("futures", "schools"),
 "Special Report on Emissions Scenarios": ("planetary", "climate"), "The roads ahead": ("planetary", "climate"), "A safe operating space": ("planetary", "climate"),
 "Our Common Future": ("planetary", "transitions"), "Doughnut Economics": ("planetary", "transitions"), "Earth for All": ("planetary", "transitions"),
 "Pact for the Future": ("institutions", "international"), "Strategic Foresight Report": ("institutions", "international"), "Global Trends": ("institutions", "security"),
 "Thinking About the Unthinkable": ("institutions", "security"), "Shell Scenarios": ("institutions", "corporate"),
 "An Engine, Not a Camera": ("hyperstition", "performativity"), "Techniques of futuring": ("hyperstition", "performativity"),
 "Future Matters": ("theory", "time"), "What Is the Future?": ("theory", "time"), "The Future as Cultural Fact": ("theory", "anticipation"),
 "Developing a framework for responsible innovation": ("theory", "risk"), "Understanding 'anticipatory governance'": ("institutions", "government"),
 "The Imperative of Responsibility": ("planetary", "ethics"), "The Good Ancestor": ("planetary", "ethics"), "What We Owe the Future": ("planetary", "ethics"),
 "The Precipice": ("planetary", "xrisk"), "Existential Risks": ("planetary", "xrisk"),
 "HYPER-REALITY": ("designfiction", "artefacts"), "Sight": ("designfiction", "artefacts"), "Augmented (hyper)Reality": ("designfiction", "artefacts"),
 "Uninvited Guests": ("designfiction", "artefacts"), "Speculative Futures (community)": ("speculative", "after"),
 "Science Fiction Studies": ("sfstudies", "histories"), "The Encyclopedia of Science Fiction": ("sfstudies", "histories"), "The History of Science Fiction": ("sfstudies", "histories"),
 "Astrofuturism": ("sfstudies", "critical"), "Colonialism and the Emergence": ("sfstudies", "critical"), "科幻文学论纲": ("sfstudies", "global"),
 "Which Way to Inner Space?": ("sfstudies", "manifestos"), "The Mundane Manifesto": ("sfstudies", "manifestos"), "Innovation Starvation": ("sfstudies", "manifestos"),
 "The Carrier Bag Theory": ("sfstudies", "manifestos"), "In Other Worlds": ("sfstudies", "manifestos"),
 "No Future": ("theory", "lost"), "Cruising Utopia": ("utopia", "studies"),
 "We": ("utopia", "dystopias"), "Brave New World": ("utopia", "dystopias"), "Nineteen Eighty-Four": ("utopia", "dystopias"), "The Handmaid's Tale": ("utopia", "dystopias"),
 "Ecotopia": ("utopia", "critical"), "The Dispossessed": ("utopia", "critical"), "The Female Man": ("utopia", "critical"), "Woman on the Edge of Time": ("utopia", "critical"),
 "Always Coming Home": ("utopia", "critical"), "The Machine Stops": ("utopia", "dystopias"), "Fahrenheit 451": ("utopia", "dystopias"), "Player Piano": ("utopia", "dystopias"),
 "猫城记": ("utopia", "dystopias"),
 "Inter Ice Age 4": ("sflit", "world"), "Solaris": None, "Roadside Picnic": ("sflit", "world"), "日本沈没": ("sflit", "world"), "ハーモニー": ("sflit", "world"),
 "Red Star": ("sflit", "world"), "R.U.R.": ("sflit", "proto"), "Golem XIV": ("sflit", "world"),
 "The Paper Menagerie": ("sflit", "contemporary"), "Invisible Planets": ("sflit", "chinese"), "AI 2041": ("sflit", "chinese"),
 "The Marrow Thieves": ("sflit", "contemporary"), "Trail of Lightning": ("sflit", "contemporary"),
 "Akira": ("screen", "anime"), "Ghost in the Shell": ("screen", "anime"), "Serial Experiments Lain": ("screen", "anime"), "Paprika": ("screen", "anime"), "WALL-E": ("screen", "anime"),
 "Black Mirror": ("screen", "tv"), "Years and Years": ("screen", "tv"), "Space Is the Place": ("screen", "film-early"),
 "Yesterday's Tomorrows: Past Visions": ("futurisms", "retro"), "Paleofuture": ("futurisms", "retro"), "En L'An 2000": ("futurisms", "retro"),
 "End of History": ("theory", "lost"), "The End of History?": ("theory", "lost"), "Specters of Marx": ("theory", "lost"),
 "Understanding Media": ("futures", "popular"), "Future Shock": ("futures", "popular"), "The Third Wave": ("futures", "popular"),
 "Technics and Time": ("theory", "time"), "How We Became Posthuman": ("futurisms", "transhuman"), "The Stack": ("theory", "imaginaries"),
 "The Terraforming": ("planetary", "transitions"), "Intelligence as a planetary scale process": ("planetary", "transitions"),
 "The Computer for the 21st Century": ("designfiction", "vision"), "Yesterday's tomorrows: notes on ubiquitous": ("designfiction", "hci"),
 "Machines of Loving Grace": ("ai", "scenarios"), "AI as Normal Technology": ("ai", "scenarios"), "Gradual Disempowerment": ("ai", "scenarios"),
 "Situational Awareness": ("ai", "scenarios"), "AI 2027": ("ai", "scenarios"),
 "Hertzian Tales": ("speculative", "theory"), "Design Interactions (Royal College of Art)": ("speculative", "rca"), "A/B": ("speculative", "theory"),
 "Operating Manual for Spaceship Earth": ("speculative", "precursors"), "Design for the Real World": ("speculative", "precursors"),
 "Sultana's Dream": ("utopia", "utopias"), "Herland": ("utopia", "utopias"), "桃花源记": ("utopia", "utopias"),
 "Simulacra and Simulation": ("hyperstition", "performativity"), "The Poverty of Historicism": ("hyperstition", "prophecy"),
 "Moral Machine": ("sfmethod", "sfscience"),
}


def lit(v):
    return repr(v) if not isinstance(v, str) else '"' + v.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'


def emit(w, sub):
    kw = {"id": w["id"]}
    p = w.get("paper") or {}
    if p.get("doi"):
        kw["doi"] = p["doi"]
    if p.get("arxiv"):
        kw["arxiv"] = p["arxiv"]
    if p.get("title") and p["title"] != w["title"]:
        kw["ptitle"] = p["title"]
    for k in ("also", "modes", "lenses", "keywords", "groups"):
        if w.get(k):
            kw[k] = w[k]
    kw["also"] = [OLD2NEW_FIELD.get(a, a) for a in kw.get("also", []) if OLD2NEW_FIELD.get(a, a) not in ("theory",) or True]
    if not kw["also"]:
        kw.pop("also")
    for k, name in (("concept", "concept"), ("desc", "description"), ("note", "note")):
        if w.get(name):
            kw[k] = (w[name], w.get(name + "_zh", ""))
    cols = w.get("collections") or []
    for c in ("start", "amber", "classic"):
        if c in cols:
            kw[c] = True
    if w.get("featured"):
        kw["featured"] = True
    for k in ("isbn", "date", "video", "img"):
        if w.get(k):
            kw[k] = w[k]
    kw.update(w.get("_hint") or {})
    args = [lit(sub), lit(w["kind"]), repr(w["year"]), lit(w["title"]), lit(w.get("authors", "")), lit(w.get("venue", "")), lit(w.get("source_url", "")),
            lit(w["idea_en"]), lit(w["idea_zh"])]
    return " W(" + ", ".join(args) + ",\n   " + ", ".join(f"{k}={lit(v) if isinstance(v, str) else repr(v)}" for k, v in kw.items()) + "),"


def main():
    out, moved = {}, []
    for path in sorted(V1.glob("*.py")):
        if path.name.startswith("_") or path.stem == "orgs":
            continue
        spec = importlib.util.spec_from_file_location("v1_" + path.stem, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for w in mod.WORKS:
            f, s = MAP[(w["field"], w["sub"])]
            f, s = rules(w, f, s)
            for pre, tgt in TITLE.items():
                if tgt and w["title"].startswith(pre) and (pre != "We" or w["title"] == "We") and (pre != "Sight" or w["title"] == "Sight") and (pre != "A/B" or w["title"] == "A/B"):
                    f, s = tgt
                    if (f, s[:4]) == ("screen", "film"):
                        f, s = rules(w, f, s)
            if w["title"].startswith("Solaris"):
                f, s = (("sflit", "world") if w["kind"] == "fiction" else ("screen", "film-early"))
            out.setdefault(f, []).append((s, emit(w, s)))
            moved.append((w["field"], w["sub"], f, s, w["title"]))
    import json
    tax = json.loads((ROOT / "data" / "taxonomy.json").read_text())
    for fld in tax["fields"]:
        fid = fld["id"]
        lines = [f'"""{fld["en"]} ({fid}). Sub-fields: ' + ", ".join(s["id"] for s in fld["subs"]) + '.\nSee plan/worker-spec-2026-12-18.md and data/src/_w.py."""',
                 "import _w", "from _w import C, E, M, O, P, W, X", "", f'_w.FIELD = "{fid}"', "", "WORKS = ["]
        rows = out.get(fid, [])
        order = [s["id"] for s in fld["subs"]]
        for sid in order:
            sub_rows = [r for s, r in rows if s == sid]
            lines.append(f" # ───── {sid}: {next(s['en'] for s in fld['subs'] if s['id'] == sid)}  (migrated from v1: {len(sub_rows)})")
            lines += sub_rows
        stray = [r for s, r in rows if s not in order]
        assert not stray, (fid, stray[:1])
        lines += ["]", "", "PEOPLE = [", "]", "", "ORGS = [", "]", "", "EVENTS = [", "]", ""]
        (SRC / f"{fid}.py").write_text("\n".join(lines))
        print(f"{fid:14s} {len(rows):4d} migrated")
    (ROOT / "data" / "migration_v1.tsv").write_text("\n".join("\t".join(m) for m in moved))


if __name__ == "__main__":
    main()
