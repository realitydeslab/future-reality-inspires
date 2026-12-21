"""Search-engine and AI-crawler files for Future Reality Inspire (SEO + GEO). Run by build_data.py after every build, or alone:

    python3 tools/seo_export.py

The site itself is a JavaScript app with hash routes, so crawlers that do not run JavaScript (GPTBot, ClaudeBot, PerplexityBot…)
would see an empty page. This script writes, from data/entries.json:

  index.html        the <head> block between <!-- seo:head --> markers (canonical, Open Graph, Twitter card, JSON-LD) and a static
                    rendering of the home page between <!-- prerender --> markers inside <main> (about, how to cite, the parts and
                    fields, the highlights). app.js replaces <main> when it boots, so the interactive site is unchanged.
  fields/<id>.html  one static page per field: its history, sub-fields and every work (title, authors, year, one-line idea in
                    English and Chinese, link), each with a stable anchor (#<work id>) and a link into the interactive site.
  sitemap.xml, robots.txt (search and AI crawlers allowed), llms-full.txt (the full English catalog).
llms.txt, catalog.md and catalog.zh.md are written by markdown_export.py.
"""
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
SITE = "https://future.reality.design"
OG = {"url": f"{SITE}/assets/og.png", "w": 1200, "h": 630,
      "alt": "Future Reality Inspire by Reality Design Lab: Futures, imagined, shared, enacted, generated."}
LAB = {"@type": "Organization", "@id": "https://reality.design/#org", "name": "Reality Design Lab", "url": "https://reality.design/"}
CRAWLERS = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
            "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot", "Applebot-Extended", "CCBot", "DuckDuckBot"]
SCHEMA_TYPE = {"book": "Book", "paper": "ScholarlyArticle", "essay": "Article", "film": "Movie", "game": "Game", "journal": "Periodical"}

e = lambda s: escape(str(s or ""), quote=True)  # noqa: E731


def ui_strings() -> dict:
    """The English masthead strings from assets/i18n.js, so the static HTML says what the app will say."""
    src = (ROOT / "assets" / "i18n.js").read_text()
    en = src.split("\n  zh: {", 1)[0]
    out = {}
    for k in ("title", "lede", "skip", "foot_ai", "foot_rights"):
        m = re.search(rf'^\s*(?:.*,\s*)?{k}: (["\'])(.*?)(?<!\\)\1', en, re.M)
        if m:
            out[k] = m.group(2).replace('\\"', '"').replace("\\'", "'")
    return out


def link(w: dict) -> str:
    return ((w.get("paper") or {}).get("url") or w.get("source_url") or (w.get("video") or {}).get("url") or w.get("demo_url")
            or f"{SITE}/#/work/{w['id']}")


def jsonld(obj: dict) -> str:
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"


def about(data: dict) -> tuple[str, str]:
    from markdown_export import T  # noqa: PLC0415
    tax, works = data["taxonomy"], data["works"]
    n_f = len(tax["fields"])
    parts_en = "; ".join(g["en"] for g in tax["field_groups"])
    parts_zh = "；".join(g["zh"] for g in tax["field_groups"])
    en = (f"Future Reality Inspire ({SITE}) is a bilingual (English / Simplified Chinese) survey of how people study, design and "
          f"narrate futures, compiled by Reality Design Lab. It lists {len(works):,} works in {n_f} fields and {len(tax['field_groups'])} "
          f"parts ({parts_en}), with {len(data['people'])} people and {len(data['orgs'])} groups, a history in {len(data['eras']) or 8} eras, "
          f"key concepts, models of the future and a family tree of methods. {T['en']['intro'].split('. ', 1)[1]} Updated {data['generated']}.")
    zh = (f"Future Reality Inspire（{SITE}）是一份关于人们如何研究、设计与讲述未来的双语（英文 / 简体中文）综述，由 Reality Design Lab 整理。"
          f"收录 {len(works)} 项作品，分属 {n_f} 个领域、{len(tax['field_groups'])} 个部分（{parts_zh}），另有 {len(data['people'])} 位人物与 "
          f"{len(data['orgs'])} 个团队、{len(data['eras']) or 8} 个时代的历史、关键概念、未来模型与方法谱系。{T['zh']['intro'].split('。', 1)[1]}更新于 {data['generated']}。")
    return en, zh


def cite(data: dict) -> tuple[str, str]:
    return (f"Reality Design Lab. Future Reality Inspire: a bilingual survey of designing futures. {SITE}/ (updated {data['generated']}).",
            f"Reality Design Lab.《Future Reality Inspire》：关于未来设计的双语综述。{SITE}/（更新于 {data['generated']}）。")


