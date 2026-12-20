#!/usr/bin/env python3
"""For arXiv works without an image: if the paper's arXiv licence is Creative Commons (including NC/ND: the site is non-commercial and shows the figure unaltered), take the first figure of
its arXiv HTML version as a `figure` image, credited and licensed. Writes data/media/arxiv.json (read by build_data.py).

Usage: python3 tools/arxiv_figs.py
"""
import json
import re
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "inspire-catalog-linkcheck/2.0 (static bibliography builder; low request rate)"}
OPEN = re.compile(r"creativecommons\.org/(licenses/by|publicdomain/zero)", re.I)  # any CC licence: the site is non-commercial and shows figures unaltered, credited


def get(url: str) -> str:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        return r.read().decode("utf-8", "replace")


def main():
    out = {}
    for f in sorted((ROOT / "data" / "raw").glob("*.json")):
        for w in json.loads(f.read_text())["works"]:
            aid = (w.get("paper") or {}).get("arxiv")
            if not aid or w.get("images") or (w.get("video") or {}).get("url"):
                continue
            try:
                abs_page = get(f"https://arxiv.org/abs/{aid}")
                lic = next(iter(re.findall(r'href="(https?://creativecommons\.org/[^"]+)"', abs_page)), "")
                if not OPEN.search(lic):
                    print(f"{aid}: licence not open ({lic or 'arXiv default'})")
                    continue
                html = get(f"https://arxiv.org/html/{aid}")
                srcs = [x for x in re.findall(r'<figure[^>]*>(?:(?!</figure>).)*?<img[^>]+src="([^"]+)"', html, re.S) if not x.startswith("data:")]
                if not srcs:
                    print(f"{aid}: no HTML figure")
                    continue
                src = srcs[0]
                base = re.search(r'<base href="([^"]+)"', html)
                url = urllib.request.urljoin(base.group(1) if base else f"https://arxiv.org/html/{aid}/", src)
                url = urllib.request.urljoin("https://arxiv.org/", url) if url.startswith("/") else url
                name = re.sub(r"/(\d)\.0/?$", r" \1.0", lic.split("creativecommons.org/")[1].strip("/")).replace("licenses/", "CC ").replace("publicdomain/zero", "CC0").upper()
                out[w["id"]] = {"images": [{"url": url, "kind": "figure", "credit": f"Figure from {w['authors'][:80]}, arXiv:{aid}",
                                            "licence": name, "source": f"https://arxiv.org/abs/{aid}"}]}
                print(f"{aid}: {name} {url}")
            except Exception as e:  # noqa: BLE001
                print(f"{aid}: {type(e).__name__} {e}")
            time.sleep(3)
    (ROOT / "data" / "media").mkdir(exist_ok=True)
    (ROOT / "data" / "media" / "arxiv.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(f"{len(out)} figures")


if __name__ == "__main__":
    main()
