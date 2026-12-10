"""Render the v1.0 launch post (assets/marketing/post-v1.png) in the app's theme.

Run: python3 packaging/make_post.py   (needs Pillow; macOS for Helvetica Neue)
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "marketing" / "post-v1.png"
S = 2  # supersample, downscaled at the end
W, H = 1080 * S, 1350 * S

FONT = "/System/Library/Fonts/HelveticaNeue.ttc"
BOLD, MEDIUM, REGULAR = 1, 10, 0

FG = (242, 245, 251)
MUTED = (147, 160, 184)
CYAN = (43, 200, 255)
BLUE = (47, 107, 255)
BRAND = (61, 123, 255)
INDIGO = (75, 75, 255)


def font(size, face):
    return ImageFont.truetype(FONT, size * S, index=face)


def lerp(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def gradient(w, h, stops, horizontal=True):
    """Linear gradient image from (t, rgb) stops."""
    n = w if horizontal else h
    line = Image.new("RGB", (n, 1) if horizontal else (1, n))
    px = line.load()
    for i in range(n):
        t = i / max(n - 1, 1)
        for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
            if t0 <= t <= t1:
                c = lerp(c0, c1, (t - t0) / (t1 - t0))
                break
        px[(i, 0) if horizontal else (0, i)] = c
    return line.resize((w, h))


def glow(canvas, cx, cy, r, color, alpha):
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse((cx - r, cy - r, cx + r, cy + r), fill=color + (alpha,))
    canvas.alpha_composite(layer.filter(ImageFilter.GaussianBlur(r * 0.55)))


def rounded_mask(size, radius):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), radius, fill=255)
    return m


def main():
    # Background: navy vertical gradient + the app's three top glows.
    img = gradient(W, H, [(0, (16, 22, 40)), (1, (8, 11, 22))], horizontal=False).convert("RGBA")
    glow(img, int(W * 0.12), int(H * 0.05), 520 * S, CYAN, 70)
    glow(img, int(W * 0.55), int(H * 0.02), 620 * S, BLUE, 90)
    glow(img, int(W * 0.95), int(H * 0.12), 520 * S, INDIGO, 80)
    glow(img, int(W * 0.80), int(H * 0.62), 420 * S, BLUE, 55)
    d = ImageDraw.Draw(img)
    pad = 72 * S

    # Header: icon + wordmark, release pill on the right.
    icon = Image.open(ROOT / "assets" / "icon-1024.png").convert("RGBA")
    icon = icon.crop((100, 100, 924, 924)).resize((88 * S, 88 * S), Image.LANCZOS)
    img.alpha_composite(icon, (pad, pad))
    d.text((pad + 108 * S, pad + 44 * S), "EchoFlow", font=font(40, BOLD), fill=FG, anchor="lm")

    pill_f = font(22, BOLD)
    label = "v1.0  ·  OUT NOW"
    tw = d.textlength(label, font=pill_f)
    pw, ph = int(tw + 52 * S), 52 * S
    px0, py0 = W - pad - pw, pad + 18 * S
    pill = gradient(pw, ph, [(0, BLUE), (1, CYAN)]).convert("RGBA")
    pill.putalpha(rounded_mask((pw, ph), ph // 2))
    img.alpha_composite(pill, (px0, py0))
    d.text((px0 + pw / 2, py0 + ph / 2), label, font=pill_f, fill=(255, 255, 255), anchor="mm")

    # Headline with the last line in the brand gradient.
    y = pad + 170 * S
    head = font(84, BOLD)
    for line in ("Your Soundcore", "headphones,"):
        d.text((pad, y), line, font=head, fill=FG)
        y += 96 * S
    last = "one click away."
    lw = int(d.textlength(last, font=head)) + 8 * S
    lh = 110 * S
    mask = Image.new("L", (lw, lh), 0)
    ImageDraw.Draw(mask).text((0, 0), last, font=head, fill=255)
    grad = gradient(lw, lh, [(0, CYAN), (1, BRAND)]).convert("RGBA")
    grad.putalpha(mask)
    img.alpha_composite(grad, (pad, y))
    y += 128 * S
    d.text((pad, y), "Soundcore controls in your menu bar or system tray.", font=font(30, REGULAR), fill=MUTED)

    # Screenshot on the right with shadow and blue glow.
    shot = Image.open(ROOT / "assets" / "screenshots" / "control.png").convert("RGBA")
    sw = 360 * S
    sh = round(shot.height * sw / shot.width)
    shot = shot.resize((sw, sh), Image.LANCZOS)
    sx, sy = W - pad - sw, 652 * S
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        (sx, sy + 30 * S, sx + sw, sy + sh + 30 * S), 40 * S, fill=(0, 0, 0, 170)
    )
    img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(40 * S)))
    glow(img, sx + sw // 2, sy + sh // 2, 300 * S, BLUE, 45)
    img.alpha_composite(shot, (sx, sy))
    d = ImageDraw.Draw(img)

    # Feature list on the left.
    features = [
        ("Noise cancelling", "in one click"),
        ("EQ presets", "built-in or your own"),
        ("Battery", "left, right and case"),
        ("40+ models", "detected automatically"),
        ("Auto updates", "always the latest"),
    ]
    fy = 680 * S
    for title, sub in features:
        cx, cy = pad + 14 * S, fy + 22 * S
        d.ellipse((cx - 14 * S, cy - 14 * S, cx + 14 * S, cy + 14 * S), fill=BRAND + (255,))
        d.line((cx - 6 * S, cy, cx - 1 * S, cy + 5 * S, cx + 7 * S, cy - 5 * S), fill=FG, width=4 * S, joint="curve")
        d.text((pad + 46 * S, fy), title, font=font(32, BOLD), fill=FG)
        d.text((pad + 46 * S, fy + 42 * S), sub, font=font(24, REGULAR), fill=MUTED)
        fy += 104 * S

    # Footer: hairline, platforms, URL.
    fy = H - pad - 92 * S
    d.line((pad, fy, W - pad, fy), fill=(38, 46, 68), width=2 * S)
    d.text((pad, fy + 30 * S), "macOS  ·  Windows  ·  Linux  ·  Free & open source", font=font(24, MEDIUM), fill=MUTED)
    d.text((pad, fy + 66 * S), "nexauracore.com/echoflow", font=font(30, BOLD), fill=CYAN)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").resize((W // S, H // S), Image.LANCZOS).save(OUT, optimize=True)
    print(f"wrote {OUT.relative_to(ROOT)}")


def story():
    """1080x1920 (9:16) for WhatsApp Status / Stories. Key content stays
    inside y 220..1700, clear of the apps' top and bottom overlays."""
    w, h = 1080 * S, 1920 * S
    img = gradient(w, h, [(0, (16, 22, 40)), (1, (8, 11, 22))], horizontal=False).convert("RGBA")
    glow(img, int(w * 0.10), int(h * 0.08), 560 * S, CYAN, 70)
    glow(img, int(w * 0.55), int(h * 0.05), 660 * S, BLUE, 90)
    glow(img, int(w * 0.95), int(h * 0.15), 540 * S, INDIGO, 80)
    glow(img, int(w * 0.50), int(h * 0.60), 520 * S, BLUE, 60)
    d = ImageDraw.Draw(img)
    cx = w // 2

    # Header, centred: icon + wordmark, then the release pill.
    icon = Image.open(ROOT / "assets" / "icon-1024.png").convert("RGBA")
    icon = icon.crop((100, 100, 924, 924)).resize((96 * S, 96 * S), Image.LANCZOS)
    word_f = font(44, BOLD)
    ww = d.textlength("EchoFlow", font=word_f)
    gx = int(cx - (96 * S + 22 * S + ww) / 2)
    top = 200 * S
    img.alpha_composite(icon, (gx, top))
    d.text((gx + 118 * S, top + 48 * S), "EchoFlow", font=word_f, fill=FG, anchor="lm")

    pill_f = font(24, BOLD)
    label = "v1.0  ·  OUT NOW"
    pw = int(d.textlength(label, font=pill_f) + 56 * S)
    ph = 56 * S
    py0 = top + 136 * S
    pill = gradient(pw, ph, [(0, BLUE), (1, CYAN)]).convert("RGBA")
    pill.putalpha(rounded_mask((pw, ph), ph // 2))
    img.alpha_composite(pill, (cx - pw // 2, py0))
    d.text((cx, py0 + ph / 2), label, font=pill_f, fill=(255, 255, 255), anchor="mm")

    # Headline, centred, last line in the brand gradient.
    head = font(84, BOLD)
    y = py0 + 120 * S
    for line in ("Your Soundcore", "headphones,"):
        d.text((cx, y), line, font=head, fill=FG, anchor="ma")
        y += 96 * S
    last = "one click away."
    lw = int(d.textlength(last, font=head)) + 8 * S
    lh = 110 * S
    mask = Image.new("L", (lw, lh), 0)
    ImageDraw.Draw(mask).text((0, 0), last, font=head, fill=255)
    grad = gradient(lw, lh, [(0, CYAN), (1, BRAND)]).convert("RGBA")
    grad.putalpha(mask)
    img.alpha_composite(grad, (cx - lw // 2, y))
    y += 128 * S
    d.text((cx, y), "Soundcore controls in your menu bar", font=font(32, REGULAR), fill=MUTED, anchor="mt")
    d.text((cx, y + 44 * S), "or system tray.", font=font(32, REGULAR), fill=MUTED, anchor="mt")

    # Screenshot, centred, with shadow and glow.
    shot = Image.open(ROOT / "assets" / "screenshots" / "control.png").convert("RGBA")
    sw = 330 * S
    sh = round(shot.height * sw / shot.width)
    shot = shot.resize((sw, sh), Image.LANCZOS)
    sx, sy = cx - sw // 2, y + 110 * S
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        (sx, sy + 30 * S, sx + sw, sy + sh + 30 * S), 40 * S, fill=(0, 0, 0, 170)
    )
    img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(40 * S)))
    glow(img, cx, sy + sh // 2, 280 * S, BLUE, 50)
    img.alpha_composite(shot, (sx, sy))
    d = ImageDraw.Draw(img)

    # Feature chips in two centred rows.
    chip_f = font(26, MEDIUM)
    rows = [["Noise cancelling", "EQ presets", "Battery"], ["40+ models", "Auto updates", "Free"]]
    cy = sy + sh + 56 * S
    gap, chh = 16 * S, 60 * S
    chips = Image.new("RGBA", img.size, (0, 0, 0, 0))  # translucent fills must blend
    cd = ImageDraw.Draw(chips)
    labels = []
    for row in rows:
        widths = [int(d.textlength(t, font=chip_f) + 48 * S) for t in row]
        x = cx - (sum(widths) + gap * (len(row) - 1)) // 2
        for t, cw in zip(row, widths):
            cd.rounded_rectangle((x, cy, x + cw, cy + chh), chh // 2, fill=(255, 255, 255, 18), outline=(61, 123, 255, 140), width=2 * S)
            labels.append((x + cw / 2, cy + chh / 2, t))
            x += cw + gap
        cy += chh + gap
    img.alpha_composite(chips)
    d = ImageDraw.Draw(img)
    for lx, ly, t in labels:
        d.text((lx, ly), t, font=chip_f, fill=FG, anchor="mm")

    # Footer: platforms + URL, centred.
    fy = cy + 36 * S
    d.text((cx, fy), "macOS  ·  Windows  ·  Linux", font=font(28, MEDIUM), fill=MUTED, anchor="mt")
    d.text((cx, fy + 50 * S), "nexauracore.com/echoflow", font=font(38, BOLD), fill=CYAN, anchor="mt")

    out = OUT.with_name("story-v1.png")
    img.convert("RGB").resize((w // S, h // S), Image.LANCZOS).save(out, optimize=True)
    print(f"wrote {out.relative_to(ROOT)} (content ends at y={(fy + 100 * S) // S})")


if __name__ == "__main__":
    main()
    story()
