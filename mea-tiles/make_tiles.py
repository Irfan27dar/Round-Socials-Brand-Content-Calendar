"""mea Beauty Lounge January 2027 grid tile mock-ups, 1080x1350.
Run: uv run --with pillow --with numpy python make_tiles.py
House style (from the account): sage + white, small logo top-centre on designed posts, serif caps mixed with
script on covers, small white centred lower-case text on reels with no logo."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

W, H = 1080, 1350
SAGE, DEEP, CREAM, BLUSH, WHITE = (111, 135, 128), (47, 58, 55), (243, 239, 234), (214, 170, 152), (255, 255, 255)
SUP = "/System/Library/Fonts/Supplemental/"
ROOT = "/Users/mac/Documents/Projects/round media/Mea beauty/"
PICS = ROOT + "Footage/The Signature Blond/ALL CLIPS/Pictures/"
OUT = "tiles"
os.makedirs(OUT, exist_ok=True)

def didot(s): return ImageFont.truetype(SUP + "Didot.ttc", s, index=0)
def script(s): return ImageFont.truetype(SUP + "SnellRoundhand.ttc", s, index=1)
def futura(s): return ImageFont.truetype(SUP + "Futura.ttc", s, index=0)

def still(n): return ImageOps.exif_transpose(Image.open(f"{PICS}1Z8A{n}.jpeg")).convert("RGB")
def frame(n): return Image.open(f"frames/{n}.png").convert("RGB")

def cover(im, size, focus=(0.5, 0.5), zoom=1.0):
    w, h = size
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(round(im.width * focus[0] - w / 2), 0), im.width - w)
    y = min(max(round(im.height * focus[1] - h / 2), 0), im.height - h)
    return im.crop((x, y, x + w, y + h))

def grade(im, depth=1.0):
    """Natural warm grade, soft contrast, light vignette (the salon interior does most of the work)."""
    a = np.asarray(im).astype(np.float32) / 255
    a = a + depth * 0.06 * (a - 0.5) * (1 - np.abs(a - 0.5) * 2).clip(0, 1) * 2
    lum = a.mean(axis=2, keepdims=True)
    a += depth * (lum ** 2) * np.array([0.010, 0.004, -0.010]) + depth * ((1 - lum) ** 2) * np.array([0.006, 0.004, 0.000])
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    r = np.hypot((xx / a.shape[1] - .5) * 1.1, (yy / a.shape[0] - .5)) / 0.75
    a *= (1 - depth * 0.12 * (r.clip(0, 1) ** 2.2))[..., None]
    return Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8))

def wash(im, color, alpha): return Image.blend(im, Image.new("RGB", im.size, color), alpha)

def shade(im, top=0.0, bottom=0.0, color=(24, 30, 28), start=0.45):
    h = im.height; y = np.linspace(0, 1, h); alpha = np.zeros(h)
    if bottom: alpha = np.maximum(alpha, bottom * ((y - start) / (1 - start)).clip(0, 1) ** 1.3)
    if top: alpha = np.maximum(alpha, top * ((1 - start - y) / (1 - start)).clip(0, 1) ** 1.3)
    mask = Image.fromarray((np.repeat(alpha[:, None], im.width, 1) * 255).astype(np.uint8))
    return Image.composite(Image.new("RGB", im.size, color), im, mask)

def tracked(d, xy, text, font, fill, track=0.0, anchor="l"):
    widths = [d.textlength(c, font=font) for c in text]
    total = sum(widths) + track * (len(text) - 1)
    x, y = xy
    if anchor == "m": x -= total / 2
    if anchor == "r": x -= total
    for c, w in zip(text, widths):
        d.text((x, y), c, font=font, fill=fill); x += w + track
    return total

def caps(d, cx, y, lines, size, fill, track=6, lead=1.22):
    f = didot(size)
    for i, ln in enumerate(lines):
        tracked(d, (cx, y + i * size * lead), ln.upper(), f, fill, track, anchor="m")
    return y + len(lines) * size * lead

def scr(d, cx, y, text, size, fill):
    d.text((cx, y), text, font=script(size), fill=fill, anchor="ma")
    return y + size * 1.15

def logo(im, cx, top, width, col=WHITE):
    lg = Image.open(ROOT + "mea-beauty-saloon-logo.png").convert("RGBA")
    bb = lg.getbbox(); lg = lg.crop(bb)
    lg = lg.resize((width, round(lg.height * width / lg.width)), Image.LANCZOS)
    im.paste(Image.new("RGB", lg.size, col), (round(cx - width / 2), top), lg.split()[3])

def pill(im, cx, y, text, fill=SAGE, ink=WHITE, size=26):
    d = ImageDraw.Draw(im); f = futura(size)
    w = sum(d.textlength(c, font=f) for c in text) + 3 * (len(text) - 1) + 72; h = size + 38
    d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + h), h / 2, fill=fill)
    tracked(d, (cx, y + 17), text, f, ink, 3, anchor="m")

def play(d, cx, cy, r=30, col=WHITE):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=3)
    d.polygon([(cx - r * .3, cy - r * .45), (cx - r * .3, cy + r * .45), (cx + r * .5, cy)], fill=col)

def swipe(d, cx, y, col):
    w = tracked(d, (cx - 30, y), "swipe", futura(26), col, 4, anchor="m")
    d.line((cx - 30 + w / 2 + 16, y + 17, cx - 30 + w / 2 + 76, y + 17), fill=col, width=3)
    x = cx - 30 + w / 2 + 76
    d.polygon([(x, y + 9), (x, y + 25), (x + 14, y + 17)], fill=col)

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = word
    lines.append(cur); return lines

def reel_text(im, text, cy, size=46, maxw=780):
    """Small white centred text with a soft shadow, as on the account's reels."""
    f = futura(size); d0 = ImageDraw.Draw(im); lines = wrap(d0, text, f, maxw); lh = size * 1.32
    y0 = cy - lh * len(lines) / 2
    sh = Image.new("L", im.size, 0); ds = ImageDraw.Draw(sh)
    for i, ln in enumerate(lines): ds.text((W / 2, y0 + i * lh), ln, font=f, fill=150, anchor="ma")
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    im.paste(Image.new("RGB", im.size, (20, 24, 22)), (0, 0), sh)
    d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines): d.text((W / 2, y0 + i * lh), ln, font=f, fill=WHITE, anchor="ma")

