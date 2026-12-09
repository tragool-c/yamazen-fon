#!/usr/bin/env python3
"""Draw the KuRemote icon and write every icon file the app ships.

Run from the repository root:  python3 res/kuremote/make_icons.py
Needs Pillow. The same shapes are written as SVG to flutter/assets/icon.svg.
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
S = 1024  # design grid
C1 = (249, 115, 22)  # orange, top-left
C2 = (219, 39, 119)  # pink, bottom-right
WHITE = (255, 255, 255, 255)

# Shapes on the 1024 grid.
BG_RADIUS = 224
SCREEN = (176, 232, 848, 700)
SCREEN_RADIUS = 72
NECK = (452, 700, 572, 790)
BASE = (332, 780, 692, 836)
K_BAR = [(352, 320), (444, 320), (444, 612), (352, 612)]
K_UP = [(420, 470), (590, 320), (706, 320), (486, 520)]
K_DOWN = [(470, 430), (706, 612), (590, 612), (420, 508)]


def gradient(size):
    img = Image.new("RGBA", (size, size))
    px = img.load()
    for y in range(size):
        for x in range(size):
            t = (x + y) / (2 * (size - 1))
            px[x, y] = tuple(int(C1[i] + (C2[i] - C1[i]) * t) for i in range(3)) + (255,)
    return img


def glyph_mask(scale=4, with_k=True):
    """White monitor with the K cut out of it, as an L mask on the 1024 grid."""
    n = S * scale
    m = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(m)
    sc = lambda box: tuple(v * scale for v in box)
    d.rounded_rectangle(sc(SCREEN), radius=SCREEN_RADIUS * scale, fill=255)
    d.rectangle(sc(NECK), fill=255)
    d.rounded_rectangle(sc(BASE), radius=28 * scale, fill=255)
    if with_k:
        for poly in (K_BAR, K_UP, K_DOWN):
            d.polygon([(x * scale, y * scale) for x, y in poly], fill=0)
    return m.resize((S, S), Image.LANCZOS)


def full_icon(rounded=True):
    """Gradient tile with the white monitor glyph, 1024 px."""
    bg = gradient(S)
    if rounded:
        mask = Image.new("L", (S * 4, S * 4), 0)
        ImageDraw.Draw(mask).rounded_rectangle(
            (0, 0, S * 4 - 1, S * 4 - 1), radius=BG_RADIUS * 4, fill=255
        )
        bg.putalpha(mask.resize((S, S), Image.LANCZOS))
    white = Image.new("RGBA", (S, S), WHITE)
    bg.paste(white, (0, 0), glyph_mask())
    return bg


def silhouette(size):
    """White glyph on transparent, for tray and notification icons."""
    img = Image.new("LA", (S, S), (255, 0))
    img.putalpha(glyph_mask())
    return img.resize((size, size), Image.LANCZOS)


def save(img, rel, size=None, mode=None):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    out = img.resize((size, size), Image.LANCZOS) if size else img
    if mode:
        out = out.convert(mode)
    out.save(path)
    print("wrote", rel)


def main():
    icon = full_icon()
    square = full_icon(rounded=False)

    for rel, size in [
        ("res/icon.png", 1024),
        ("res/mac-icon.png", 1024),
        ("res/128x128@2x.png", 256),
        ("res/128x128.png", 128),
        ("res/64x64.png", 64),
        ("res/32x32.png", 32),
        ("flutter/assets/icon.png", 512),
    ]:
        save(icon, rel, size)

    ico_sizes = [(s, s) for s in (16, 20, 24, 32, 40, 48, 64, 96, 128, 256)]
    for rel in ("res/icon.ico", "flutter/windows/runner/resources/app_icon.ico"):
        icon.save(ROOT / rel, sizes=ico_sizes)
        print("wrote", rel)
    icon.save(ROOT / "res/tray-icon.ico", sizes=[(16, 16), (24, 24), (32, 32)])
    print("wrote res/tray-icon.ico")

    save(silhouette(60), "res/mac-tray-dark-x2.png")
    save(silhouette(48), "res/mac-tray-light-x2.png")

    # Android: legacy icons, adaptive foreground (full-bleed tile, the mask clips it),
    # a monochrome layer for themed icons, and the notification icon.
    android = "flutter/android/app/src/main/res"
    for dpi, base in [("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)]:
        save(icon, f"{android}/mipmap-{dpi}/ic_launcher.png", base)
        round_icon = square.resize((base, base), Image.LANCZOS)
        circle = Image.new("L", (base * 4, base * 4), 0)
        ImageDraw.Draw(circle).ellipse((0, 0, base * 4 - 1, base * 4 - 1), fill=255)
        round_icon.putalpha(circle.resize((base, base), Image.LANCZOS))
        save(round_icon, f"{android}/mipmap-{dpi}/ic_launcher_round.png")
        fg = base * 9 // 4  # 108dp canvas for a 48dp icon
        # Keep the glyph inside the 66 dp safe zone: draw the tile at 108 dp, glyph at ~62%.
        tile = gradient(fg)
        glyph = glyph_mask().resize((fg * 62 // 100,) * 2, Image.LANCZOS)
        off = (fg - glyph.size[0]) // 2
        tile.paste(Image.new("RGBA", glyph.size, WHITE), (off, off), glyph)
        save(tile, f"{android}/mipmap-{dpi}/ic_launcher_foreground.png")
        mono = Image.new("LA", (fg, fg), (255, 0))
        mono.paste(Image.new("LA", glyph.size, (255, 255)), (off, off), glyph)
        save(mono, f"{android}/mipmap-{dpi}/ic_launcher_monochrome.png")
        save(silhouette(base // 2), f"{android}/mipmap-{dpi}/ic_stat_logo.png")

    write_svg(ROOT / "flutter/assets/icon.svg")


def write_svg(path):
    pts = lambda poly: " ".join(f"{x},{y}" for x, y in poly)
    x0, y0, x1, y1 = SCREEN
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="rgb{C1}"/>
      <stop offset="1" stop-color="rgb{C2}"/>
    </linearGradient>
  </defs>
  <rect width="{S}" height="{S}" rx="{BG_RADIUS}" fill="url(#g)"/>
  <rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="{SCREEN_RADIUS}" fill="#fff"/>
  <rect x="{NECK[0]}" y="{NECK[1]}" width="{NECK[2] - NECK[0]}" height="{NECK[3] - NECK[1]}" fill="#fff"/>
  <rect x="{BASE[0]}" y="{BASE[1]}" width="{BASE[2] - BASE[0]}" height="{BASE[3] - BASE[1]}" rx="28" fill="#fff"/>
  <polygon points="{pts(K_BAR)}" fill="url(#g)"/>
  <polygon points="{pts(K_UP)}" fill="url(#g)"/>
  <polygon points="{pts(K_DOWN)}" fill="url(#g)"/>
</svg>
"""
    path.write_text(svg)
    print("wrote", path.relative_to(ROOT))


if __name__ == "__main__":
    main()
