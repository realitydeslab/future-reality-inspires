"""Tell Bing, Yandex, Seznam, Naver and other IndexNow engines that the site's pages changed. Optional, after publishing:

    python3 tools/indexnow.py [https://future.reality.design]

Reads the live sitemap.xml and POSTs its URLs to https://api.indexnow.org/indexnow. The key file
/<KEY>.txt at the site root proves ownership; the key is public by design. Standard library only."""
import json
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

KEY = "3270cca7e9ed6df965bbdca2cbdec689"
SITE = (sys.argv[1] if len(sys.argv) > 1 else "https://future.reality.design").rstrip("/")


def main() -> None:
    host = urlparse(SITE).netloc
    with urllib.request.urlopen(f"{SITE}/sitemap.xml", timeout=30) as r:
        root = ET.fromstring(r.read())
    urls = [e.text.strip() for e in root.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc") if e.text]
    body = json.dumps({"host": host, "key": KEY, "keyLocation": f"https://{host}/{KEY}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            status, text = r.status, r.read().decode(errors="replace")
    except urllib.error.HTTPError as e:
        status, text = e.code, e.read().decode(errors="replace")
    print(f"IndexNow: HTTP {status}, {len(urls)} URLs sent {text[:300]}")
    sys.exit(0 if status in (200, 202) else 1)


if __name__ == "__main__":
    main()
