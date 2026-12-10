"""Regenerate every Echoflow icon asset from one geometry.

Run from the repo root: python3 packaging/make_icons.py  (needs Pillow; macOS for .icns)
"""
import math, os, shutil, subprocess, tempfile
from PIL import Image, ImageDraw

# Geometry in a 1024 canvas: a dot and three ripples opening to the right.
DOT = (372, 512, 64)                       # cx, cy, r
ARCS = [(160, 1.0), (258, 0.78), (356, 0.55)]  # radius, opacity
STROKE, SPAN = 60, 48                      # stroke width, half-angle (deg)
BG = (100, 100, 924, 924, 186)             # macOS icon body + corner radius
STOPS = [(0.0, (43, 200, 255)), (0.5, (47, 107, 255)), (1.0, (75, 75, 255))]


def lerp_stops(t):
    for (t0, c0), (t1, c1) in zip(STOPS, STOPS[1:]):
        if t <= t1:
            k = (t - t0) / (t1 - t0)
            return tuple(round(a + (b - a) * k) for a, b in zip(c0, c1))
    return STOPS[-1][1]


def mark_layer(size, scale, offset=(0, 0)):
    """White mark on transparent, drawn at `scale` px per canvas unit."""
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ox, oy = offset
    cx, cy, r = (DOT[0] - ox) * scale, (DOT[1] - oy) * scale, DOT[2] * scale
    parts = [(1.0, lambda d: d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255))]
    for radius, alpha in ARCS:
        def draw_arc(d, R=radius * scale):
            w = STROKE * scale
            d.arc((cx - R, cy - R, cx + R, cy + R), -SPAN, SPAN, fill=255, width=round(w))
            for a in (-SPAN, SPAN):  # round caps
                ex = cx + (R - w / 2) * math.cos(math.radians(a))
                ey = cy + (R - w / 2) * math.sin(math.radians(a))
                d.ellipse((ex - w / 2, ey - w / 2, ex + w / 2, ey + w / 2), fill=255)
        parts.append((alpha, draw_arc))
    for alpha, fn in parts:
        mask = Image.new("L", (size, size), 0)
        fn(ImageDraw.Draw(mask))
        mask = mask.point(lambda v: round(v * alpha))
        out.alpha_composite(Image.merge("RGBA", (*[Image.new("L", (size, size), 255)] * 3, mask)))
    return out


def app_icon(px):
    S = 1024 * 4
    grad = Image.new("RGB", (256, 256))
    grad.putdata([lerp_stops((x + y) / 510) for y in range(256) for x in range(256)])
    grad = grad.resize((S, S), Image.BICUBIC).convert("RGBA")
    x0, y0, x1, y1, rad = (v * 4 for v in BG)
    body = Image.new("L", (S, S), 0)
    ImageDraw.Draw(body).rounded_rectangle((x0, y0, x1, y1), rad, fill=255)
    grad.putalpha(body)
    grad.alpha_composite(mark_layer(S, 4))
    return grad.resize((px, px), Image.LANCZOS)


def glyph(px):
    # Tight square around the mark with a little padding.
    left, right = DOT[0] - DOT[2] - 8, DOT[0] + ARCS[-1][0] + STROKE / 2 + 8
    side = right - left
    top = 512 - side / 2
    S = px * 8
    return mark_layer(S, S / side, (left, top)).resize((px, px), Image.LANCZOS)


def svg():
    cx, cy, r = DOT
    arcs = []
    for R, a in ARCS:
        R -= STROKE / 2
        sx, sy = cx + R * math.cos(math.radians(-SPAN)), cy + R * math.sin(math.radians(-SPAN))
        ex, ey = cx + R * math.cos(math.radians(SPAN)), cy + R * math.sin(math.radians(SPAN))
        arcs.append(f'<path d="M{sx:.1f} {sy:.1f}A{R} {R} 0 0 1 {ex:.1f} {ey:.1f}" opacity="{a}"/>')
    stops = "".join(f'<stop offset="{t}" stop-color="rgb{c}"/>' for t, c in STOPS)
    x0, y0, x1, y1, rad = BG
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">{stops}</linearGradient></defs>
<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="{rad}" fill="url(#g)"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/>
<g fill="none" stroke="#fff" stroke-width="{STROKE}" stroke-linecap="round">{"".join(arcs)}</g>
</svg>
'''


if __name__ == "__main__":
    A = "assets"
    big = app_icon(1024)
    big.save(f"{A}/icon-1024.png")
    open(f"{A}/icon.svg", "w").write(svg())
    sizes = {"icon.png": 512, "32x32.png": 32, "64x64.png": 64, "128x128.png": 128,
             "128x128@2x.png": 256, "StoreLogo.png": 50}
    sizes.update({f"Square{n}x{n}Logo.png": n for n in (30, 44, 71, 89, 107, 142, 150, 284, 310)})
    for name, px in sizes.items():
        big.resize((px, px), Image.LANCZOS).save(f"{A}/icons/{name}")
    big.save(f"{A}/icons/icon.ico", sizes=[(s, s) for s in (16, 24, 32, 48, 64, 128, 256)])
    glyph(64).save(f"{A}/tray-icon.png")
    glyph(56).save(f"{A}/app-glyph.png")
    if shutil.which("iconutil"):
        d = tempfile.mkdtemp() + "/Echoflow.iconset"
        os.makedirs(d)
        for s in (16, 32, 128, 256, 512):
            big.resize((s, s), Image.LANCZOS).save(f"{d}/icon_{s}x{s}.png")
            big.resize((s * 2, s * 2), Image.LANCZOS).save(f"{d}/icon_{s}x{s}@2x.png")
        subprocess.run(["iconutil", "-c", "icns", d, "-o", f"{A}/icons/icon.icns"], check=True)
    print("icons written")
