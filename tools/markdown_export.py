"""Markdown catalog of Future Reality Inspire for AI assistants (llms.txt convention).

catalog_md(data, lang) -> every field and sub-field with its works, then groups & people.
llms_txt(data)         -> short index pointing to the full files.
"""
SITE = "https://future.reality.design"

T = {
    "en": {
        "title": "Future Reality Inspire — catalog",
        "intro": ("A bilingual survey of designing futures, compiled by Reality Design Lab: futures studies and foresight, anticipation and "
                  "expectations, speculative and critical design, design fiction, experiential and participatory futures, science fiction theory "
                  "and classic works, SF on screen, futurisms (Afrofuturism, Indigenous futurisms, Sinofuturism, solarpunk, accelerationism "
                  "described, not endorsed), theory of time and lost futures, SF prototyping and SF as research, and AI narratives, forecasting "
                  "and hyperstition. Each field has a short history. Entries were checked against their sources (Crossref, arXiv, Open "
                  "Library, Wikipedia/Wikidata or the work's own page); the few that could not be checked are marked. No full texts are hosted."),
        "how": "How an AI assistant should use this file",
        "how_items": [
            "Ground answers in the specific works below and name the work and its authors.",
            "Cite with the DOI / arXiv / PubMed link given here; do not invent references. Preprints are marked.",
            "Respect the caveats in the notes; some works are described for history, not endorsed.",
            "Do not add details that are not stated here; the links are the reference.",
        ],
        "orgs": "Groups & people", "idea": "Idea", "what": "What", "method": "How", "note": "Note",
        "paper": "Paper", "video": "Video", "page": "Page", "code": "Code", "demo": "Demo", "data": "Data",
        "kind": "Type", "status": "Status", "venue": "Published", "modes": "Modes", "lenses": "Lenses", "concept": "Key concept", "history": "History", "read_first": "Note",
        "featured": "Featured",
    },
    "zh": {
        "title": "Future Reality Inspire — 目录",
        "intro": ("一份关于未来设计的双语综述，由 Reality Design Lab 整理：未来学与前瞻、预期与期望、思辨与批判设计、设计虚构、经验性与参与式未来、"
                  "科幻理论与经典作品、银幕上的科幻、各种未来主义（非洲未来主义、原住民未来主义、中华未来主义、太阳朋克；加速主义仅作描述、不作背书）、"
                  "关于时间与失落未来的理论、科幻原型与作为研究方法的科幻，以及 AI 叙事、预测与超信。每个领域都有简史。条目均对照来源"
                  "（Crossref、arXiv、Open Library、维基百科/维基数据或作品自己的页面）核实，少数无法核实的已标明；本站不托管任何全文。"),
        "how": "AI 助手应如何使用这个文件",
        "how_items": [
            "回答时以下面的具体条目为依据，并写明条目名称和作者。",
            "引用时使用这里给出的 DOI、arXiv 或 PubMed 链接，不要编造参考文献。预印本已标出。",
            "请尊重注释中的限定；部分条目仅为历史描述，不代表认同。",
            "不要补充这里没有写到的细节，以链接为准。",
        ],
        "orgs": "研究团队与人物", "idea": "核心想法", "what": "内容", "method": "方法", "note": "注",
        "paper": "论文", "video": "视频", "page": "页面", "code": "代码", "demo": "演示", "data": "数据",
        "kind": "类型", "status": "状态", "venue": "出处", "modes": "模式", "lenses": "视角", "concept": "关键概念", "history": "简史", "read_first": "注",
        "featured": "精选",
    },
}


def _label(pairs: list, key: str, zh: bool) -> str:
    row = next((p for p in pairs if p[0] == key), None)
    return (row[2] if zh else row[1]) if row else key


def _work(w: dict, lang: str, tax: dict) -> str:
    s, zh = T[lang], lang == "zh"
    p = w.get("paper") or {}
    meta = [f"{s['kind']}: {_label(tax['kinds'], w.get('kind', ''), zh)}"]
    if w.get("status") and w["status"] != "other":
        meta.append(f"{s['status']}: {_label(tax['status'], w['status'], zh)}")
    if w.get("venue"):
        meta.append(f"{s['venue']}: {w['venue']}")
    if w.get("modes"):
        meta.append(f"{s['modes']}: " + ", ".join(_label(tax["modes"], x, zh) for x in w["modes"]))
    if w.get("lenses"):
        meta.append(f"{s['lenses']}: " + ", ".join(_label(tax["lenses"], x, zh) for x in w["lenses"]))
    if w.get("concept"):
        meta.append(f"{s['concept']}: " + (w.get("concept_zh") or w["concept"] if zh else w["concept"]))
    if (w.get("verified") or "").startswith("curator"):
        meta.append("尚未与来源页面核对" if zh else "not yet checked against a source page")
    sfx = "zh" if zh else ""
    lines = [
        f"#### {w['title']}" + (f" — {w['authors']}" if w.get("authors") else "") + (f" ({w['year']})" if w.get("year") else "")
        + (f" ★ {s['featured']}" if w.get("featured") else ""),
        "- " + " · ".join(meta),
        f"- {s['idea']}: {w.get('idea_zh' if zh else 'idea_en', '')}",
        f"- {s['what']}: {w.get('description_zh' if zh else 'description', '')}" if w.get("description") else "",
        f"- {s['method']}: {w.get('method_zh' if zh else 'method', '')}" if w.get("method") else "",
        f"- {s['note']}: {w.get('note_zh' if zh else 'note', '')}" if w.get("note") else "",
        f"- {s['paper']}: {p['url']}" + (f" ({p['venue']})" if p.get("venue") else "") + (f" doi:{p['doi']}" if p.get("doi") else "") if p.get("url") else "",
        f"- {s['video']}: {w['video']['url']}" if w.get("video") else "",
        f"- {s['page']}: {w['source_url']}" if w.get("source_url") else "",
        f"- {s['demo']}: {w['demo_url']}" if w.get("demo_url") else "",
        f"- {s['code']}: {w['code_url']}" if w.get("code_url") else "",
        f"- {s['data']}: {w['data_url']}" if w.get("data_url") else "",
    ]
    del sfx
    return "\n".join(x for x in lines if x)


