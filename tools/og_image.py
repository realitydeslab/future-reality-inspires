"""Draw the 1200x630 share image (assets/og.png) from the site's own identity: dark ground, orange accent, the favicon's
futures-cone mark and the masthead line. Run by hand when the title changes: python3 tools/og_image.py
Needs Pillow and the Inter Display / Noto Sans CJK / DejaVu Sans Mono fonts (paths below; Debian/Ubuntu packages)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "og.png"
W, H, S = 1200, 630, 2  # drawn at 2x, then downsampled
BG, INK, MUTED, ACCENT = "#0a0a0a", "#f4f4f4", "#a3a3a3", "#ff8a1f"
SANS = "/usr/share/fonts/opentype/inter/InterDisplay-Regular.otf"
CJK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def font(path, size, index=0):
    return ImageFont.truetype(path, size * S, index=index)


def main() -> None:
    im = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(im)
    # the favicon's mark: a point opening into a cone of futures, with two arcs
    ox, oy, k = 1010 * S, 120 * S, 2.4 * S
    P = lambda x, y: (ox + (x - 12) * k, oy + (y - 32) * k)  # noqa: E731
    lw = int(3 * k)
    d.line([P(12, 32), P(52, 14)], fill=ACCENT, width=lw)
    d.line([P(12, 32), P(52, 50)], fill=ACCENT, width=lw)
    for r, col in ((20, "#8a4c13"), (28, ACCENT)):
        cx, cy = P(34 - 20 + 0, 32) if r == 20 else P(44 - 28, 32)
        d.arc([cx - r * k, cy - r * k, cx + r * k, cy + r * k], -53, 53, fill=col, width=lw)
    d.ellipse([P(8, 28), P(16, 36)], fill=ACCENT)
    x = 72 * S
    d.text((x, 64 * S), "reality design lab", font=font(SANS, 30), fill=INK)
    d.text((x, 102 * S), "design new realities", font=font(SANS, 22), fill=MUTED)
    big = font(SANS, 88)
    d.text((x, 214 * S), "Futures,", font=big, fill=INK)
    d.text((x, 310 * S), "imagined, shared,", font=big, fill=ACCENT)
    d.text((x, 406 * S), "enacted, generated", font=big, fill=ACCENT)
    w = d.textlength("enacted, generated", font=big)
    d.text((x + w, 406 * S), ".", font=big, fill=INK)
    d.text((x, 540 * S), "Future Reality Inspire  ·  未来，被想象、被分享、被演绎、被生成。", font=font(CJK, 26, 2), fill=INK)
    d.text((x, 584 * S), "future.reality.design", font=font(MONO, 20), fill=MUTED)
    im.resize((W, H), Image.LANCZOS).save(OUT, optimize=True)
    print(OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
