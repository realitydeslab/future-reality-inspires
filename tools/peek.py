#!/usr/bin/env python3
"""Look at what enrich found for one source list.  Usage: python3 tools/peek.py <stem> [--people] [--no-sheet]
Prints each record's lead image (kind, url) or video, then writes contact sheets data/shots/_sheet-<stem>-N.png (open them with an image viewer)."""
import hashlib
import io
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check_media import _open  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TMP = ROOT / "data" / "cache" / "peek"


def lead(r):
    v = r.get("video") or {}
    if v.get("url") and "youtu" in v["url"]:
        vid = v["url"].split("v=")[-1].split("&")[0].split("/")[-1]
        return "video", f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
    ims = r.get("images") or ([r["image"]] if r.get("image") else [])
    if ims:
        return ims[0].get("kind", "?"), ims[0]["url"]
    return ("video" if v.get("url") else "-"), ""


def fetch(url):
    from PIL import Image
    TMP.mkdir(parents=True, exist_ok=True)
    f = TMP / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".jpg")
    try:
        if not f.exists():
            raw = (ROOT / url[6:]).read_bytes() if url.startswith("local:") else _open(url, {"Accept": "image/*"}, timeout=30).read(20_000_000)
            im = Image.open(io.BytesIO(raw)).convert("RGB")
            im.thumbnail((440, 300))
            im.save(f, "JPEG", quality=80)
        return Image.open(f), None
    except Exception as e:  # noqa: BLE001
        return None, f"{type(e).__name__}: {e}"


def main():
    stem = sys.argv[1]
    d = json.loads((ROOT / "data" / "raw" / f"{stem}.json").read_text())
    recs = d.get("people", []) if "--people" in sys.argv else d["works"]
    rows = []
    for r in recs:
        k, u = lead(r)
        rows.append((r["id"], r.get("kind", "person"), k, u))
        print(f"{r['id'][:46]:46s} {r.get('kind', 'person'):10s} {k:10s} {u[:110]}")
    n = sum(bool(u) or k == "video" for _, _, k, u in rows)
    print(f"{n}/{len(rows)} with an image or video")
    if "--no-sheet" in sys.argv:
        return
    from PIL import Image, ImageDraw
    with ThreadPoolExecutor(max_workers=6) as ex:
        got = list(ex.map(lambda row: fetch(row[3]) if row[3] else (None, "no image"), rows))
    cols, cw, ch, per = 6, 230, 196, 48
    tag = "people-" if "--people" in sys.argv else ""
    for page in range(0, len(rows), per):
        chunk = rows[page:page + per]
        sheet = Image.new("RGB", (cols * cw, ((len(chunk) + cols - 1) // cols) * ch), (238, 238, 238))
        dr = ImageDraw.Draw(sheet)
        for j, (rid, kind, k, u) in enumerate(chunk):
            x, y = (j % cols) * cw, (j // cols) * ch
            im, err = got[page + j]
            if im:
                im = im.copy()
                im.thumbnail((cw - 10, ch - 40))
                sheet.paste(im, (x + (cw - im.width) // 2, y + 5 + (ch - 40 - im.height) // 2))
            else:
                dr.rectangle([x + 5, y + 5, x + cw - 5, y + ch - 36], outline=(200, 80, 60))
                dr.text((x + 10, y + 60), (err or "")[:34], fill=(200, 80, 60))
            dr.text((x + 6, y + ch - 32), rid[:36], fill=(0, 0, 0))
            dr.text((x + 6, y + ch - 18), f"{kind} · {k}" + (f" · {im.width}px" if im else ""), fill=(110, 110, 110))
        out = ROOT / "data" / "shots" / f"_sheet-{tag}{stem}-{page // per + 1}.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        sheet.save(out)
        print("sheet:", out)


if __name__ == "__main__":
    main()
