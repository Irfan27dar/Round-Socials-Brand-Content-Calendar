"""Lay Aurique brand typography over the AI-generated bases.
Posts: 1080x1350 from raw/pNN.png (post 4 is a real frame of clip 6433). Stories: 1080x1920 from raw/sNN.png.
Headlines come from the December workbook so wording matches the calendar.
Run: uv run --with pillow --with numpy --with openpyxl python compose.py"""
import os, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
CP = os.path.dirname(HERE)
FD = "/Users/mac/Documents/Uplux Properties/Claude Code/aurique-arabic-reel/fonts/"
LOGO = "/Users/mac/Documents/Projects/round media/Aurique Skincare/AURIQUE_Logo_Pack_v3/PNG/"
TEAL, GOLD, WHITE, INK = (12, 81, 88), (216, 184, 104), (250, 248, 245), (8, 40, 44)
OUT_P, OUT_S = os.path.join(HERE, "final/posts"), os.path.join(HERE, "final/stories")
os.makedirs(OUT_P, exist_ok=True); os.makedirs(OUT_S, exist_ok=True)

def serif(s): return ImageFont.truetype(FD + "Rosario.ttf", s)
def ital(s): return ImageFont.truetype(FD + "Rosario-Italic.ttf", s)
def sans(s): return ImageFont.truetype(FD + "Montserrat-Medium.ttf", s)
def arab(s): return ImageFont.truetype(FD + "NotoKufiArabic-Medium.ttf", s)

def fit(im, w, h):
    s = max(w / im.width, h / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2; return im.crop((x, y, x + w, y + h))

def shade(im, top=0.0, bottom=0.0, start=0.5, color=(6, 34, 37)):
    h = im.height; y = np.linspace(0, 1, h); a = np.zeros(h)
    if bottom: a = np.maximum(a, bottom * ((y - start) / (1 - start)).clip(0, 1) ** 1.4)
    if top: a = np.maximum(a, top * ((1 - start - y) / (1 - start)).clip(0, 1) ** 1.4)
    m = Image.fromarray((np.repeat(a[:, None], im.width, 1) * 255).astype(np.uint8))
    return Image.composite(Image.new("RGB", im.size, color), im, m)

def logo(im, name, width, cx, top):
    lg = Image.open(LOGO + name).convert("RGBA"); lg = lg.resize((width, round(lg.height * width / lg.width)), Image.LANCZOS)
    im.paste(lg, (round(cx - width / 2), top), lg)

def tracked(d, xy, text, font, fill, track, anchor="m"):
    ws = [d.textlength(c, font=font) for c in text]; tot = sum(ws) + track * (len(text) - 1); x, y = xy
    if anchor == "m": x -= tot / 2
    for c, w in zip(text, ws): d.text((x, y), c, font=font, fill=fill); x += w + track

def wrap(d, text, font, maxw):
    out = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= maxw or not cur: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    return out

def block(d, cx, y, text, font, fill, maxw, lead=1.12, bottom=False, shadow=None):
    ls = wrap(d, text, font, maxw); lh = font.size * lead
    if bottom: y -= lh * len(ls)
    for i, ln in enumerate(ls): d.text((cx, y + i * lh), ln, font=font, fill=fill, anchor="ma")
    return y, y + lh * len(ls)

def play(d, cx, cy, r=32):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=WHITE, width=3)
    d.polygon([(cx - r * .3, cy - r * .45), (cx - r * .3, cy + r * .45), (cx + r * .5, cy)], fill=WHITE)

def soft_text_layer(im, draw_fn):
    """Draw text with a soft dark glow behind it so it reads on busy areas."""
    L = Image.new("L", im.size, 0); draw_fn(ImageDraw.Draw(L), 255)
    im.paste(Image.new("RGB", im.size, INK), (0, 0), L.filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v * 0.55)))
    draw_fn(ImageDraw.Draw(im), None)

TOP = {1, 3, 4, 7, 9, 11, 16, 18, 20}

def is_ar(t): return any("\u0600" <= c <= "\u06ff" for c in t)
def shape_ar(t):
    import arabic_reshaper
    from bidi.algorithm import get_display
    return get_display(arabic_reshaper.reshape(t))

def post(n, fmt, head, label):
    """Headline + gold rule; wordmark on the same side as the text so it never crosses the product."""
    W, H = 1080, 1350
    im = fit(Image.open(f"{HERE}/raw/p{n:02d}.png").convert("RGB"), W, H)
    top = n in TOP
    im = shade(im, top=0.8 if top else 0.2, bottom=0.2 if top else 0.85, start=0.55)
    ar = is_ar(head)
    f = arab(66) if ar else (ital(80) if fmt == "Reel" else serif(84))
    if ar: head = shape_ar(head)
    elif ImageDraw.Draw(im).textlength(head, font=f) > 900: head = re.sub(r"([.?,]) ", r"\1\n", head, count=1)  # break at the sentence, not mid-phrase
    def text(d, mono):
        c = mono or WHITE; g = mono or GOLD
        if top:
            _, yb = block(d, W / 2, 168, head, f, c, 900)
            d.line((W / 2 - 50, yb + 30, W / 2 + 50, yb + 30), fill=g, width=4)
        else:
            y0, _ = block(d, W / 2, H - 150, head, f, c, 900, lead=1.35 if ar else 1.12, bottom=True)
            d.line((W / 2 - 50, y0 - 34, W / 2 + 50, y0 - 34), fill=g, width=4)
    soft_text_layer(im, text)
    d = ImageDraw.Draw(im)
    if top: logo(im, "AURIQUE-wordmark-white.png", 200, W / 2, 72)
    else: logo(im, "AURIQUE-wordmark-white.png", 180, W / 2, H - 96)
    if fmt == "Reel": play(d, W - 92, 92)
    if fmt == "Carousel": tracked(d, (W - 150, H - 70 if top else 86), "SWIPE  →", sans(22), WHITE, 6)
    im.save(f"{OUT_P}/{n:02d}.jpg", quality=92)

