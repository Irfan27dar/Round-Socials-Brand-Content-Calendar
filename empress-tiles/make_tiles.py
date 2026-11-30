"""Empress Balinese Massage January 2027 grid tile mock-ups, 1080x1350.
Run: uv run --with pillow --with numpy python make_tiles.py
Look (from the site and Instagram grid): ink / cream / blush / tan, bold Montserrat caps line + italic Bodoni line,
text at the bottom over a warm dark gradient. Photo-led with very little text, real photos from the client's shoot."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

W, H = 1080, 1350
INK, CREAM, BLUSH, TAN, MAROON, WHITE = (46, 36, 34), (248, 241, 234), (240, 211, 202), (203, 165, 144), (84, 36, 36), (255, 255, 255)
E = "/Users/mac/Documents/Projects/round media/Empress Balinese Massage/"
MONT = "/Users/mac/Documents/Uplux Properties/Claude Code/aurique-founder-reels/fonts/Montserrat-VF.ttf"
OUT = "tiles"; os.makedirs(OUT, exist_ok=True)

def bod(s, italic=True): return ImageFont.truetype("/System/Library/Fonts/Supplemental/Bodoni 72.ttc", s, index=1 if italic else 0)
def mont(s, wt=600):
    f = ImageFont.truetype(MONT, s)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f

def real(n): return ImageOps.exif_transpose(Image.open(f"{E}Edited Ads/real_photos/20260923_{n}.jpg")).convert("RGB")
def fr(n): return Image.open(f"{E}Edited Ads/frames/{n}.png").convert("RGB")

def mask_from(path):
    """Logo PNGs sit on white; turn darkness into an alpha mask so the mark can be recoloured."""
    a = np.asarray(Image.open(E + "EBM LOGOS/" + path).convert("RGB")).astype(np.float32)
    m = (255 - a.min(axis=2)); m = (m / max(1, m.max()) * 255).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(m); return im.crop(im.getbbox())
ICON, LOCKUP = mask_from("1.png"), mask_from("14.png")

def mark(im, m, cx, top, width, col):
    r = m.resize((width, round(m.height * width / m.width)), Image.LANCZOS)
    im.paste(Image.new("RGB", r.size, col), (round(cx - width / 2), top), r); return top + r.height

def cover(im, size, focus=(0.5, 0.5), zoom=1.0):
    w, h = size; s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(round(im.width * focus[0] - w / 2), 0), im.width - w); y = min(max(round(im.height * focus[1] - h / 2), 0), im.height - h)
    return im.crop((x, y, x + w, y + h))

def grade(im, depth=1.0, lift=0.0):
    a = np.asarray(im).astype(np.float32) / 255
    a = a * (1 + lift) + depth * 0.07 * (a - 0.5) * (1 - np.abs(a - 0.5) * 2).clip(0, 1) * 2
    lum = a.mean(axis=2, keepdims=True)
    a += depth * (lum ** 2) * np.array([0.012, 0.004, -0.012])
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    r = np.hypot((xx / a.shape[1] - .5) * 1.1, (yy / a.shape[0] - .5)) / 0.75
    a *= (1 - depth * 0.14 * (r.clip(0, 1) ** 2.2))[..., None]
    return Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8))

def shade(im, top=0.0, bottom=0.0, color=(34, 22, 18), start=0.45):
    h = im.height; y = np.linspace(0, 1, h); alpha = np.zeros(h)
    if bottom: alpha = np.maximum(alpha, bottom * ((y - start) / (1 - start)).clip(0, 1) ** 1.2)
    if top: alpha = np.maximum(alpha, top * ((1 - start - y) / (1 - start)).clip(0, 1) ** 1.3)
    mask = Image.fromarray((np.repeat(alpha[:, None], im.width, 1) * 255).astype(np.uint8))
    return Image.composite(Image.new("RGB", im.size, color), im, mask)

def tracked(d, xy, text, font, fill, track=0.0, anchor="m"):
    ws = [d.textlength(c, font=font) for c in text]; total = sum(ws) + track * (len(text) - 1)
    x, y = xy
    if anchor == "m": x -= total / 2
    for c, w in zip(text, ws): d.text((x, y), c, font=font, fill=fill); x += w + track
    return total

def wrap(d, text, font, maxw, track=0):
    out = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            t = (cur + " " + word).strip()
            if d.textlength(t, font=font) + track * len(t) <= maxw or not cur: cur = t
            else: out.append(cur); cur = word
        out.append(cur)
    return out

def caps_block(d, cx, y, text, size, fill, maxw=900, track=5, lead=1.3, wt=700):
    f = mont(size, wt)
    for i, ln in enumerate(wrap(d, text.upper(), f, maxw, track)):
        tracked(d, (cx, y + i * size * lead), ln, f, fill, track)
    return y + len(wrap(d, text.upper(), f, maxw, track)) * size * lead

def ital_block(d, cx, y, text, size, fill, maxw=900, lead=1.16):
    f = bod(size); ls = wrap(d, text, f, maxw)
    for i, ln in enumerate(ls): d.text((cx, y + i * size * lead), ln, font=f, fill=fill, anchor="ma")
    return y + len(ls) * size * lead

def play(d, cx=W - 92, cy=92, r=30, col=WHITE):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=3)
    d.polygon([(cx - r * .3, cy - r * .45), (cx - r * .3, cy + r * .45), (cx + r * .5, cy)], fill=col)

def swipe(d, y, col):
    w = tracked(d, (W / 2 - 30, y), "SWIPE", mont(22, 600), col, 7); x = W / 2 - 30 + w / 2 + 18
    d.line((x, y + 14, x + 60, y + 14), fill=col, width=3); d.polygon([(x + 60, y + 6), (x + 60, y + 22), (x + 74, y + 14)], fill=col)

def save(im, n): im.save(f"{OUT}/{n:02d}.jpg", quality=92)

def photo(n, img, capsline, ital, focus=(0.5, 0.5), zoom=1.0, reel=False, sw=False, lift=0.0):
    """Photo-led tile: caps line + italic line at the bottom over a warm gradient, small logo top."""
    im = shade(grade(cover(img, (W, H), focus, zoom), lift=lift), top=0.35, bottom=0.9, start=0.42)
    d = ImageDraw.Draw(im); mark(im, LOCKUP, W / 2, 70, 300, CREAM)
    f1, f2 = mont(34, 700), bod(72)
    n1 = len(wrap(d, capsline.upper(), f1, 900, 5)) if capsline else 0; n2 = len(wrap(d, ital, f2, 900)) if ital else 0
    y = H - (150 if sw else 120) - n2 * 72 * 1.16 - n1 * 34 * 1.3 - (14 if n1 and n2 else 0)
    if capsline: y = caps_block(d, W / 2, y, capsline, 34, WHITE) + 14
    if ital: ital_block(d, W / 2, y, ital, 72, BLUSH)
    if reel: play(d)
    if sw: swipe(d, H - 96, WHITE)
    save(im, n)

def typo(n, bg, fg, accent, capsline, ital, sub=None, reel=False, sw=False, note=None, stars=False):
    """Type-led tile. The group is laid out on its own layer, then centred vertically."""
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    y = mark(L, ICON, W / 2, 0, 170, accent) + 80
    if stars:
        for i in range(5):
            cx, cy = W / 2 - 108 + i * 54, y + 10
            d.polygon([(cx + 20 * np.cos(np.pi / 2 + k * np.pi / 5) * (1 if k % 2 == 0 else 0.42), cy - 20 * np.sin(np.pi / 2 + k * np.pi / 5) * (1 if k % 2 == 0 else 0.42)) for k in range(10)], fill=accent)
        y += 70
    if capsline: y = caps_block(d, W / 2, y, capsline, 46, fg, 860, 6) + 22
    if ital: y = ital_block(d, W / 2, y, ital, 104, accent if bg != BLUSH else MAROON, 900)
    if sub:
        d.line((W / 2 - 46, y + 40, W / 2 + 46, y + 40), fill=accent, width=3)
        caps_block(d, W / 2, y + 80, sub, 25, fg, 820, 5, 1.6, 600)
    box = L.getbbox(); top = 130 + (H - 130 - 190 - (box[3] - box[1])) // 2 - box[1]
    im = Image.new("RGB", (W, H), bg); im.paste(L, (0, top), L); d = ImageDraw.Draw(im)
    if note: tracked(d, (W / 2, H - 150), "NOTE: " + note.upper(), mont(18, 600), accent, 4)
    if sw: swipe(d, H - 96, fg)
    else: mark(im, LOCKUP, W / 2, H - 104, 220, fg)
    if reel: play(d, col=fg)
    save(im, n)

photo(1, fr("c_room"), "December.", "Same sofa, better evenings.", focus=(0.5, 0.5), lift=0.12)
photo(2, real("142621"), "Your neck carries 5 kg", "all day", focus=(0.5, 0.6), reel=True)
typo(3, CREAM, INK, TAN, "Tell us", "how you feel", "Swipe to find your massage", sw=True)
photo(4, real("132848"), "We bring the spa.", "You stay home.", focus=(0.6, 0.45), zoom=1.05, reel=True)
typo(5, INK, CREAM, TAN, "4.9 from 1,900+ reviews", "Thank you, Dubai", note="re-check figures on posting day", stars=True)
photo(6, fr("f_bed"), "Come home", "to this", focus=(0.5, 0.55), reel=True, lift=0.15)
photo(7, fr("a_heart"), "Date night,", "no reservation", focus=(0.5, 0.5), sw=True, lift=0.10)
photo(8, fr("d_couple"), "Better", "together", focus=(0.5, 0.55), reel=True, lift=0.18)
# 9 voucher card
im = Image.new("RGB", (W, H), TAN); d = ImageDraw.Draw(im)
card = Image.new("RGB", (800, 500), CREAM); sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((150, 320, 950, 820), 22, fill=120)
im.paste(Image.new("RGB", (W, H), (120, 88, 70)), (10, 18), sh.filter(ImageFilter.GaussianBlur(26)))
m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 799, 499), 22, fill=255); im.paste(card, (140, 300), m)
mark(im, ICON, W / 2, 350, 110, TAN); tracked(d, (W / 2, 500), "GIFT VOUCHER", mont(30, 700), INK, 10)
ital_block(d, W / 2, 560, "A massage at home", 64, MAROON); tracked(d, (W / 2, 700), "VALID FOR 6 MONTHS", mont(20, 600), (120, 100, 92), 6)
caps_block(d, W / 2, 900, "The gift", 40, INK, 860, 6); ital_block(d, W / 2, 964, "they won't return", 88, CREAM)
mark(im, LOCKUP, W / 2, H - 100, 220, INK); save(im, 9)
photo(10, real("142617"), "8 hours at a desk", "does this", focus=(0.55, 0.4), reel=True)
photo(11, real("142615"), "Who's coming", "to your door", focus=(0.6, 0.35), sw=True)
typo(12, INK, CREAM, BLUSH, "Landed in Dubai at 6am?", "We come to hotels too", note="hotel footage to be shot", reel=True)
typo(13, CREAM, INK, TAN, "Best Balinese Massage in Dubai", "2026", note="award title to be confirmed")
photo(14, fr("b_swans"), "Sound", "on", focus=(0.5, 0.5), reel=True, lift=0.15)
typo(15, BLUSH, INK, MAROON, "You were going to rest “next week”", "It's next week.")
typo(16, MAROON, CREAM, BLUSH, "The festive break,", "sorted", "Three ways to rest at home", sw=True)
photo(17, real("132831"), "She thought it was", "a normal Tuesday", focus=(0.5, 0.5), reel=True)
typo(18, TAN, INK, CREAM, "Win a couples massage", "at home", "Tag who you\u2019d share it with", note="giveaway terms from client")
photo(19, real("142651"), "An hour", "that's only yours", focus=(0.55, 0.4), reel=True)
typo(20, CREAM, INK, TAN, "Booked in", "two minutes", "WhatsApp · pick a time · open the door", sw=True)

tw_, th = 360, 450
S = Image.new("RGB", (3 * tw_ + 8, 7 * th + 24), WHITE)
for k, n in enumerate(range(20, 0, -1)):
    S.paste(Image.open(f"{OUT}/{n:02d}.jpg").resize((tw_, th), Image.LANCZOS), ((k % 3) * (tw_ + 4), (k // 3) * (th + 4)))
S.save("grid_preview.jpg", quality=88); print("done")
