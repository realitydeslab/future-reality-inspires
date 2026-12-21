# Future Reality Inspire

**https://future.reality.design**

How people design futures. A bilingual (English / 中文), illustrated survey of futures studies, speculative design, science fiction and the theory around them. Every work has a one-line idea in both languages, links, and an image or video where one could be found and credited. Built by [Reality Design Lab](https://reality.design). Sibling of [Augmented](https://augmented.reality.design), [Generative](https://generative.reality.design), [Somatic](https://somatic.reality.design), [Protocolized](https://protocolized.reality.design), [Machinic](https://machinic.reality.design), [More-than-Human](https://more-than-human.reality.design) and [Neural](https://neural.reality.design) Reality Inspire.

## What's inside

Thirteen fields in four groups:

- **Studying futures**: futures studies, foresight and scenarios, anticipation and expectations
- **Designing futures**: speculative and critical design, design fiction, experiential and participatory futures
- **Fiction and futures**: SF theory and utopia, SF literature, SF on screen and in games and music, SF prototyping and SF as research
- **Culture and theory**: futurisms (from Marinetti to Afrofuturism, Indigenous futurisms, Sinofuturism and solarpunk; accelerationism is described, not endorsed), theory of time and lost futures, AI narratives, forecasting and hyperstition

Each field has a short history and a list of key concepts. There are also a timeline, a list of groups and people, What's New, and two facets:

- **Four modes of futuring** (imagining, sharing, enacting, generating), a lens by Botao Amber Hu
- **Lenses**: decolonial, Black, Indigenous, feminist, ecology, AI, policy, business, play, city, Chinese, HCI

## Verification

Each entry was checked against an authoritative source where one could be reached, and its `verified` field records which:

- DOIs against Crossref; arXiv ids against arXiv
- Books against Open Library
- Films, novels and people against Wikipedia and Wikidata
- Everything else against the work's own page; dead pages fall back to the Wayback Machine
- A few checks were made by hand in a browser or against a journal's ISSN record, and say so (`page(browser)`, `crossref(ISSN …)`)
- `page(bot-wall)` means the page exists but blocks automated reading; `curator` means no source page could be reached, and the site says the entry is not yet checked

## For AI assistants

- [`llms.txt`](llms.txt): index
- [`catalog.md`](catalog.md) / [`catalog.zh.md`](catalog.zh.md): full catalog in English / Chinese
- [`data/entries.json`](data/entries.json): raw data
- [`llms-full.txt`](llms-full.txt): the English catalog as one file
- [`fields/*.html`](fields/): one static page per field with every work (title, authors, year, one-line idea in both languages, link, a `#<work id>` anchor)

## Search engines and AI crawlers

The site is a JavaScript app, so `tools/seo_export.py` also writes plain HTML for crawlers that do not run JavaScript: the static home page inside `<main>` of `index.html` (about, how to cite, fields, highlights; `app.js` replaces it on load), the `<!-- seo:head -->` block (canonical, Open Graph, Twitter card, JSON-LD), `fields/*.html`, `sitemap.xml`, `robots.txt` (search and AI crawlers allowed) and `llms-full.txt`. `build_data.py` runs it after every build; run it alone with `python3 tools/seo_export.py`. The share image `assets/og.png` comes from `python3 tools/og_image.py`.

## Maintain it with AI

Open this folder in [Claude Code](https://claude.com/claude-code) and run:

```text
/add-work https://darioamodei.com/post/we-must-pace-the-frontier-part-2
/add-work The Dream Hotel, When There Are Wolves Again
```

`/add-work` (in [`.claude/commands/`](.claude/commands/)) adds the works to a curated source list, checks each against its source, finds an allowed image or video, writes it in both languages, rebuilds and publishes. Works are written as `W(...)` records in `data/src/*.py` (see [`data/src/_w.py`](data/src/_w.py)); `enrich.py` turns them into research batches in `data/raw/`.

| Script | Purpose |
|---|---|
| `python3 tools/check_src.py <stem>` | Lint a source list `data/src/<stem>.py`: taxonomy ids, vocabularies, text lengths, missing Chinese, duplicates |
| `python3 tools/enrich.py <field> [--recheck]` | Check every work in a source list against an authoritative source, find an allowed image, write `data/raw/<field>.json` and `data/reports/<field>.json` |
| `python3 tools/peek.py <stem>` | Show the lead image or video enrich found for each record (contact sheets in `data/shots/`) |
| `python3 tools/check_media.py <url>` / `--doi` / `--arxiv` / `--pmid` / `--og <page>` / `--figs <id>` / `--page <url>` | Check videos, images, papers and pages; list image candidates |
| `python3 tools/findurl.py <site root> <keyword>…` | Find the live URL of a page on a site |
| `python3 tools/arxiv_figs.py` / `python3 tools/shots.py` / `tools/screenshot.sh <url> <name>` | Open-licence arXiv figures; screenshots of works' own pages |
| `python3 tools/validate.py data/raw/<file>.json` (or `--all`) | Check a batch and the org files |
| `python3 tools/build_data.py [--recheck] [--offline]` | Merge batches, verify DOIs, arXiv ids and videos, write `data/entries.*`, `data/details.json`, catalogs and `llms.txt` |
| `python3 tools/mktax.py` | Regenerate `data/taxonomy.json` |
| `python3 tools/seo_export.py` | Static home and field pages, sitemap, robots.txt, JSON-LD, llms-full.txt (also run by `build_data.py`) |
| `tools/publish.sh "<message>"` | Validate all, rebuild, refuse on errors or unexpected removals, commit and push |
| `python3 tools/indexnow.py` | Optional, a few minutes after publishing: send the live sitemap's URLs to IndexNow (Bing, Yandex, Seznam, Naver); the key file is `3270cca7e9ed6df965bbdca2cbdec689.txt` |

## Run locally

```bash
./serve.sh   # rebuilds data/ and serves http://localhost:8941
```

## Data layout

| Path | Contents |
|---|---|
| `data/taxonomy.json` | Parts, fields, sub-fields, eras, concept families, facet vocabularies |
| `data/src/*.py` | Curated source lists (works, people, events, concepts) |
| `data/raw/*.json`, `data/orgs/*.json` | Research batches and Groups & People records, written by `enrich.py` |
| `data/meta/*.json`, `data/glossary.json` | Field histories and key concepts |
| `data/reports/*.json`, `data/enrich_report.json` | Enrichment problems for the curator |
| `data/updates.json`, `data/added.json` | What's New notes; date each work was added |
| `data/entries.json`, `data/entries.js`, `data/details.json` | Built dataset used by the site |
| `data/media/`, `data/media_cache.json`, `data/enrich_cache.json` | Image sources (arXiv figures, screenshots) and verification caches |
| `data/shots/` | Screenshots used as `local:` images |
| `assets/` | Site code, styles, model diagrams and compressed images |

## Credits

The site hosts no full texts. Images are og/press images from the work's own page, Wikimedia Commons files with their licences, open-licence arXiv figures, or Open Library covers, each credited on its work; they remain their owners'. The curation and text are © Reality Design Lab. To suggest a correction or an addition, please open an issue.
