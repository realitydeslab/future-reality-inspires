#!/usr/bin/env python3
"""Screenshot pass: for works with no image or video whose source page is the work's own page,
take a headless-Chrome screenshot (1280×800) into data/shots/<id>.png and list it in data/media/shots.json
as a `screenshot` image. Journal and publisher pages of papers are skipped (their cards stay typographic).

Usage: python3 tools/shots.py [--redo]     then look at the contact sheet: python3 tools/shots.py --sheet
"""
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
RAW, SHOTS, MEDIA = ROOT / "data" / "raw", ROOT / "data" / "shots", ROOT / "data" / "media"
SKIP_HOSTS = re.compile(r"doi\.org|arxiv\.org|sciencedirect|springer|wiley|sagepub|tandfonline|emerald|jstor|acm\.org|ieee|nature\.com|science\.org|"
                        r"oup\.com|cambridge\.org|muse\.jhu|pubmed|ncbi|openlibrary|wikipedia|amazon|goodreads|lesswrong|alignmentforum|"
                        r"youtube|vimeo|figshare|researchgate|dukeupress|press\.|books\.google|worldcat|mitpress|ucpress|uchicago")
SKIP_KINDS = {"paper", "book", "fiction"}


def candidates() -> list:
    out = []
    for f in sorted(RAW.glob("*.json")):
        for w in json.loads(f.read_text()).get("works", []):
            imgs = [i for i in w.get("images") or [] if "/small/" not in i.get("url", "")]  # thumbnails too small to use
            if imgs or (w.get("video") or {}).get("url"):
                continue
            u = w.get("source_url") or ""
            if not u or w.get("kind") in SKIP_KINDS or SKIP_HOSTS.search(urlparse(u).netloc + urlparse(u).path[:12]):
                continue
            out.append((w["id"], u, w["title"]))
    return out


def shoot(item, redo=False):
    wid, url, _ = item
    png = SHOTS / f"{wid}.png"
    if png.exists() and not redo:
        return wid, True
    # raw archived page without the Wayback toolbar
    u = re.sub(r"(web\.archive\.org/web/\d+)/", r"\1id_/", url)
    try:
        subprocess.run(["timeout", "90", "google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars", "--mute-audio",
                        "--window-size=1280,800", "--virtual-time-budget=10000", f"--screenshot={png}", u],
                       capture_output=True, check=False)
    except Exception:  # noqa: BLE001
        return wid, False
    return wid, png.exists() and png.stat().st_size > 15_000


def main():
    SHOTS.mkdir(parents=True, exist_ok=True)
    MEDIA.mkdir(parents=True, exist_ok=True)
    items = candidates()
    if "--sheet" in sys.argv:
        sheet(items)
        return
    print(f"{len(items)} candidates")
    with ThreadPoolExecutor(max_workers=4) as ex:
        res = dict(ex.map(lambda i: shoot(i, "--redo" in sys.argv), items))
    bad = set(json.loads((SHOTS / "rejected.json").read_text())) if (SHOTS / "rejected.json").exists() else set()
    media = {}
    for wid, url, title in items:
        if res.get(wid) and wid not in bad:
            host = urlparse(re.sub(r"^https?://web\.archive\.org/web/\d+/", "", url)).netloc.removeprefix("www.")
            media[wid] = {"images": [{"url": f"local:data/shots/{wid}.png", "kind": "screenshot", "credit": f"Screenshot of {host}",
                                      "licence": f"© {host}; screenshot of the work's own page" + (" (archived)" if "web.archive.org" in url else ""),
                                      "source": url}]}
    (MEDIA / "shots.json").write_text(json.dumps(media, indent=1, ensure_ascii=False))
    print(f"{len(media)} screenshots listed; {sum(not v for v in res.values())} failed; {len(bad)} rejected")


def sheet(items):
    """Contact sheet of all screenshots for a visual check (data/shots/_sheet-N.png)."""
    from PIL import Image, ImageDraw  # noqa: PLC0415
    files = [(wid, SHOTS / f"{wid}.png") for wid, _, _ in items if (SHOTS / f"{wid}.png").exists()]
    per, cols, tw, th = 30, 5, 320, 200
    for n in range(0, len(files), per):
        chunk = files[n:n + per]
        rows = (len(chunk) + cols - 1) // cols
        im = Image.new("RGB", (cols * tw, rows * (th + 18)), "white")
        d = ImageDraw.Draw(im)
        for i, (wid, p) in enumerate(chunk):
            t = Image.open(p).convert("RGB")
            t.thumbnail((tw - 6, th - 6))
            x, y = (i % cols) * tw, (i // cols) * (th + 18)
            im.paste(t, (x + 3, y + 3))
            d.text((x + 4, y + th + 2), wid[:48], fill="black")
        out = SHOTS / f"_sheet-{n // per + 1}.png"
        im.save(out)
        print(out)


if __name__ == "__main__":
    main()