def reel(n, photo, text, focus=(0.5, 0.5), zoom=1.0, cy=0.64, depth=1.0, dim=0.10):
    im = wash(grade(cover(photo, (W, H), focus, zoom), depth), (30, 30, 28), dim)
    reel_text(im, text, H * cy)
    play(ImageDraw.Draw(im), W - 96, 96)
    im.save(f"{OUT}/{n:02d}.jpg", quality=92)

def save(im, n): im.save(f"{OUT}/{n:02d}.jpg", quality=92)

# 1 Static: new year
im = shade(wash(grade(cover(frame("sb190"), (W, H), (0.62, 0.45), 1.0)), (30, 34, 30), 0.22), top=0.5, bottom=0.75, start=0.4)
d = ImageDraw.Draw(im); logo(im, W / 2, 84, 190)
y = caps(d, W / 2, 930, ["Your festive appointment"], 50, WHITE, 7)
scr(d, W / 2, y - 6, "is calling", 160, WHITE)
save(im, 1)

# 2 Reel: humour skit
reel(2, frame("sb202"), "POV: you booked your festive blow-dry before the group chat made any plans", focus=(0.5, 0.42), cy=0.17, dim=0.16)

# 3 Carousel: January reset edit
im = Image.new("RGB", (W, H), CREAM); im.paste(grade(cover(frame("hl834"), (W, 800), (0.5, 0.5))), (0, 0))
d = ImageDraw.Draw(im); logo(im, W / 2, 70, 170)
y = caps(d, W / 2, 866, ["The Party Season"], 58, DEEP, 8)
y = scr(d, W / 2, y - 14, "Edit", 190, SAGE)
swipe(d, W / 2, 1262, DEEP)
save(im, 3)

