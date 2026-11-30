"""Kyshmysh January 2027 grid tile mock-ups, 1080x1350, in the approved v2 look from the Meta ads
(warm beige backdrop, cut-out models, Cinzel caps + gold script, giant word behind models).
Reuses kyshmysh-ads/build/statics2.py and luxe.py. Run: uv run --with pillow --with numpy python make_tiles.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/Users/mac/Documents/Uplux Properties/Claude Code/kyshmysh-ads/build")
import statics2 as S
from luxe import *
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1350
S.OUT = os.path.join(HERE, "tiles"); os.makedirs(S.OUT, exist_ok=True)
K, D, P, A = "Long Kaftan/", "Dresses/", "PJS/", "AL SEEF/"
TAG = "BE BOLD  ·  BE BOHO  ·  BE YOU"
CARE = [("leaf", "BREATHABLE\nCOTTON"), ("tag", "SMALL\nBATCH"), ("hanger", "EASY\nFITS")]

def play(im, cx=W - 92, cy=92, r=30, col=WHITE):
    d = ImageDraw.Draw(im)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=3)
    d.polygon([(cx - r * .3, cy - r * .45), (cx - r * .3, cy + r * .45), (cx + r * .5, cy)], fill=col)

def vframe(n, fx, fy, zoom):
    """Frame grabbed from an Al Seef video clip (stored sideways)."""
    im = Image.open(os.path.join(HERE, f"f{n}.png")).convert("RGB")
    im = im.rotate(90, expand=True) if im.width > im.height else im
    s = max(W / im.width, H / im.height) * zoom
    r = im.resize((round(im.width * s) + 1, round(im.height * s) + 1), Image.LANCZOS)
    x = min(max(0, round(r.width * fx - W / 2)), r.width - W); y = min(max(0, round(r.height * fy - H / 2)), r.height - H)
    return r.crop((x, y, x + W, y + H))

def full(name, rel, caption, sub=None, fx=0.5, fy=0.4, zoom=1.0, dark=0.0):
    """Reel cover: full-bleed location photo, shaded top and bottom, white logo, caps caption (as in the video ads)."""
    im = (vframe(rel, fx, fy, zoom) if isinstance(rel, int) else S.photo(rel, W, H, fx, fy, zoom)).convert("RGBA")
    g = Image.new("L", (1, H))
    for y in range(H):
        t = y / (H - 1)
        g.putpixel((0, y), round(255 * min(1, dark + max(0.50 * max(0, (0.28 - t) / 0.28) ** 1.3, 0.80 * max(0, (t - 0.55) / 0.45) ** 1.3))))
    im.paste(Image.new("RGBA", (W, H), (46, 32, 22, 255)), (0, 0), g.resize((W, H)))
    lg = logo(280, "white"); im.alpha_composite(lg, (540 - 140, 50))
    d = ImageDraw.Draw(im)
    f = fit(d, caption, lambda s: caps(s, 500), 940, 64, 6)
    n = caption.count("\n") + 1
    y = H - 150 - (40 if sub else 0) - round(f.size * 1.2) * n
    draw_text(im, (540, y), caption, f, fill=WHITE, tr=6, align="center", lh=1.2)
    if sub: draw_text(im, (540, H - 150), sub, sans(24, 500), fill=WHITE, tr=8, align="center")
    divider(im, 540, y - 34, 220, color=GOLD_L)
    play(im); S.save(im, name)

def word(name, big, models, headline, sub=None, wsize=None, wy=235, floor=1010, seed=7, reel=False, swipe=False):
    """Giant word behind cut-out models, without the ad icons and button."""
    im = backdrop(W, H, seed, top=(214, 196, 172), bottom=(226, 210, 188), leaves=False)
    d = ImageDraw.Draw(im)
    f = fit(d, big, lambda s: caps(s, 500), 1010, wsize or 470, 10)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_text(L, (540, wy), big, f, fill=(247, 239, 226), tr=10, align="center")
    sh = L.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: round(v * 0.25))
    im.paste(Image.new("RGBA", (W, H), (90, 66, 44, 255)), (10, 12), sh)
    im.alpha_composite(L)
    lg = logo(270, "white"); im.alpha_composite(lg, (540 - 135, 44))
    for rel, h, cx, bottom in sorted(models, key=lambda m: m[3]):
        place(im, sprite(rel, h), cx, bottom)
    f2 = fit(d, headline, lambda s: serif(s, 600), 960, 72, 7)
    draw_text(im, (540, floor + 70), headline, f2, fill=BROWN, tr=7, align="center")
    if sub: draw_text(im, (540, floor + 70 + f2.size + 44), sub, sans(24, 500), fill=BROWN, tr=8, align="center")
    if swipe: draw_text(im, (540, 1262), "SWIPE  →", sans(24, 600), fill=BROWN, tr=8, align="center")
    frame(im, 20)
    if reel: play(im)
    S.save(im, name)

# 1 Static: brand
word("01", "BOLD", [(D + "1_261", 720, 540, 1016)], "BE BOLD. BE BOHO. BE YOU.", "DECEMBER, IN FULL COLOUR", wsize=470, wy=180)
# 2 Reel: single piece
full("02", A + "000A3877", "ONE DRESS. ONE PRINT.", "PIECE AND SHADE NAME TO COME", fy=0.45)
# 3 Carousel: craft
S.wave("03", D + "1_185", (0.5, 0.5), "MADE BY", "Hand", "One block at a time.\nEvery repeat is\npressed by hand.", "SWIPE TO SEE HOW")
# 4 Reel: craft film (print close-up stands in until supplier footage arrives)
full("04", 3962, "FROM BLOCK TO YOU", "HAND BLOCK PRINTED COTTON", fx=0.4, fy=0.35)
# 5 Static: co-ord
S.elevate("05", A + "000A3968", "THE SET THAT", "Thinks for you", "CO-ORDS IN\nHAND-PRINTED COTTON.", CARE, "DELIVERED IN 1–2 DAYS", "ACROSS THE UAE.", mh=1100, mcx=820, word_size=120)
# 6 Reel: single piece
full("06", A + "000A3907", "SOFT MOVEMENT,\nLOUD PRINT", fy=0.5)
# 7 Carousel: one kaftan, three ways
S.arch("07", [K + "Azura Long Kaftan1", K + "Azura Long Kaftan", K + "Azura Long Kaftan2"], "ONE KAFTAN", "THREE WAYS  ·  BEACH  ·  BRUNCH  ·  NYE", TAG, cta="SWIPE")
# 8 Reel: which print are you
word("08", "WHICH", [(K + "Tropica Long Kaftan", 640, 150, 1000), (K + "Zypher Long Kaftan", 660, 400, 1022), (K + "Azura Long Kaftan", 670, 660, 1010),
                     (K + "Solara Long Kaftan3", 640, 920, 1000)], "WHICH PRINT ARE YOU?", "COMMENT YOUR NUMBER", wsize=330, wy=215, reel=True)
# 9 Static: review (placeholder quote)
S.elevate("09", K + "Breeza Long Kftan", "WORN BY", "You", "", [("hanger", "EASY\nFITS"), ("leaf", "BREATHABLE\nCOTTON"), ("tag", "SMALL\nBATCH")],
          "REAL CUSTOMER REVIEW", "STARS", mh=1120, mcx=850, cx=285, quote=("“Your customer’s words\ngo here, exactly as\nthey wrote them.”", "NAME, WITH PERMISSION"))
# 10 Reel: bestseller
full("10", A + "000A3938", "BESTSELLER. BACK.", "IT SOLD OUT ONCE", fy=0.45)
# 11 Carousel: why cotton
S.wave("11", D + "1_302", (0.5, 0.4), "WHY WE PRINT ON", "Cotton", "Breathes in the heat.\nWashes well.\nKeeps its colour.", "SWIPE FOR THE CARE TIPS", word_size=140)
# 12 Reel: modest styling
full("12", 3980, "COVERED. NEVER QUIET.", "MODEST PIECES IN PRINTS THAT SPEAK", fy=0.4)
# 13 Static: loungewear
S.elevate("13", P + "1_129", "STAY IN.", "Dress up", "LOUNGEWEAR IN\nHAND-PRINTED COTTON.", [("gift", "MADE FOR\nGIFTING"), ("leaf", "SOFT\nCOTTON"), ("hanger", "EASY\nFITS")],
          "DELIVERED IN 1–2 DAYS", "ACROSS THE UAE.", mh=1150, mcx=810, seed=4)
# 14 Reel: Ramadan teaser
full("14", 3975, "SOMETHING’S COMING\nFOR THE HOLIDAYS", fy=0.4, dark=0.22)
# 15 Static: totes
S.wave("15", "Totes/IMG_2740", (0.5, 0.5), "CARRY THE", "Print", "Quilted totes\nand wash bags.\nGift-ready.", TAG)
# 16 Carousel: the Ramadan edit
S.arch("16", [K + "Zypher Long Kaftan", K + "Serena Kaftan Dress", K + "Soleia Kaftan Dress"], "THE HOLIDAY EDIT", "KAFTANS FOR BRUNCH, BEACH AND NYE", TAG, cta="SWIPE")
# 17 Reel: Ramadan launch
full("17", 3955, "THE HOLIDAY EDIT\nIS HERE", fy=0.38)
# 18 Static: delivery (no discount - discounts were removed from the ads on the client's side)
S.offer("18", K + "Zypher Long Kaftan", "ORDER WITHOUT\nTHE WORRY.", "FREE", "UAE DELIVERY\nOVER AED 400", None,
        ["Cash on delivery available", "Delivered in 1–2 days across the UAE"], mh=1020, mcx=880, big_size=330)
# 19 Reel: it's here
full("19", A + "000A3883", "IT’S HERE", "DELIVERED IN 1–2 DAYS ACROSS THE UAE", fy=0.45)
# 20 Carousel: gift guide
S.arch("20", [K + "Serena Kaftan Dress1", K + "Breeza Long Kftan", D + "1_263"], "WHO ARE YOU GIFTING?", "FOR MUM  ·  FOR YOUR SISTER  ·  FOR YOU", TAG, cta="SWIPE")

tw_, th = 360, 450
SH = Image.new("RGB", (3 * tw_ + 8, 7 * th + 24), (255, 255, 255))
for k, n in enumerate(range(20, 0, -1)):
    SH.paste(Image.open(f"{S.OUT}/{n:02d}.jpg").resize((tw_, th), Image.LANCZOS), ((k % 3) * (tw_ + 4), (k // 3) * (th + 4)))
SH.save(os.path.join(HERE, "grid_preview.jpg"), quality=88)
print("done")
