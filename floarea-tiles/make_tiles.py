"""Floarea January 2027 grid tile mock-ups for both accounts, 1080x1350.
Run: uv run --with pillow --with numpy python make_tiles.py
Client rules applied: flowers and decor lead, short emotional lines in small white serif, rich natural colour,
no foam or empty stands in frame."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

W, H = 1080, 1350
INK, WHITE, BLUSH, ROSE, WINE, CREAM = (26, 22, 22), (255, 255, 255), (244, 226, 220), (201, 112, 118), (104, 22, 36), (247, 242, 236)
SUP = "/System/Library/Fonts/Supplemental/"
R = "/Users/mac/Documents/Projects/round media/Floarea/"

def didot(s, italic=False): return ImageFont.truetype(SUP + "Didot.ttc", s, index=1 if italic else 0)
def futura(s): return ImageFont.truetype(SUP + "Futura.ttc", s, index=0)

def frame(n):
    im = Image.open(f"frames/{n}.png").convert("RGB")
    return im.rotate(90, expand=True) if im.width > im.height else im
def product(n): return Image.open(f"{R}Edit/Thumbnails v2/Final upscaled/Floarea Product {n} thumbnail.jpg").convert("RGB")

_o = Image.open("outro.png").convert("L").crop((230, 790, 850, 930))
LOGO = Image.fromarray((255 - np.asarray(_o)).astype(np.uint8))

def logo(im, cx, top, width, col=WHITE):
    m = LOGO.resize((width, round(LOGO.height * width / LOGO.width)), Image.LANCZOS)
    im.paste(Image.new("RGB", m.size, col), (round(cx - width / 2), top), m)

def cover(im, size, focus=(0.5, 0.5), zoom=1.0):
    w, h = size
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(round(im.width * focus[0] - w / 2), 0), im.width - w)
    y = min(max(round(im.height * focus[1] - h / 2), 0), im.height - h)
    return im.crop((x, y, x + w, y + h))

def grade(im, depth=1.0):
    """Rich but natural: gentle contrast, a touch more saturation, soft vignette."""
    a = np.asarray(im).astype(np.float32) / 255
    a = a + depth * 0.08 * (a - 0.5) * (1 - np.abs(a - 0.5) * 2).clip(0, 1) * 2
    lum = a.mean(axis=2, keepdims=True)
    a = lum + (a - lum) * (1 + 0.08 * depth)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    r = np.hypot((xx / a.shape[1] - .5) * 1.1, (yy / a.shape[0] - .5)) / 0.75
    a *= (1 - depth * 0.14 * (r.clip(0, 1) ** 2.2))[..., None]
    return Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8))

def wash(im, color, alpha): return Image.blend(im, Image.new("RGB", im.size, color), alpha)

def shade(im, top=0.0, bottom=0.0, color=(22, 14, 14), start=0.45):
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

def wrap(d, text, font, maxw):
    out = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            t = (cur + " " + word).strip()
            if d.textlength(t, font=font) <= maxw or not cur: cur = t
            else: out.append(cur); cur = word
        out.append(cur)
    return out

def lines(d, cx, y, text, font, fill, maxw=880, lead=1.2, anchor="m", bottom=False):
    ls = wrap(d, text, font, maxw); lh = font.size * lead
    if bottom: y -= lh * len(ls)
    for i, ln in enumerate(ls):
        d.text((cx, y + i * lh), ln, font=font, fill=fill, anchor={"m": "ma", "l": "la", "r": "ra"}[anchor])
    return y, y + lh * len(ls)

def soft_text(im, text, cy, size=54, maxw=820, italic=True):
    """Small white serif, centred, with a soft shadow - the client's preferred on-screen text."""
    f = didot(size, italic); d0 = ImageDraw.Draw(im); ls = wrap(d0, text, f, maxw); lh = size * 1.3
    y0 = cy - lh * len(ls) / 2
    sh = Image.new("L", im.size, 0); ds = ImageDraw.Draw(sh)
    for i, ln in enumerate(ls): ds.text((W / 2, y0 + i * lh), ln, font=f, fill=235, anchor="ma", stroke_width=6, stroke_fill=235)
    im.paste(Image.new("RGB", im.size, (18, 10, 10)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
    d = ImageDraw.Draw(im)
    for i, ln in enumerate(ls): d.text((W / 2, y0 + i * lh), ln, font=f, fill=WHITE, anchor="ma")

def play(d, cx, cy, r=30, col=WHITE):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=3)
    d.polygon([(cx - r * .3, cy - r * .45), (cx - r * .3, cy + r * .45), (cx + r * .5, cy)], fill=col)

def swipe(d, cx, y, col):
    w = tracked(d, (cx - 30, y), "SWIPE", futura(24), col, 7, anchor="m")
    x = cx - 30 + w / 2 + 18
    d.line((x, y + 15, x + 60, y + 15), fill=col, width=3); d.polygon([(x + 60, y + 7), (x + 60, y + 23), (x + 74, y + 15)], fill=col)

class Set:
    def __init__(self, out): self.out = out; os.makedirs(out, exist_ok=True)
    def save(self, im, n): im.save(f"{self.out}/{n:02d}.jpg", quality=92)

    def reel(self, n, photo, text, focus=(0.5, 0.5), zoom=1.0, cy=0.8, dim=0.08, size=54, collab=False):
        im = shade(wash(grade(cover(photo, (W, H), focus, zoom)), (20, 12, 12), dim), top=0.35, bottom=0.5, start=0.5)
        soft_text(im, text, H * cy, size)
        d = ImageDraw.Draw(im); play(d, W - 96, 96)
        if collab: tracked(d, (84, 82), "COLLAB WITH @FLOAREAUAE", futura(22), WHITE, 4)
        self.save(im, n)

    def reel_type(self, n, text, sub, bg=INK, fg=WHITE):
        im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
        _, yb = lines(d, W / 2, 500, text, didot(84, True), fg, 860, lead=1.18)
        d.line((W / 2 - 50, yb + 40, W / 2 + 50, yb + 40), fill=ROSE, width=3)
        tracked(d, (W / 2, yb + 76), sub.upper(), futura(24), fg, 6, anchor="m")
        play(d, W - 96, 96, col=fg); self.save(im, n)

    def static_photo(self, n, photo, head, sub=None, focus=(0.5, 0.5), zoom=1.0, top=False, dim=0.06, size=78):
        im = shade(wash(grade(cover(photo, (W, H), focus, zoom)), (20, 12, 12), dim), top=0.72 if top else 0.3, bottom=0.45 if top else 0.82, start=0.5)
        d = ImageDraw.Draw(im)
        if top:
            logo(im, W / 2, H - 150, 250)
            _, yb = lines(d, W / 2, 130, head, didot(size, True), WHITE, 900)
            if sub: tracked(d, (W / 2, yb + 20), sub.upper(), futura(24), WHITE, 6, anchor="m")
        else:
            logo(im, W / 2, 84, 250)
            y0 = H - 150 - (52 if sub else 0)
            y0, _ = lines(d, W / 2, y0, head, didot(size, True), WHITE, 900, bottom=True)
            if sub: tracked(d, (W / 2, H - 168), sub.upper(), futura(24), WHITE, 6, anchor="m")
        self.save(im, n)

    def static_type(self, n, head, sub, bg, fg, accent=ROSE, note=None):
        im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im); logo(im, W / 2, 96, 260, fg)
        _, yb = lines(d, W / 2, 470, head, didot(86, True), fg, 880, lead=1.18)
        d.line((W / 2 - 50, yb + 44, W / 2 + 50, yb + 44), fill=accent, width=3)
        lines(d, W / 2, yb + 84, sub.upper(), futura(26), fg, 820, lead=1.6)
        if note: tracked(d, (W / 2, H - 120), note.upper(), futura(20), accent, 4, anchor="m")
        self.save(im, n)

    def carousel(self, n, photo, head, label, focus=(0.5, 0.5), zoom=1.0, bg=CREAM, fg=INK):
        im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
        if photo is not None:
            ph = grade(cover(photo, (W - 168, 760), focus, zoom))
            m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, ph.width - 1, ph.height - 1), 10, fill=255)
            im.paste(ph, (84, 84), m); y = 892
        else:
            logo(im, W / 2, 110, 260, fg); y = 470
        tracked(d, (W / 2, y), label.upper(), futura(24), ROSE if bg != WINE else BLUSH, 7, anchor="m")
        lines(d, W / 2, y + 52, head, didot(80 if photo is not None else 96, True), fg, 900, lead=1.14)
        swipe(d, W / 2, H - 108, fg); self.save(im, n)

    def proof(self, n, photo, focus=(0.5, 0.5)):
        im = wash(grade(cover(photo, (W, H), focus)), (20, 12, 12), 0.10)
        card = Image.new("RGB", (860, 560), WHITE); m = Image.new("L", card.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, 859, 559), 18, fill=240); im.paste(card, (110, 395), m)
        d = ImageDraw.Draw(im)
        d.text((W / 2, 400), "“", font=didot(200), fill=ROSE, anchor="ma")
        lines(d, W / 2, 580, "Your client's message goes here, exactly as they sent it.", didot(52, True), INK, 720, lead=1.28)
        tracked(d, (W / 2, 880), "CLIENT NAME, WITH PERMISSION", futura(22), (120, 104, 104), 5, anchor="m")
        logo(im, W / 2, H - 150, 230); self.save(im, n)

    def sheet(self, name):
        tw, th = 360, 450
        S = Image.new("RGB", (3 * tw + 8, 7 * th + 24), WHITE)
        for k, n in enumerate(range(20, 0, -1)):
            S.paste(Image.open(f"{self.out}/{n:02d}.jpg").resize((tw, th), Image.LANCZOS), ((k % 3) * (tw + 4), (k // 3) * (th + 4)))
        S.save(name, quality=88)

# ===================== MAIN ACCOUNT @floareauae =====================
m = Set("tiles_main")
m.static_photo(1, product(1), "December, said with flowers", "The festive season begins", focus=(0.5, 0.42), top=True)
m.reel(2, frame(5694), "They outlast the chocolates", focus=(0.5, 0.55), cy=0.2)
m.carousel(3, product(2), "What your roses are saying", "A colour guide", focus=(0.5, 0.42))
m.reel(4, frame(5632), "Before your doorbell rings", focus=(0.5, 0.4), cy=0.86)
m.static_photo(5, frame(5692), "Blossoms that last", "Luxury blossoms that last forever", focus=(0.5, 0.55), top=True)
m.reel(6, frame(5686), "She said yes", focus=(0.5, 0.4), cy=0.9)
m.carousel(7, product(3), "Say it properly", "Five occasions, five bouquets", focus=(0.5, 0.55))
m.reel(8, product(5), "Guess how many roses", focus=(0.5, 0.42), cy=0.13)
m.proof(9, frame(5662))
m.reel(10, frame(5640), "She wasn't expecting this", focus=(0.55, 0.4), cy=0.86)
m.carousel(11, frame(5697), "Make them last", "A care guide", focus=(0.5, 0.5), bg=WINE, fg=WHITE)
m.reel(12, frame(5667), "Ordered 6:02.\nDelivered 6:58.", focus=(0.5, 0.55), cy=0.2)
m.static_photo(13, frame(5687), "For the one who has everything", focus=(0.5, 0.45), size=70)
m.reel(14, frame(5691), "this week's trend", focus=(0.5, 0.4), cy=0.86)
m.static_type(15, "Find us at\nFIVE Palm Jumeirah\nand FIVE Luxe JBR", "Walk in, or we come to you in 60 minutes", BLUSH, INK)
m.carousel(16, product(7), "The New Year's Eve Edit", "Pre-orders open", focus=(0.5, 0.42))
m.reel(17, frame(5633), "Made by hand", focus=(0.5, 0.5), cy=0.86)
m.static_type(18, "Order by (date)\nfor New Year's Eve", "Don't leave it to the 31st", WINE, WHITE, accent=BLUSH, note="Cut-off date from client")
m.reel(19, frame(5697), "31.12", focus=(0.5, 0.5), zoom=1.15, cy=0.5, size=150, dim=0.2)
m.carousel(20, frame(5701), "Who are you buying for?", "The gift guide", focus=(0.5, 0.35))
m.sheet("grid_preview_main.jpg")

# ===================== EVENTS ACCOUNT @floarea.events =====================
e = Set("tiles_events")
e.static_photo(1, frame(5675), "Flowers for moments worth gathering for", focus=(0.5, 0.45), size=66)
e.reel(2, frame(5688), "He said it was just dinner", focus=(0.5, 0.4), cy=0.88, collab=True)
e.carousel(3, frame(5664), "Weddings. Private parties. Corporate.", "What we do", focus=(0.5, 0.55))
e.reel(4, frame(5668), "The grand arrival", focus=(0.5, 0.5), cy=0.86, collab=True)
e.static_type(5, "Before the first handshake, the room has already said welcome", "Corporate florals, delivered and installed", INK, WHITE, note="Needs a corporate event photo")
e.reel(6, frame(5650), "Empty at 2pm.\nReady by 6.", focus=(0.5, 0.45), cy=0.2)
e.carousel(7, frame(5646), "From a message to the moment", "How an event comes together", focus=(0.5, 0.6))
e.reel(8, frame(5648), "Your event deserves a team", focus=(0.5, 0.42), cy=0.86)
e.proof(9, frame(5641))
e.reel_type(10, "Every seat, considered", "Wedding florals · footage to be shot")
e.carousel(11, frame(5672), "Three ways to say happy birthday", "Private parties", focus=(0.5, 0.5))
e.reel(12, frame(5654), "Made on site, by hand", focus=(0.3, 0.45), zoom=1.35, cy=0.16)
e.static_photo(13, frame(5614), "Make an entrance", "Arches · doorways · staircases", focus=(0.5, 0.45))
e.reel_type(14, "Doors open in\n3, 2, 1", "Corporate events · footage to be shot", bg=WINE)
e.static_photo(15, frame(5669), "Weddings. Private parties. Corporate events.", focus=(0.5, 0.5), size=62)
e.carousel(16, frame(5670), "New Year's Eve, set up for you", "Limited set-ups", focus=(0.5, 0.5), bg=WINE, fg=WHITE)
e.reel(17, frame(5710), "Boys talk, men act", focus=(0.5, 0.4), cy=0.86, collab=True)
e.static_type(18, "Now booking New Year's Eve and January celebrations", "Countdown dinners · proposals · private parties", CREAM, INK)
e.reel(19, frame(5678), "You haven't seen the room yet", focus=(0.5, 0.4), cy=0.86)
e.carousel(20, None, "Flowers for the midnight table", "New Year's Eve", bg=INK, fg=WHITE)
e.sheet("grid_preview_events.jpg")
print("done")