# 4 Reel: transformation
reel(4, still(3793), "wait for it", focus=(0.5, 0.4), cy=0.80)

# 5 Static: nails (no nail imagery yet - typographic)
im = Image.new("RGB", (W, H), BLUSH); d = ImageDraw.Draw(im); logo(im, W / 2, 84, 190, DEEP)
y = caps(d, W / 2, 470, ["Quiet luxury,"], 78, DEEP, 8)
y = scr(d, W / 2, y - 4, "ten times over", 170, WHITE)
d.line((W / 2 - 50, y + 60, W / 2 + 50, y + 60), fill=DEEP, width=2)
pill(im, W / 2, y + 110, "festive nails at mea", DEEP, WHITE)
save(im, 5)

# 6 Reel: creator collab
reel(6, frame("sb300"), "come with me to mea", focus=(0.45, 0.4), cy=0.24, dim=0.14)

# 7 Carousel: things we wouldn't do
im = shade(wash(grade(cover(frame("sb252"), (W, H), (0.5, 0.4))), (30, 34, 30), 0.56), bottom=0.6, start=0.3)
d = ImageDraw.Draw(im); logo(im, W / 2, 84, 190)
y = caps(d, W / 2, 500, ["Things we", "wouldn't do", "to our own hair"], 76, WHITE, 6, lead=1.26)
y = scr(d, W / 2, y - 4, "as professionals", 132, WHITE)
tracked(d, (W / 2, y + 40), "PART TWO", futura(26), WHITE, 8, anchor="m")
swipe(d, W / 2, 1262, WHITE)
save(im, 7)

# 8 Reel: "I'm a nail artist but I'm also a.." (typographic, no nail footage yet)
im = Image.new("RGB", (W, H), SAGE); d = ImageDraw.Draw(im)
reel_text(im, "I'm a nail artist but I'm also a..", H * 0.47, size=50)
d = ImageDraw.Draw(im)
for txt, (x, y) in [("therapist", (250, 300)), ("hype woman", (800, 380)), ("snack dealer", (270, 880)), ("coffee addict", (790, 960)),
                    ("confidence booster", (540, 1110)), ("secret keeper", (560, 210))]:
    d.text((x, y), txt, font=futura(34), fill=(226, 234, 231), anchor="ma")
play(d, W - 96, 96)
save(im, 8)

# 9 Static: voices of mea
im = wash(grade(cover(still(3776), (W, H), (0.5, 0.78), 1.0)), (30, 34, 30), 0.10)
card = Image.new("RGB", (860, 520), SAGE); m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 859, 519), 28, fill=238)
im.paste(card, (110, 740), m); d = ImageDraw.Draw(im)
scr(d, W / 2, 770, "voices of mea", 92, WHITE)
f = didot(44)
for i, ln in enumerate(wrap(d, "“Your client's words go here, exactly as they wrote them.”", f, 720)):
    d.text((W / 2, 920 + i * 62), ln, font=f, fill=WHITE, anchor="ma")
tracked(d, (W / 2, 1176), "CLIENT NAME, WITH PERMISSION", futura(22), (226, 234, 231), 5, anchor="m")
logo(im, W / 2, 84, 190)
save(im, 9)

# 10 Reel: facial, word-by-word (typographic, no facial footage yet)
im = Image.new("RGB", (W, H), DEEP); d = ImageDraw.Draw(im)
for i, wd in enumerate(["how", "a", "mea", "facial", "feels"]):
    d.text((W / 2, 400 + i * 104), wd, font=futura(72), fill=WHITE if i < 4 else BLUSH, anchor="ma")
play(d, W - 96, 96)
save(im, 10)

# 11 Carousel: meet your colourist
im = shade(wash(grade(cover(frame("sb309"), (W, H), (0.5, 0.3))), (30, 34, 30), 0.12), bottom=0.85, start=0.45)
d = ImageDraw.Draw(im); logo(im, W / 2, 84, 190)
y = caps(d, W / 2, 940, ["Meet your"], 62, WHITE, 9)
y = scr(d, W / 2, y - 14, "colourist", 168, WHITE)
swipe(d, W / 2, 1262, WHITE)
save(im, 11)

