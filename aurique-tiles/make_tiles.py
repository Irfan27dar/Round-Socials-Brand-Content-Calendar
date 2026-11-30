"""Aurique January 2027 grid tile mock-ups, 1080x1350. Run: uv run --with pillow --with numpy --with arabic-reshaper --with python-bidi python make_tiles.py"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

W, H = 1080, 1350
TEAL, GLOW, GOLD, WHITE = (12, 81, 88), (74, 145, 139), (216, 184, 104), (250, 248, 245)
CC = "/Users/mac/Documents/Uplux Properties/Claude Code/"
FD = CC + "aurique-arabic-reel/fonts/"
LOGO = "/Users/mac/Documents/Projects/round media/Aurique Skincare/AURIQUE_Logo_Pack_v3/PNG/"
STILL = "/Users/mac/Documents/Projects/round media/Aurique Skincare/Footage/Founder videos/"
PORT = CC + "aurique-founder-portraits/edited/"
OUT = "tiles"
os.makedirs(OUT, exist_ok=True)

def F(name, size): return ImageFont.truetype(FD + name, size)
def serif(s): return F("Rosario.ttf", s)
def ital(s): return F("Rosario-Italic.ttf", s)
def sans(s): return F("Montserrat-Medium.ttf", s)

def frame(n):
    im = Image.open(f"frames/{n}.png").convert("RGB")
    return im.rotate(90, expand=True) if im.width > im.height else im
def still(n): return ImageOps.exif_transpose(Image.open(f"{STILL}IMG_{n:04d}.JPG")).convert("RGB")
def portrait(n): return ImageOps.exif_transpose(Image.open(f"{PORT}IMG_{n:04d}_edited.jpg")).convert("RGB")

def cover(im, size, focus=(0.5, 0.5), zoom=1.0):
    w, h = size
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(round(im.width * focus[0] - w / 2), 0), im.width - w)
    y = min(max(round(im.height * focus[1] - h / 2), 0), im.height - h)
    return im.crop((x, y, x + w, y + h))

def grade(im, depth=1.0):
    """Soft cinematic grade: gentle S-curve, teal-leaning shadows, warm highlights, light vignette."""
    a = np.asarray(im).astype(np.float32) / 255
    a = a + depth * 0.10 * (a - 0.5) * (1 - np.abs(a - 0.5) * 2).clip(0, 1) * 2
    lum = a.mean(axis=2, keepdims=True)
    sh, hi = (1 - lum) ** 2, lum ** 2
    a += depth * sh * np.array([-0.020, 0.008, 0.014]) + depth * hi * np.array([0.014, 0.006, -0.012])
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    r = np.hypot((xx / a.shape[1] - .5) * 1.1, (yy / a.shape[0] - .5)) / 0.75
    a *= (1 - depth * 0.16 * (r.clip(0, 1) ** 2.2))[..., None]
    return Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8))

def shade(im, top=0.0, bottom=0.0, color=(6, 40, 44), start=0.45):
    """Vertical colour wash for text legibility."""
    h = im.height
    y = np.linspace(0, 1, h)
    alpha = np.zeros(h)
    if bottom: alpha = np.maximum(alpha, bottom * ((y - start) / (1 - start)).clip(0, 1) ** 1.3)
    if top: alpha = np.maximum(alpha, top * ((1 - start - y) / (1 - start)).clip(0, 1) ** 1.3)
    ov = Image.new("RGB", im.size, color)
    mask = Image.fromarray((np.repeat(alpha[:, None], im.width, 1) * 255).astype(np.uint8))
    return Image.composite(ov, im, mask)

def tracked(d, xy, text, font, fill, track=0.0, anchor="l"):
    widths = [d.textlength(c, font=font) for c in text]
    total = sum(widths) + track * (len(text) - 1)
    x, y = xy
    if anchor == "m": x -= total / 2
    if anchor == "r": x -= total
    for c, w in zip(text, widths):
        d.text((x, y), c, font=font, fill=fill); x += w + track
    return total

def wrap(d, text, font, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            t = (cur + " " + word).strip()
            if d.textlength(t, font=font) <= maxw or not cur: cur = t
            else: lines.append(cur); cur = word
        lines.append(cur)
    return lines

def block(d, xy, text, font, fill, maxw, lead=1.12, anchor="l", bottom=False):
    lines = wrap(d, text, font, maxw)
    lh = font.size * lead
    x, y = xy
    if bottom: y -= lh * len(lines)
    for i, ln in enumerate(lines):
        w = d.textlength(ln, font=font)
        d.text((x - (w / 2 if anchor == "m" else w if anchor == "r" else 0), y + i * lh), ln, font=font, fill=fill)
    return y, y + lh * len(lines)

def logo(im, name, width, center, top):
    lg = Image.open(LOGO + name).convert("RGBA")
    lg = lg.resize((width, round(lg.height * width / lg.width)), Image.LANCZOS)
    im.paste(lg, (round(center - width / 2), top), lg)

def arch(im, size):
    w, h = size
    m = Image.new("L", (w * 2, h * 2), 0)
    dm = ImageDraw.Draw(m)
    dm.pieslice((0, 0, w * 2, w * 2), 180, 360, fill=255); dm.rectangle((0, w, w * 2, h * 2), fill=255)
    return im, m.resize((w, h), Image.LANCZOS)

def paste_arch(base, photo, box, focus=(0.5, 0.5), zoom=1.0, ring=None):
    x, y, w, h = box
    ph = grade(cover(photo, (w, h), focus, zoom), 0.6)
    _, m = arch(ph, (w, h))
    if ring:
        rg = Image.new("RGB", (w + 16, h + 16), ring); _, rm = arch(rg, (w + 16, h + 16))
        inner = Image.new("L", (w + 16, h + 16), 0); inner.paste(m, (8, 8))
        from PIL import ImageChops
        rm2 = ImageChops.subtract(rm, ImageChops.subtract(inner, Image.new("L", inner.size, 0)))
        base.paste(rg, (x - 8, y - 8), rm)
    base.paste(ph, (x, y), m)

def play(d, cx, cy, r=34):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=WHITE, width=3)
    d.polygon([(cx - r * .3, cy - r * .45), (cx - r * .3, cy + r * .45), (cx + r * .5, cy)], fill=WHITE)

def reel(n, photo, headline, label, focus=(0.5, 0.5), zoom=1.0, font=None, depth=1.0, maxw=820, arabic=False):
    im = shade(grade(cover(photo, (W, H), focus, zoom), depth), top=0.42, bottom=0.86, start=0.42)
    d = ImageDraw.Draw(im)
    logo(im, "AURIQUE-wordmark-white.png", 230, W / 2, 78)
    f = font or ital(86)
    if arabic:
        import arabic_reshaper
        from bidi.algorithm import get_display
        f = ImageFont.truetype(FD + "NotoKufiArabic-Medium.ttf", 70)
        txt = get_display(arabic_reshaper.reshape(headline))
        d.text((W - 84, H - 236), txt, font=f, fill=WHITE, anchor="rs")
        d.line((W - 84 - 96, H - 372, W - 84, H - 372), fill=GOLD, width=4)
        tracked(d, (W - 84, H - 172), label.upper(), sans(24), GOLD, 5, anchor="r")
        play(d, 118, H - 160); im.save(f"{OUT}/{n:02d}.jpg", quality=92); return
    else:
        y0, _ = block(d, (84, H - 196), headline, f, WHITE, maxw, bottom=True)
        d.line((84, y0 - 30, 180, y0 - 30), fill=GOLD, width=4)
        tracked(d, (84, H - 172), label.upper(), sans(24), GOLD, 5)
    play(d, W - 118, H - 160)
    im.save(f"{OUT}/{n:02d}.jpg", quality=92)

def save(im, n): im.save(f"{OUT}/{n:02d}.jpg", quality=92)

def carousel(n, bg, headline, label, photo=None, focus=(0.5, 0.5), zoom=1.0, extra=None):
    dark = bg == TEAL
    fg, sub = (WHITE, GOLD) if dark else (TEAL, (160, 128, 52))
    im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
    logo(im, "AURIQUE-icon-gold.png", 74, 84 + 37, 78)
    tracked(d, (W - 84, 100), label.upper(), sans(24), sub, 5, anchor="r")
    _, yb = block(d, (84, 236), headline, serif(118), fg, 900, lead=1.04)
    d.line((84, yb + 34, 204, yb + 34), fill=GOLD, width=4)
    if photo is not None: paste_arch(im, photo, (W - 84 - 430, H - 84 - 600, 430, 600), focus, zoom)
    if extra: extra(im, d, yb)
    tracked(d, (84, H - 128), "SWIPE", sans(26), fg, 7)
    d.line((218, H - 112, 300, H - 112), fill=fg, width=3); d.polygon([(300, H - 122), (300, H - 102), (318, H - 112)], fill=fg)
    for i in range(5):
        d.ellipse((84 + i * 26, H - 78, 96 + i * 26, H - 66), fill=(GOLD if i == 0 else (fg if dark else (198, 206, 204))))
    save(im, n)

# ---------- 1 Static: New year hero
im = shade(grade(cover(frame(3992), (W, H), (0.5, 0.62), 1.02), 1.1), top=0.80, bottom=0.55, start=0.5)
d = ImageDraw.Draw(im)
tracked(d, (W / 2, 150), "DECEMBER", sans(26), GOLD, 12, anchor="m")
block(d, (W / 2, 204), "Winter skin\nstarts here.", serif(84), WHITE, 940, anchor="m")
logo(im, "AURIQUE-wordmark-white.png", 250, W / 2, H - 150)
save(im, 1)

# ---------- 2 Reel: texture
reel(2, frame(6435), "Creamy on contact.", "Hydra Glow, up close", focus=(0.42, 0.5), zoom=1.25)

# ---------- 3 Carousel: two steps
carousel(3, WHITE, "Two steps.\nThat's it.", "The routine", still(74), focus=(0.5, 0.55), zoom=1.0)

# ---------- 4 Reel: founder
reel(4, portrait(87), "Why we only made two creams", "From our founder", focus=(0.5, 0.36), zoom=1.05, depth=0.7)

# ---------- 5 Static: ingredient
im = Image.new("RGB", (W, H), TEAL)
ph = grade(cover(frame(6421), (W, 800), (0.55, 0.42), 1.1), 0.7); im.paste(ph, (0, 0))
d = ImageDraw.Draw(im)
logo(im, "AURIQUE-wordmark-teal.png", 210, W / 2, 70)
tracked(d, (84, 868), "INSIDE HYDRA GLOW", sans(24), GOLD, 6)
d.text((84, 912), "Niacinamide", font=serif(128), fill=WHITE)
block(d, (84, 1090), "Helps skin look even and feel calm. One of four actives in the jar.", ital(44), (214, 232, 229), 900, lead=1.25)
d.line((84, 1262, 204, 1262), fill=GOLD, width=4)
save(im, 5)

# ---------- 6 Reel: creator morning
reel(6, frame(6451), "My 2-step morning in Dubai", "Creator routine", focus=(0.5, 0.3), zoom=1.0)

# ---------- 7 Carousel: AC
carousel(7, TEAL, "Your AC is\ndrying your\nskin", "Skin school", frame(6441), focus=(0.55, 0.5), zoom=1.15)

# ---------- 8 Reel: claim demo
reel(8, frame(6459), "Does it sit under makeup?", "We tested it", focus=(0.5, 0.3))

# ---------- 9 Static: review
im = Image.new("RGB", (W, H), TEAL); d = ImageDraw.Draw(im)
d.text((84, 60), "“", font=serif(360), fill=GOLD)
block(d, (84, 400), "Your customer's words go here, exactly as they wrote them.", ital(76), WHITE, 880, lead=1.2)
for i in range(5):
    cx, cy = 104 + i * 54, 850
    pts = [(cx + 20 * np.cos(np.pi / 2 + k * np.pi / 5) * (1 if k % 2 == 0 else 0.42), cy - 20 * np.sin(np.pi / 2 + k * np.pi / 5) * (1 if k % 2 == 0 else 0.42)) for k in range(10)]
    d.polygon(pts, fill=GOLD)
tracked(d, (84, 906), "VERIFIED CUSTOMER", sans(22), (190, 214, 210), 4)
paste_arch(im, frame(6418), (W - 84 - 300, H - 84 - 400, 300, 400), (0.5, 0.52), 1.5)
logo(im, "AURIQUE-wordmark-white.png", 210, 84 + 105, H - 140)
save(im, 9)

# ---------- 10 Reel: night routine
reel(10, frame(3999), "Night is when skin does the work", "The last step of the day", focus=(0.42, 0.9), zoom=1.25, depth=1.3)

# ---------- 11 Carousel: ingredients
carousel(11, WHITE, "What's inside\nHydra Glow", "Four actives", frame(6440), focus=(0.5, 0.5), zoom=1.2)

# ---------- 12 Reel: Arabic creator
reel(12, frame(4013), "روتيني المسائي بخطوتين", "Evening routine", focus=(0.6, 0.62), zoom=1.12, arabic=True)

# ---------- 13 Static: Rejuvenate+
im = Image.new("RGB", (W, H), (9, 58, 63)); d = ImageDraw.Draw(im)
paste_arch(im, still(77), (W // 2 - 300, 150, 600, 760), (0.5, 0.56), 1.0)
tracked(d, (W / 2, 968), "REJUVENATE+  NIGHT CREAM", sans(26), GOLD, 7, anchor="m")
block(d, (W / 2, 1020), "While you sleep.", serif(112), WHITE, 940, anchor="m")
logo(im, "AURIQUE-icon-gold.png", 64, W / 2, 1218)
save(im, 13)

# ---------- 14 Reel: diary
reel(14, frame(6468), "14 days. Two creams.", "Her skin, no filter", focus=(0.5, 0.36), zoom=1.05, depth=0.8)

# ---------- 15 Static: lifestyle
im = shade(grade(cover(frame(6505), (W, H), (0.5, 0.4)), 1.1), bottom=0.7, start=0.55, color=(8, 32, 26))
d = ImageDraw.Draw(im)
block(d, (W / 2, H - 250), "Effortlessly unique.", ital(74), WHITE, 940, anchor="m")
logo(im, "AURIQUE-wordmark-white.png", 220, W / 2, H - 130)
save(im, 15)

# ---------- 16 Carousel: myths
def myths(im, d, yb):
    for i, t in enumerate(["Oily skin needs no moisturiser", "More product, better result", "SPF is only for the beach"]):
        y = yb + 130 + i * 150
        d.text((84, y - 18), f"0{i + 1}", font=serif(78), fill=GOLD)
        d.text((210, y), t, font=ital(54), fill=(214, 232, 229))
        d.line((210, y + 96, W - 84, y + 96), fill=(40, 110, 116), width=2)
carousel(16, TEAL, "3 myths,\n3 facts", "Skin school", extra=myths)

# ---------- 17 Reel: tip
reel(17, frame(6436), "You're using too much", "One tip", focus=(0.45, 0.5), zoom=1.2)

# ---------- 18 Static: press
im = Image.new("RGB", (W, H), WHITE); d = ImageDraw.Draw(im)
logo(im, "AURIQUE-wordmark-teal.png", 220, W / 2, 80)
tracked(d, (W / 2, 250), "AS SEEN IN", sans(28), (160, 128, 52), 10, anchor="m")
block(d, (W / 2, 306), "Emirates Woman", serif(118), TEAL, 980, anchor="m")
d.line((W / 2 - 60, 470, W / 2 + 60, 470), fill=GOLD, width=4)
paste_arch(im, frame(6422), (W // 2 - 250, 540, 500, 680), (0.5, 0.42), 1.25)
tracked(d, (W / 2, 1262), "TITLE AND DATE TO BE CONFIRMED", sans(20), (130, 150, 150), 4, anchor="m")
save(im, 18)

# ---------- 19 Reel: unboxing
reel(19, frame(6417), "That first scoop.", "Sound on", focus=(0.5, 0.42))

# ---------- 20 Carousel: Ramadan
def year(im, d, yb):
    d.text((84, yb + 80), "2027", font=serif(170), fill=GOLD)

def moon(im, d, yb):
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    dm.ellipse((84, yb + 110, 84 + 230, yb + 340), fill=255); dm.ellipse((84 + 62, yb + 86, 84 + 292, yb + 316), fill=0)
    im.paste(Image.new("RGB", (W, H), GOLD), (0, 0), m.filter(ImageFilter.GaussianBlur(0.8)))
carousel(20, TEAL, "New year,\nsame two\nsteps", "The plan", frame(3984), focus=(0.5, 0.42), zoom=1.1, extra=year)

# ---------- contact sheet in Instagram grid order (newest first)
tw, th = 360, 450
order = list(range(20, 0, -1))
S = Image.new("RGB", (3 * tw + 8, 7 * th + 24), (255, 255, 255))
for k, n in enumerate(order):
    t = Image.open(f"{OUT}/{n:02d}.jpg").resize((tw, th), Image.LANCZOS)
    S.paste(t, ((k % 3) * (tw + 4), (k // 3) * (th + 4)))
S.save("grid_preview.jpg", quality=88)
print("done")
