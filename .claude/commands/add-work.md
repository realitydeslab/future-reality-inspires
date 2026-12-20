---
description: Research one or more futures studies, speculative design, design fiction, science fiction or futurism works, people or groups for Future Reality Inspire, add them (bilingual, classified, verified, with an allowed image or video), rebuild the site and catalogs, and publish.
argument-hint: <work title / URL / DOI / arXiv id / person or group> [, another …] [--no-push]
---

# Add to Future Reality Inspire

Input: `$ARGUMENTS` — one or more works (title, URL, DOI, arXiv id), people or groups, comma-separated. `--no-push` = build and preview locally, do not commit or publish.

Read `data/taxonomy.json` and `data/src/_w.py` first. The survey has thirteen fields in four groups: futures studies, foresight
and scenarios, anticipation (studying futures); speculative and critical design, design fiction, experiential and participatory
futures (designing futures); SF theory and utopia, SF literature, SF on screen, games and music, SF prototyping and SF as research
(fiction and futures); futurisms, theory of time, AI narratives, forecasting and hyperstition (culture and theory).

## Steps

1. **Log Amber's words first.** If the request carries Amber's words, append them verbatim (dated, with source) to `plan/research-log.md` (internal notes, not published) before anything else.
2. **Check duplicates.** `grep -il "<title words, DOI or arXiv id>" data/src/*.py data/raw/*.json data/orgs/*.json`.
3. **Research and verify** each work against its own source: `python3 tools/check_media.py --doi <doi> | --arxiv <id> | --page <url>`; `python3 tools/findurl.py <site> <keyword>` for moved pages. Title, creators, venue and year must come from the source.
4. **Write** each work as a `W(sub, kind, year, title, creators, venue, url, idea_en, idea_zh, field=…, lenses=[…])` record (see `data/src/_w.py`), in the field's source list `data/src/<field>.py` or in a dated batch such as `data/src/latest_<yyyy>_<mm>.py`. People and groups go in `PEOPLE` / `O(...)` records. One-line ideas in English and Chinese.
5. **Lint.** `python3 tools/check_src.py <stem>` until it reports no errors.
6. **Enrich.** `python3 tools/enrich.py <stem>`: checks each record against Crossref, arXiv, Open Library, Wikipedia / Wikidata or the work's own page, finds an allowed image (og:image, Commons, cover) or video, and writes `data/raw/<stem>.json`. Read `data/reports/<stem>.json` and fix every problem; `python3 tools/peek.py <stem>` shows the images found. For works with no image: `python3 tools/arxiv_figs.py` (open-licence arXiv figures) or `tools/screenshot.sh <url> <name>`.
7. **Validate.** `python3 tools/validate.py data/raw/<stem>.json` until ✓.
8. **What's New.** Add today's record at the top of `data/updates.json` (date, note_en, note_zh).
9. **Preview** (optional): `./serve.sh`, open `http://localhost:8941/#view=works&q=<title>`.
10. **Publish** (skip with `--no-push`): `tools/publish.sh "feat(data): add <name> (<n> works)"`
    It validates every batch, rebuilds, refuses to publish if validation fails or works disappeared, then commits and pushes.
11. **Report**: what was added (per field), visuals found, what was left out and why, live URL.