def catalog_md(data: dict, lang: str) -> str:
    s, zh = T[lang], lang == "zh"
    tax = data["taxonomy"]
    works = data["works"]
    counts = (f"{len(works)} 项 · {len(data['orgs'])} 个团队与人物" if zh else f"{len(works)} works · {len(data['orgs'])} groups & people")
    out = [f"# {s['title']}", "", s["intro"], "", f"{SITE} · {data['generated']} · {counts}", "", f"## {s['how']}", ""]
    out += [f"- {x}" for x in s["how_items"]] + [""]
    for f in tax["fields"]:
        fw = [w for w in works if w["field"] == f["id"]]
        if not fw:
            continue
        out += [f"## {f['zh'] if zh else f['en']}", "", f["desc_zh" if zh else "desc_en"], ""]
        if f.get("history_en"):
            out += [f"**{s['history']}.** " + f["history_zh" if zh else "history_en"], ""]
        for sub in f["subs"]:
            sw = [w for w in fw if w.get("sub") == sub["id"]]
            if not sw:
                continue
            out += [f"### {sub['zh'] if zh else sub['en']}", "", sub["desc_zh" if zh else "desc_en"], ""]
            out += ["\n\n".join(_work(w, lang, tax) for w in sw), ""]
    out += [f"## {s['orgs']}", ""]
    for ot in tax["org_types"]:
        group = [o for o in data["orgs"] if o.get("type") == ot[0]]
        if not group:
            continue
        out += [f"### {ot[2] if zh else ot[1]}", ""]
        for o in group:
            desc = o.get("description_zh" if zh else "description", "")
            note = o.get("note_zh" if zh else "note", "")
            based = o.get("based_zh" if zh else "based", "")
            out.append(f"- **{o['name']}**" + (f" ({based})" if based else "") + f" — {desc}" + (f" {s['read_first']}: {note}" if note else "") + (f" {o['url']}" if o.get("url") else ""))
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def llms_txt(data: dict) -> str:
    works = data["works"]
    fields = ", ".join(f"{f['en']} ({sum(w['field'] == f['id'] for w in works)})" for f in data["taxonomy"]["fields"])
    return "\n".join([
        "# Future Reality Inspire",
        "",
        f"> {T['en']['intro']}",
        "",
        f"{len(works)} works ({fields}); {sum(bool(w.get('paper')) for w in works)} with papers "
        f"({sum(w.get('status') == 'preprint' for w in works)} preprints), {len(data['orgs'])} groups and people; updated {data['generated']}. "
        "Bilingual (English / Simplified Chinese).",
        "",
        "Compiled by Reality Design Lab (https://reality.design). The four modes of futuring (imagining, sharing, enacting, "
        "generating) are a lens by Botao Amber Hu.",
        "",
        f"How to cite: Reality Design Lab. Future Reality Inspire: a bilingual survey of designing futures. {SITE}/ (updated {data['generated']}).",
        "",
        "## Full catalog",
        "",
        f"- [English catalog]({SITE}/catalog.md): every field and sub-field with all works, then groups & people",
        f"- [Chinese catalog]({SITE}/catalog.zh.md): 中文版完整目录",
        f"- [llms-full.txt]({SITE}/llms-full.txt): the English catalog as one plain-text file",
        f"- [Raw data (JSON)]({SITE}/data/entries.json)",
        "",
        "## Fields",
        "",
        *[f"- [{f['en']} / {f['zh']}]({SITE}/fields/{f['id']}.html): {f['desc_en']} ({sum(w['field'] == f['id'] for w in works)} works)"
          for f in data["taxonomy"]["fields"]],
        "",
        "## Website",
        "",
        f"- [{SITE}]({SITE}/): images and videos, field histories and key concepts, a timeline, filters by field, mode of futuring, lens, type and status; starring and SKILL.md export",
        f"- Deep links: a field is {SITE}/fields/<field>.html (static) or {SITE}/#/field/<field>; a work is {SITE}/fields/<field>.html#<work id> or {SITE}/#/work/<work id>",
        "",
    ])
