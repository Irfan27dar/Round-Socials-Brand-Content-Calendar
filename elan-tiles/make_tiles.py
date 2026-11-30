"""Élan by Nickelloh December 2026 grid tile mock-ups, 1080x1350.
Run: uv run --with pillow --with numpy python make_tiles.py
Brand rules (toolkit v1.0): text and logo only in Cream or Oak; Sand, Slate and Terracotta are backgrounds only;
wide-tracked caps headlines; the monogram and wordmark are rendered from the toolkit PDF, never redrawn.
Styrene A / Messina Sans are licensed fonts we do not have, so Montserrat stands in."""
import os, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1080, 1350
CREAM, SAND, SLATE, TERRA, OAK = (242, 238, 230), (145, 122, 74), (181, 198, 203), (193, 100, 47), (45, 43, 35)
R = "/Users/mac/Documents/Projects/round media/Elan Founder/"
MONT = "/Users/mac/Documents/Uplux Properties/Claude Code/aurique-founder-reels/fonts/Montserrat-VF.ttf"
OUT = "tiles"; os.makedirs(OUT, exist_ok=True)

def mont(s, wt=500):
    f = ImageFont.truetype(MONT, s)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f

def mask_from(png, box):
    a = np.asarray(Image.open(png).convert("L").crop(box)).astype(np.float32)
    m = ((a.max() - a) / max(1, a.max() - a.min()) * 255).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(m); return im.crop(im.point(lambda v: 255 if v > 40 else 0).getbbox())
MONO = mask_from("hi-04.png", (1600, 300, 5100, 2700))
WORD = mask_from("hi-05.png", (1600, 250, 5100, 1380))
LOCK = mask_from("hi-06.png", (1600, 300, 5100, 2700))

def mark(im, m, cx, top, width, col):
    r = m.resize((width, round(m.height * width / m.width)), Image.LANCZOS)
    im.paste(Image.new("RGB", r.size, col), (round(cx - width / 2), top), r); return top + r.height

def still(n):
    f = glob.glob(f"{R}*/000A{n}.JPG")[0]
    im = Image.open(f); im.draft("RGB", (2400, 3600)); return ImageOps.exif_transpose(im).convert("RGB")
def teaser(k): return Image.open(f"t_{k}.png").convert("RGB")

def cover(im, size, focus=(0.5, 0.5), zoom=1.0):
    w, h = size; s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(round(im.width * focus[0] - w / 2), 0), im.width - w); y = min(max(round(im.height * focus[1] - h / 2), 0), im.height - h)
    return im.crop((x, y, x + w, y + h))

def bw(im):
    """Neutral black and white with lifted blacks and soft whites, as in the founder-reel reference."""
    a = np.asarray(im.convert("L")).astype(np.float32) / 255
    a = 0.05 + a * 0.84; a = a + 0.06 * (a - 0.5) * (1 - np.abs(a - 0.5) * 2).clip(0, 1) * 2
    return Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8)).convert("RGB")

def warm(im):
    a = np.asarray(im).astype(np.float32) / 255; lum = a.mean(axis=2, keepdims=True)
    a = lum + (a - lum) * 0.88; a += (lum ** 2) * np.array([0.014, 0.006, -0.012]) + ((1 - lum) ** 2) * np.array([0.012, 0.006, 0.0])
    return Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8))

def shade(im, top=0.0, bottom=0.0, start=0.45):
    h = im.height; y = np.linspace(0, 1, h); alpha = np.zeros(h)
    if bottom: alpha = np.maximum(alpha, bottom * ((y - start) / (1 - start)).clip(0, 1) ** 1.25)
    if top: alpha = np.maximum(alpha, top * ((1 - start - y) / (1 - start)).clip(0, 1) ** 1.3)
    mask = Image.fromarray((np.repeat(alpha[:, None], im.width, 1) * 255).astype(np.uint8))
    return Image.composite(Image.new("RGB", im.size, OAK), im, mask)

def tracked(d, xy, text, font, fill, track, anchor="m"):
    ws = [d.textlength(c, font=font) for c in text]; total = sum(ws) + track * (len(text) - 1)
    x, y = xy
    if anchor == "m": x -= total / 2
    for c, w in zip(text, ws): d.text((x, y), c, font=font, fill=fill); x += w + track
    return total

def wrap(d, text, font, maxw, track):
    out = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            t = (cur + " " + word).strip()
            if d.textlength(t, font=font) + track * len(t) <= maxw or not cur: cur = t
            else: out.append(cur); cur = word
        out.append(cur)
    return out

def caps(d, cx, y, text, size, fill, maxw=880, track=None, lead=1.5, wt=500, bottom=False):
    f = mont(size, wt); track = size * 0.22 if track is None else track
    ls = wrap(d, text.upper(), f, maxw, track)
    if bottom: y -= len(ls) * size * lead
    for i, ln in enumerate(ls): tracked(d, (cx, y + i * size * lead), ln, f, fill, track)
    return y, y + len(ls) * size * lead

def play(d, col, cx=W - 92, cy=92, r=30):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=3)
    d.polygon([(cx - r * .3, cy - r * .45), (cx - r * .3, cy + r * .45), (cx + r * .5, cy)], fill=col)

def swipe(d, y, col):
    w = tracked(d, (W / 2 - 30, y), "SWIPE", mont(22, 600), col, 8); x = W / 2 - 30 + w / 2 + 18
    d.line((x, y + 14, x + 60, y + 14), fill=col, width=3); d.polygon([(x + 60, y + 6), (x + 60, y + 22), (x + 74, y + 14)], fill=col)