# 12 Reel: stylist collab
reel(12, still(3800), "guess the before", focus=(0.5, 0.42), cy=0.82)

# 13 Static: lashes / brows (typographic)
im = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(im); logo(im, W / 2, 84, 190, SAGE)
y = caps(d, W / 2, 430, ["Low maintenance"], 70, DEEP, 7)
y = scr(d, W / 2, y - 2, "to look", 150, SAGE)
y = caps(d, W / 2, y + 26, ["High maintenance"], 70, DEEP, 7)
pill(im, W / 2, y + 70, "lash lift + brow lamination")
save(im, 13)

# 14 Reel: stunt
reel(14, frame("sb193"), "check under your chair", focus=(0.5, 0.6), zoom=1.05, cy=0.52, dim=0.24)

# 15 Static: Sundays at mea
im = shade(wash(grade(cover(still(3768), (W, H), (0.55, 0.45))), (52, 44, 36), 0.12), bottom=0.92, start=0.38, color=(46, 38, 30))
d = ImageDraw.Draw(im); logo(im, W / 2, 84, 190)
y = scr(d, W / 2, 960, "Sundays", 190, WHITE)
caps(d, W / 2, y + 6, ["at mea"], 54, WHITE, 12)
save(im, 15)

# 16 Carousel: keep your blonde, blonde
im = shade(wash(grade(cover(still(3783), (W, H), (0.5, 0.5))), (40, 34, 26), 0.26), bottom=0.5, top=0.4, start=0.35)
d = ImageDraw.Draw(im); logo(im, W / 2, 84, 190)
y = caps(d, W / 2, 520, ["Keep your", "blonde,"], 96, WHITE, 8, lead=1.2)
y = scr(d, W / 2, y - 8, "blonde", 220, WHITE)
swipe(d, W / 2, 1262, WHITE)
save(im, 16)

# 17 Reel: invitation
reel(17, frame("sb192"), "you're invited", focus=(0.5, 0.45), cy=0.80)

# 18 Static: home service (typographic)
im = Image.new("RGB", (W, H), SAGE); d = ImageDraw.Draw(im); logo(im, W / 2, 84, 190)
y = caps(d, W / 2, 500, ["mea,"], 150, WHITE, 14)
y = scr(d, W / 2, y - 10, "at yours", 190, CREAM)
d.line((W / 2 - 50, y + 56, W / 2 + 50, y + 56), fill=WHITE, width=2)
pill(im, W / 2, y + 104, "home service · jumeirah golf estates", WHITE, DEEP)
save(im, 18)

# 19 Reel: the reset
reel(19, frame("sb279"), "the reset", focus=(0.5, 0.5), cy=0.86)

# 20 Carousel: pick your mood board
im = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(im); logo(im, W / 2, 70, 170, SAGE)
gw, gh, gx, gy, gap = 300, 380, 232, 170, 16
for k, (n, fc) in enumerate([(3794, (0.5, 0.4)), (3777, (0.5, 0.35)), (3801, (0.5, 0.4)), (3780, (0.5, 0.5))]):
    ph = grade(cover(still(n), (gw, gh), fc))
    m = Image.new("L", (gw, gh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, gw - 1, gh - 1), 14, fill=255)
    im.paste(ph, (gx + (k % 2) * (gw + gap), gy + (k // 2) * (gh + gap)), m)
y = caps(d, W / 2, 986, ["Pick your"], 64, DEEP, 10)
scr(d, W / 2, y - 14, "mood board", 150, SAGE)
swipe(d, W / 2, 1272, DEEP)
save(im, 20)

tw, th = 360, 450
S = Image.new("RGB", (3 * tw + 8, 7 * th + 24), (255, 255, 255))
for k, n in enumerate(range(20, 0, -1)):
    S.paste(Image.open(f"{OUT}/{n:02d}.jpg").resize((tw, th), Image.LANCZOS), ((k % 3) * (tw + 4), (k // 3) * (th + 4)))
S.save("grid_preview.jpg", quality=88)
print("done")