def describe(data: dict) -> str:
    return (f"A bilingual (English/中文) map of how people study, design and narrate futures: {len(data['works']):,} works in "
            f"{len(data['taxonomy']['fields'])} fields, with people, concepts and models.")


def head_block(data: dict, title: str, desc: str, url: str, ld: list) -> str:
    return "\n".join([
        f'<link rel="canonical" href="{e(url)}">',
        f'<meta property="og:site_name" content="Future Reality Inspire">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(desc)}">',
        f'<meta property="og:url" content="{e(url)}">',
        '<meta property="og:type" content="website">',
        '<meta property="og:locale" content="en_US">',
        '<meta property="og:locale:alternate" content="zh_CN">',
        f'<meta property="og:image" content="{OG["url"]}">',
        '<meta property="og:image:type" content="image/png">',
        f'<meta property="og:image:width" content="{OG["w"]}">',
        f'<meta property="og:image:height" content="{OG["h"]}">',
        f'<meta property="og:image:alt" content="{e(OG["alt"])}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{e(title)}">',
        f'<meta name="twitter:description" content="{e(desc)}">',
        f'<meta name="twitter:image" content="{OG["url"]}">',
        f'<meta name="twitter:image:alt" content="{e(OG["alt"])}">',
        '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">',
        '<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">',
        '<link rel="alternate" type="text/plain" href="/llms.txt" title="llms.txt">',
        *[jsonld(x) for x in ld],
    ])


def field_url(fid: str) -> str:
    return f"{SITE}/fields/{fid}.html"