def save(im, n): im.save(f"{OUT}/{n:02d}.jpg", quality=92)

def photo(n, img, head, sub=None, focus=(0.5, 0.3), zoom=1.0, mono=True, reel=True, sw=False):
    im = shade((bw if mono else warm)(cover(img, (W, H), focus, zoom)), top=0.3, bottom=0.88, start=0.45)
    d = ImageDraw.Draw(im); mark(im, MONO, W / 2, 70, 84, CREAM)
    y0, _ = caps(d, W / 2, H - (176 if sub or sw else 130), head, 44, CREAM, bottom=True)
    if sub: caps(d, W / 2, H - 150, sub, 21, CREAM, track=6, wt=500)
    if reel: play(d, CREAM)
    if sw: swipe(d, H - 96, CREAM)
    save(im, n)

def typo(n, bg, fg, head, sub=None, logo="mono", reel=False, sw=False, note=None, big=56, body=None):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    y = mark(L, MONO if logo == "mono" else LOCK, W / 2, 0, 130 if logo == "mono" else 420, fg) + (90 if head else 0)
    if head: _, y = caps(d, W / 2, y, head, big, fg, lead=1.55)
    if body:
        y += 30
        for ln in body:
            d.line((W / 2 - 30, y, W / 2 + 30, y), fill=fg, width=2); _, y = caps(d, W / 2, y + 34, ln, 28, fg, track=8, lead=1.5); y += 26
    if sub: d.line((W / 2 - 40, y + 30, W / 2 + 40, y + 30), fill=fg, width=2); caps(d, W / 2, y + 68, sub, 23, fg, track=6, lead=1.7)
    box = L.getbbox(); top = 110 + (H - 110 - 170 - (box[3] - box[1])) // 2 - box[1]
    im = Image.new("RGB", (W, H), bg); im.paste(L, (0, top), L); d = ImageDraw.Draw(im)
    if note: tracked(d, (W / 2, H - 150), "NOTE: " + note.upper(), mont(18, 600), fg, 4)
    if sw: swipe(d, H - 96, fg)
    elif logo == "mono": mark(im, WORD, W / 2, H - 104, 150, fg)
    if reel: play(d, fg)
    save(im, n)

typo(1, CREAM, OAK, "2027.\nThe year of Élan.", "Coming soon to Dubai", logo="lock", big=44)
photo(2, still(4622), "Why Élan", "Nickelloh Ferguson, founder", focus=(0.5, 0.3), zoom=1.15)
typo(3, OAK, CREAM, "Opulence.\nIndulgence.\nElegance.", sw=True)
photo(4, still(4588), "The Standard", focus=(0.5, 0.33), zoom=1.5)
photo(5, teaser("2_5"), "Soft Glam Era", "Élan. Soon.", focus=(0.5, 0.3), mono=False, reel=False)
typo(6, SAND, CREAM, "A first look", "Every corner, considered", reel=True, note="footage of the space to be shot")
typo(7, SLATE, OAK, "The Élan menu", body=["Nails", "Lashes", "Glam"], sw=True, note="menu to be confirmed")
photo(8, still(4630), "Five things\nI live by", focus=(0.5, 0.25), zoom=1.2)
# 9 founder quote
im = shade(warm(cover(still(4628), (W, H), (0.5, 0.25), 1.15)), bottom=0.9, start=0.4); d = ImageDraw.Draw(im); mark(im, MONO, W / 2, 70, 84, CREAM)
caps(d, W / 2, H - 230, "“Founder quote from the interviews goes here”", 34, CREAM, maxw=840, track=5, bottom=True); caps(d, W / 2, H - 190, "Nickelloh Ferguson", 21, CREAM, track=6); save(im, 9)
photo(10, teaser("2_2"), "Precision,\nup close", focus=(0.5, 0.3), zoom=1.35, mono=False)
photo(11, teaser("1_2"), "The hands\nbehind Élan", focus=(0.5, 0.25), zoom=1.1, mono=False, reel=False, sw=True)
photo(12, still(4605), "On being\nunderestimated", focus=(0.5, 0.3), zoom=1.1)
typo(13, TERRA, CREAM, "Be first\nin the chair", "Join the list · link in bio", note="founding-guest offer to be confirmed")
photo(14, teaser("1_3"), "Indulgence,\nin detail", "Sound on", focus=(0.5, 0.35), zoom=1.2, mono=False)
typo(15, SAND, CREAM, "Opulence lives\nin the details", "Coming soon", note="interior photo to be shot")
typo(16, CREAM, OAK, "What to expect", body=["Arrival", "Consultation", "Service", "The mirror"], sw=True)
photo(17, still(4611), "A letter to\nthe woman I was", focus=(0.5, 0.3), zoom=1.0)
typo(18, OAK, CREAM, "Doors open\n(date)", "Mark it", logo="lock", big=44, note="opening date from client")
photo(19, still(4610), "You're invited", "An evening at Élan, before anyone else", focus=(0.5, 0.35), mono=False)
typo(20, TERRA, CREAM, "Bookings\nare open", "Your style · your moment · your Élan", sw=True)

tw_, th = 360, 450
S = Image.new("RGB", (3 * tw_ + 8, 7 * th + 24), (255, 255, 255))
for k, n in enumerate(range(20, 0, -1)):
    S.paste(Image.open(f"{OUT}/{n:02d}.jpg").resize((tw_, th), Image.LANCZOS), ((k % 3) * (tw_ + 4), (k // 3) * (th + 4)))
S.save("grid_preview.jpg", quality=88); print("done")
