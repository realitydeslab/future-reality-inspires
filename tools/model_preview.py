#!/usr/bin/env python3
"""Render the model diagrams in assets/models/ to PNG (English and Chinese) and lint them.
Usage: python3 tools/model_preview.py [stem ...]   (no stem: all). Output: data/shots/models/<stem>.en.png, <stem>.zh.png
Checks: viewBox 0 0 800 500, class="model", the shared <style> block, every <text> has data-en and data-zh, no raster images,
no external references, no text outside the canvas (rough estimate from the label length)."""
import html, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIR, OUT = ROOT / "assets" / "models", ROOT / "data" / "shots" / "models"
TEMPLATE_STYLE = re.search(r"<style>.*?</style>", (DIR / "_template.svg").read_text(), re.S).group(0)
TEXT = re.compile(r"<text\b([^>]*)>(.*?)</text>", re.S)


def width(s, size):
    return sum(size * (1.0 if ord(c) > 0x2E80 else 0.56) for c in s)


def lint(stem, svg):
    errs = []
    if 'viewBox="0 0 800 500"' not in svg:
        errs.append("viewBox must be 0 0 800 500")
    if 'class="model"' not in svg:
        errs.append('root needs class="model"')
    if TEMPLATE_STYLE not in svg:
        errs.append("the <style> block must be copied unchanged from _template.svg")
    if re.search(r"<image\b|xlink:href=\"http|href=\"http|<foreignObject|<script|@import|url\(http", svg):
        errs.append("no images, scripts, foreignObject or external references")
    if "<title" not in svg:
        errs.append("needs a <title>")
    n = 0
    for attrs, body in TEXT.findall(svg):
        n += 1
        en, zh = re.search(r'data-en="([^"]*)"', attrs), re.search(r'data-zh="([^"]*)"', attrs)
        if not en or not zh:
            errs.append(f"text without data-en/data-zh: {body.strip()[:40]!r}"); continue
        if "<tspan" in body:
            errs.append(f"no <tspan>: one <text> per line ({en.group(1)[:30]!r})")
        if html.unescape(en.group(1)).strip() != html.unescape(re.sub(r"<[^>]+>", "", body)).strip():
            errs.append(f"text content must equal data-en: {en.group(1)[:40]!r}")
        if not re.search(r"[一-鿿]", zh.group(1)) and re.search(r"[A-Za-z]{3}", zh.group(1)) and not re.fullmatch(r"[A-Z0-9 ×/.\-–+]+", zh.group(1)):
            pass  # names and acronyms may stay in Latin letters
        x = re.search(r'\bx="([\d.]+)"', attrs)
        anchor = (re.search(r'text-anchor="(\w+)"', attrs) or [None, "start"])[1]
        size = 17 if "t-h" in attrs else 12.5 if "t-s" in attrs else 15
        fs = re.search(r'font-size="([\d.]+)"', attrs)
        size = float(fs.group(1)) if fs else size
        if x and "rotate" not in attrs:
            for lang, m in (("en", en), ("zh", zh)):
                w, x0 = width(html.unescape(m.group(1)), size), float(x.group(1))
                lo, hi = (x0 - w / 2, x0 + w / 2) if anchor == "middle" else (x0 - w, x0) if anchor == "end" else (x0, x0 + w)
                if lo < 4 or hi > 796:
                    errs.append(f"{lang} label may leave the canvas ({lo:.0f}…{hi:.0f}): {m.group(1)[:40]!r}")
    if n == 0:
        errs.append("no text labels")
    return errs


def to_zh(svg):
    def rep(m):
        zh = re.search(r'data-zh="([^"]*)"', m.group(1))
        return f"<text{m.group(1)}>{zh.group(1) if zh else m.group(2)}</text>"
    return TEXT.sub(rep, svg)


def render(svg_text, out):
    with tempfile.TemporaryDirectory() as td:
        page = pathlib.Path(td) / "p.html"
        page.write_text(f'<!doctype html><meta charset="utf-8"><body style="margin:0;background:#fff">{svg_text}')
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={td}/prof",
                        f"--screenshot={out}", "--window-size=800,500", "--force-device-scale-factor=1.5", page.as_uri()],
                       capture_output=True, timeout=90)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    stems = [a for a in sys.argv[1:] if not a.startswith("-")] or sorted(p.stem for p in DIR.glob("*.svg") if not p.name.startswith("_"))
    bad = 0
    for stem in stems:
        p = DIR / f"{stem}.svg"
        if not p.exists():
            print(f"ERROR {stem}: assets/models/{stem}.svg not found"); bad += 1; continue
        svg = p.read_text()
        errs = lint(stem, svg)
        for e in errs:
            print(f"ERROR {stem}: {e}")
        bad += len(errs)
        if "--no-render" not in sys.argv:
            render(svg, OUT / f"{stem}.en.png"); render(to_zh(svg), OUT / f"{stem}.zh.png")
            print(f"{stem}: data/shots/models/{stem}.en.png, {stem}.zh.png" + ("" if not errs else f"  ({len(errs)} errors)"))
    print(f"{len(stems)} diagrams, {bad} errors")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