def home(data: dict, ui: dict) -> tuple[str, str]:
    tax, works = data["taxonomy"], data["works"]
    by_id = {w["id"]: w for w in works}
    fields = {f["id"]: f for f in tax["fields"]}
    count = {f["id"]: sum(w["field"] == f["id"] for w in works) for f in tax["fields"]}
    ab_en, ab_zh = about(data)
    ci_en, ci_zh = cite(data)
    desc = describe(data)
    ld = [{
        "@context": "https://schema.org",
        "@graph": [
            {**LAB},
            {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": "Future Reality Inspire", "description": desc,
             "inLanguage": ["en", "zh-CN"], "publisher": {"@id": LAB["@id"]}},
            {"@type": "CollectionPage", "@id": f"{SITE}/#page", "url": f"{SITE}/", "name": "Future Reality Inspire", "description": ab_en,
             "isPartOf": {"@id": f"{SITE}/#website"}, "inLanguage": ["en", "zh-CN"], "dateModified": data["generated"],
             "author": {"@id": LAB["@id"]}, "publisher": {"@id": LAB["@id"]}, "primaryImageOfPage": OG["url"],
             "about": [f["en"] for f in tax["fields"]],
             "mainEntity": {"@type": "ItemList", "name": "Fields", "numberOfItems": len(tax["fields"]), "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "url": field_url(f["id"]), "name": f["en"]} for i, f in enumerate(tax["fields"])]}},
            {"@type": "Dataset", "@id": f"{SITE}/#dataset", "name": "Future Reality Inspire catalog", "url": f"{SITE}/",
             "description": ab_en, "creator": {"@id": LAB["@id"]}, "publisher": {"@id": LAB["@id"]}, "dateModified": data["generated"],
             "inLanguage": ["en", "zh-CN"], "keywords": [f["en"] for f in tax["fields"]],
             "distribution": [
                 {"@type": "DataDownload", "encodingFormat": "text/markdown", "contentUrl": f"{SITE}/catalog.md", "inLanguage": "en"},
                 {"@type": "DataDownload", "encodingFormat": "text/markdown", "contentUrl": f"{SITE}/catalog.zh.md", "inLanguage": "zh-CN"},
                 {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": f"{SITE}/data/entries.json"}]},
        ]}]
    head = head_block(data, "Future Reality Inspire", desc, f"{SITE}/", ld)

    def item(w):
        f = fields[w["field"]]
        by = f" — {e(w['authors'])}" if w.get("authors") else ""
        yr = f" ({e(w['year'])})" if w.get("year") else ""
        return (f'<li><a href="fields/{e(f["id"])}.html#{e(w["id"])}">{e(w["title"])}</a>{by}{yr}. '
                f'<span>{e(w.get("idea_en"))}</span></li>')

    parts = []
    for g in tax["field_groups"]:
        lis = "".join(
            f'<li><a href="fields/{e(fid)}.html">{e(fields[fid]["en"])}</a> <span lang="zh-CN">{e(fields[fid]["zh"])}</span> '
            f'<small>({count[fid]})</small>: {e(fields[fid]["desc_en"])}</li>'
            for fid in g["fields"] if fid in fields)
        parts.append(f'<section id="part-{e(g["id"])}"><h3>{e(g["en"])} <span lang="zh-CN">{e(g["zh"])}</span></h3>'
                     f'<p>{e(g.get("desc_en"))} <span lang="zh-CN">{e(g.get("desc_zh"))}</span></p><ul>{lis}</ul></section>')
    hls = []
    for h in data.get("highlights") or []:
        ws = [by_id[x] for x in h["works"] if x in by_id]
        hls.append(f'<section id="highlights-{e(h["id"])}"><h3>{e(h["en"])} <span lang="zh-CN">{e(h["zh"])}</span></h3>'
                   f'<ul>{"".join(item(w) for w in ws)}</ul></section>')
    body = f"""<div class="pre" id="static">
<section id="about"><h2>About this site <span lang="zh-CN">关于本站</span></h2>
<p>{e(ab_en)}</p>
<p lang="zh-CN">{e(ab_zh)}</p>
<p id="cite"><strong>How to cite</strong>: {e(ci_en)}<br><span lang="zh-CN"><strong>引用</strong>：{e(ci_zh)}</span></p>
<p>Full text for people and AI assistants: <a href="catalog.md">catalog.md</a> (English), <a href="catalog.zh.md">catalog.zh.md</a> (中文), <a href="llms.txt">llms.txt</a>, <a href="data/entries.json">data/entries.json</a>.</p>
</section>
<section id="fields"><h2>Parts and fields <span lang="zh-CN">部分与领域</span></h2>
{"".join(parts)}
</section>
<section id="highlights"><h2>Highlights <span lang="zh-CN">精选</span></h2>
{"".join(hls)}
</section>
</div>"""
    return head, body





def field_page(data: dict, f: dict, ui: dict) -> str:
    tax = data["taxonomy"]
    fw = [w for w in data["works"] if w["field"] == f["id"]]
    url = field_url(f["id"])
    title = f"{f['en']} — Future Reality Inspire"
    desc = f["desc_en"] if len(f["desc_en"]) <= 160 else f["desc_en"][:157].rsplit(" ", 1)[0] + "…"
    items = [{"@type": "ListItem", "position": i + 1, "item": {
        "@type": SCHEMA_TYPE.get(w.get("kind"), "CreativeWork"), "@id": f"{url}#{w['id']}", "name": w["title"], "url": link(w),
        **({"creator": w["authors"]} if w.get("authors") else {}), **({"dateCreated": str(w["year"])} if w.get("year") else {})}} for i, w in enumerate(fw)]
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "@id": url, "url": url, "name": f"{f['en']} · {f['zh']}",
           "description": f["desc_en"], "inLanguage": ["en", "zh-CN"], "isPartOf": {"@id": f"{SITE}/#website"}, "dateModified": data["generated"],
           "author": LAB, "publisher": LAB, "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
               {"@type": "ListItem", "position": 1, "name": "Future Reality Inspire", "item": f"{SITE}/"},
               {"@type": "ListItem", "position": 2, "name": f["en"], "item": url}]},
           "mainEntity": {"@type": "ItemList", "name": f["en"], "numberOfItems": len(fw), "itemListElement": items}}]
    head = head_block(data, title, desc, url, ld)

    def work(w):
        by = f" — {e(w['authors'])}" if w.get("authors") else ""
        yr = f" ({e(w['year'])})" if w.get("year") else ""
        zh = f'<br><span lang="zh-CN">{e(w["idea_zh"])}</span>' if w.get("idea_zh") else ""
        return (f'<li id="{e(w["id"])}"><a href="{e(link(w))}">{e(w["title"])}</a>{by}{yr}. {e(w.get("idea_en"))}{zh} '
                f'<a class="open" href="../#/work/{e(w["id"])}">open</a></li>')

    subs = []
    for s in f["subs"]:
        sw = [w for w in fw if w.get("sub") == s["id"]]
        if not sw:
            continue
        subs.append(f'<section id="sub-{e(s["id"])}"><h2>{e(s["en"])} <span class="zh" lang="zh-CN">{e(s["zh"])}</span></h2>'
                    f'<p>{e(s.get("desc_en"))}<br><span class="zh" lang="zh-CN">{e(s.get("desc_zh"))}</span></p>'
                    f'<p class="open"><a class="open" href="../#/field/{e(f["id"])}/{e(s["id"])}">Open in the interactive site</a> · {len(sw)} works</p>'
                    f'<ul>{"".join(work(w) for w in sw)}</ul></section>')
    nav = "".join(f'<li><a href="{e(x["id"])}.html"{" aria-current=\"page\"" if x["id"] == f["id"] else ""}>{e(x["en"])}</a></li>' for x in tax["fields"])
    hist = (f'<section id="history"><h2>A short history <span class="zh" lang="zh-CN">简史</span></h2><p>{e(f["history_en"])}</p>'
            f'<p lang="zh-CN">{e(f.get("history_zh"))}</p></section>') if f.get("history_en") else ""
    ci_en, _ = cite(data)
    return f"""<!doctype html>
<html lang="en">
<head>
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-WYY5403QPG"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-WYY5403QPG');</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="color-scheme" content="dark light">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
{head}
<link rel="stylesheet" href="../assets/app.css">
</head>
<body>
<header class="pre"><a href="../">Future Reality Inspire</a> · <a href="https://reality.design">Reality Design Lab</a></header>
<main class="pre" id="main">
<p><a href="../">Home</a> › {e(f["en"])}</p>
<h1>{e(f["en"])} <span class="zh" lang="zh-CN">{e(f["zh"])}</span></h1>
<p>{e(f["desc_en"])}</p>
<p lang="zh-CN">{e(f["desc_zh"])}</p>
<p>{len(fw)} works · part of Future Reality Inspire, a bilingual survey of designing futures by Reality Design Lab · updated {e(data["generated"])} ·
<a class="open" href="../#/field/{e(f["id"])}">Open this field in the interactive site</a> (images, videos, filters)</p>
{hist}
{"".join(subs)}
<section id="cite"><h2>How to cite</h2><p>{e(ci_en)}</p></section>
<nav aria-label="Fields"><h2>All fields</h2><ul>{nav}</ul></nav>
</main>
<footer class="foot mono"><span>{ui.get("foot_ai", "")}</span><span>{e(ui.get("foot_rights"))}</span></footer>
</body>
</html>
""".replace('href="llms.txt"', 'href="../llms.txt"').replace('href="catalog.md"', 'href="../catalog.md"').replace('href="catalog.zh.md"', 'href="../catalog.zh.md"')


def fill(html: str, tag: str, text: str) -> str:
    pat = re.compile(rf"(<!-- {tag} -->)(.*?)(<!-- /{tag} -->)", re.S)
    if not pat.search(html):
        raise SystemExit(f"index.html has no <!-- {tag} --> markers")
    return pat.sub(lambda m: m.group(1) + "\n" + text + "\n" + m.group(3), html)


def i18n_default(html: str, ui: dict) -> str:
    """Put the English text into the masthead elements the app fills from i18n.js, so the raw HTML is not empty."""
    for k, attr in (("title", "data-i18n-html"), ("lede", "data-i18n"), ("skip", "data-i18n"), ("foot_ai", "data-i18n-html"), ("foot_rights", "data-i18n")):
        if k not in ui:
            continue
        val = ui[k] if attr == "data-i18n-html" else e(ui[k])
        html = re.sub(rf'(<(\w+)[^>]*\b{attr}="{k}"[^>]*>)(.*?)(</\2>)', lambda m: m.group(1) + val + m.group(4), html, count=1, flags=re.S)
    return html


def main() -> None:
    data = json.loads((D / "entries.json").read_text())
    ui = ui_strings()
    index = ROOT / "index.html"
    head, body = home(data, ui)
    html = index.read_text()
    html = fill(html, "seo:head", head)
    html = fill(html, "prerender", body)
    html = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + e(describe(data)) + m.group(2), html, count=1)
    html = i18n_default(html, ui)
    index.write_text(html)
    out = ROOT / "fields"
    out.mkdir(exist_ok=True)
    ids = {f["id"] for f in data["taxonomy"]["fields"]}
    for p in out.glob("*.html"):
        if p.stem not in ids:
            p.unlink()
    for f in data["taxonomy"]["fields"]:
        (out / f"{f['id']}.html").write_text(field_page(data, f, ui))
    urls = [f"{SITE}/"] + [field_url(f["id"]) for f in data["taxonomy"]["fields"]]
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + "".join(f"  <url><loc>{u}</loc><lastmod>{data['generated']}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    (ROOT / "robots.txt").write_text(
        "# Future Reality Inspire: search engines and AI crawlers are welcome. Full text for AI: /llms.txt, /llms-full.txt, /catalog.md\n\n"
        + "".join(f"User-agent: {c}\nAllow: /\n\n" for c in CRAWLERS) + "User-agent: *\nAllow: /\n\n" + f"Sitemap: {SITE}/sitemap.xml\n")
    cat = ROOT / "catalog.md"
    if cat.exists():
        (ROOT / "llms-full.txt").write_text(cat.read_text())
    print(f"seo: index.html, {len(ids)} field pages, sitemap.xml ({len(urls)} urls), robots.txt, llms-full.txt", file=sys.stderr)


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    main()