STORY = {
    "Poll": ("Morning or night person?", "poll"),
    "Ingredient fact": ("Ingredient of the week", "fact"),
    "Feed reshare + question box": ("New on the feed", "ask"),
    "Review / UGC": ("In your words", "quote"),
    "Texture clip": ("Sound on", None),
    "AM routine": ("Step 1 · Morning", None),
    "PM wind-down": ("Step 2 · Night", None),
}
FACTS = ["Hyaluronic acid", "Vitamin C derivative", "Ceramide NP", "Niacinamide"]

def sticker(im, box, fill=(255, 255, 255), r=28, alpha=235):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle(box, r, fill=alpha)
    im.paste(Image.new("RGB", im.size, fill), (0, 0), m)

def story(i, kind, k):
    W, H = 1080, 1920
    im = fit(Image.open(f"{HERE}/raw/s{i:02d}.png").convert("RGB"), W, H)
    im = shade(im, top=0.62, bottom=0.55, start=0.62)
    head, extra = STORY[kind]
    def text(d, mono):
        block(d, W / 2, 250, head, ital(74), mono or WHITE, 880)
    soft_text_layer(im, text)
    d = ImageDraw.Draw(im)
    logo(im, "AURIQUE-wordmark-white.png", 200, W / 2, 120)
    d.rounded_rectangle((W / 2 - 170, 52, W / 2 + 170, 58), 3, fill=(255, 255, 255))
    if extra == "poll":
        sticker(im, (190, 1500, 890, 1700)); d = ImageDraw.Draw(im)
        d.line((540, 1530, 540, 1670), fill=(220, 220, 220), width=2)
        d.text((365, 1600), "HYDRA GLOW", font=sans(30), fill=TEAL, anchor="mm"); d.text((715, 1600), "REJUVENATE+", font=sans(30), fill=INK, anchor="mm")
    elif extra == "fact":
        sticker(im, (150, 1540, 930, 1700), fill=TEAL, alpha=235); d = ImageDraw.Draw(im)
        d.text((540, 1620), FACTS[k % 4], font=serif(54), fill=WHITE, anchor="mm")
    elif extra == "ask":
        sticker(im, (190, 1470, 890, 1720)); d = ImageDraw.Draw(im)
        d.text((540, 1540), "Ask us anything", font=serif(46), fill=INK, anchor="mm")
        d.rounded_rectangle((250, 1600, 830, 1680), 20, fill=(236, 240, 239)); d.text((540, 1640), "Type something…", font=sans(28), fill=(130, 140, 140), anchor="mm")
    elif extra == "quote":
        sticker(im, (150, 1460, 930, 1720)); d = ImageDraw.Draw(im)
        block(d, W / 2, 1500, "“Real customer review goes here, with their permission.”", ital(40), INK, 700)
    im.save(f"{OUT_S}/{i:02d}.jpg", quality=92)

wb = load_workbook(os.path.join(CP, "Content_Planning_Dec_2026.xlsx"))
s = wb["Aurique Dec posts"]; h = [c.value for c in s[1]]
for r in range(2, s.max_row + 1):
    n = s.cell(r, h.index("Post #") + 1).value
    post(n, s.cell(r, h.index("Format") + 1).value, s.cell(r, h.index("On-screen text / headline") + 1).value, s.cell(r, h.index("Pillar") + 1).value)
t = wb["Aurique Dec stories"]; th = [c.value for c in t[1]]; seen = {}
for r in range(2, t.max_row + 1):
    i = r - 1; kind = t.cell(r, th.index("Type") + 1).value; k = seen.get(kind, 0); seen[kind] = k + 1
    story(i, kind, k)

# preview sheets
def sheet(folder, n, w, h, cols, name, newest_first=False):
    order = list(range(n, 0, -1)) if newest_first else list(range(1, n + 1))
    rows = (n + cols - 1) // cols; S = Image.new("RGB", (cols * (w + 4), rows * (h + 4)), "white")
    for k, i in enumerate(order): S.paste(Image.open(f"{folder}/{i:02d}.jpg").resize((w, h)), ((k % cols) * (w + 4), (k // cols) * (h + 4)))
    S.save(os.path.join(HERE, name), quality=86)
sheet(OUT_P, 20, 360, 450, 3, "grid_preview.jpg", newest_first=True)
sheet(OUT_S, 30, 216, 384, 10, "stories_preview.jpg")
print("done")
