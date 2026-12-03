"""Two Élan carousels from the site shoot, 1080x1350, in the manner of the references the client sent
(one idea per slide, thin caps title, two or three short lines). Run: /usr/bin/python3 site_carousels.py"""
exec(open("vay_grid.py", encoding="utf-8").read().split("# ---------- the plan ----------")[0])
from site_lib import grab, expose
def warmify(im, k=0.3):
    a = np.asarray(im).astype(np.float32); l = (a @ np.array([.2126, .7152, .0722], np.float32)) / 255
    return Image.fromarray((a * (1 - k) + ladder(l) * k).clip(0, 255).astype(np.uint8))
def pic(n, t, focus=(0.5, 0.5), zoom=1.0, ev=1.0, k=0.3, blur=0, sat=0.8):
    im = cover(grab(n, t), (W, H), focus, zoom)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    return warmify(expose(im, ev, sat), k)
def veil(im, top=0.0, bottom=0.0, mid=0.0, col=(45, 36, 27)):
    y = np.linspace(0, 1, H); a = np.maximum(top * ((0.42 - y) / 0.42).clip(0, 1) ** 1.1, bottom * ((y - 0.5) / 0.5).clip(0, 1) ** 1.1)
    a = np.maximum(a, mid)
    return Image.composite(Image.new("RGB", im.size, col), im, Image.fromarray((np.repeat(a[:, None], W, 1) * 255).astype(np.uint8)))
def line(im, x, y, text, size, col=CREAM, wt=300, track=0.04, al="m"):
    d = ImageDraw.Draw(im); f = mont(size, wt); tr = size * track; w = sum(d.textlength(c, font=f) for c in text) + tr * (len(text) - 1)
    tracked(d, (x if al == "l" else x - w if al == "r" else x - w / 2, y), text, f, col, tr, anchor="l")
def lines(im, y, text, size=34, col=CREAM, wt=400, lead=1.42, x=W / 2, al="m", track=0.01):
    for t in text.split("\n"): line(im, x, y, t, size, col, wt, track, al); y += size * lead
def strip(im, right, col=CREAM):
    d = ImageDraw.Draw(im); mark(im, WORD, 125, 62, 110, col); f = mont(20, 500); w = sum(d.textlength(c, font=f) for c in right) + 3 * (len(right) - 1)
    d.line((200, 80, W - 70 - w - 24, 80), fill=col, width=1); tracked(d, (W - 70 - w, 68), right, f, col, 3, anchor="l")
def out(im, name): im.save(f"carousels/{name}.jpg", quality=94, subsampling=0)

# A. Coming soon: curiosity first, nothing fully shown
a1 = veil(pic(463, 1.0, (0.5, 0.36), 1.0), top=0.55, bottom=0.7)
line(a1, 64, 96, "COMING", 88, al="l"); line(a1, W - 64, 96, "SOON", 88, al="r"); lines(a1, 1170, "You’re not meant\nto see it yet.", 38, x=64, al="l"); out(a1, "a1")
a2 = pic(462, 4.3, (0.5, 0.45), 1.0)
for box in ((190, 780, 480, 900), (640, 90, 830, 560)):            # the drawing's title blocks stay unreadable
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle(box, fill=255); a2 = Image.composite(a2.filter(ImageFilter.GaussianBlur(9)), a2, m.filter(ImageFilter.GaussianBlur(16)))
a2 = veil(a2, top=0.62, bottom=0.55)
line(a2, W / 2, 96, "THE PLAN", 84); lines(a2, 1130, "Every wall drawn.\nEvery corner questioned.", 36); out(a2, "a2")
a3 = veil(pic(428, 2.9, (0.5, 0.42), 1.0, ev=0.75, k=0.5, sat=0.5), top=0.45, bottom=0.55)
line(a3, W / 2, 96, "THE HANDS", 84); lines(a3, 1130, "Shaped slowly.\nFinished by hand.", 36); out(a3, "a3")
a4 = veil(pic(471, 7, (0.5, 0.45), 1.0, ev=1.1), top=0.3, bottom=0.35)
line(a4, W / 2, 96, "THE HAIR", 84); lines(a4, 1130, "Long. Soft.\nChosen with care.", 36); out(a4, "a4")
a5 = veil(pic(479, 1.2, (0.5, 0.42), 1.0, ev=0.7, k=0.75, blur=22), mid=0.22)
mark(a5, LOCK, W / 2, 430, 430, CREAM); lines(a5, 150, "Hair. Nails. Beauty.\nAll in one place.", 34); line(a5, W / 2, 1180, "COMING SOON", 32, wt=400, track=0.14); out(a5, "a5")

# B. The founder, once, in her own words (from the recorded take of 'Why Élan')
b1 = veil(pic(449, 2.9, (0.5, 0.36), 1.0, ev=1.2, k=0.14, sat=0.84), bottom=0.6)
lines(b1, 1130, "Founder of Élan\nby Nickelloh", 34, x=64, al="l"); line(b1, W - 64, 1135, "NICKELLOH", 76, al="r"); out(b1, "b1")
b2 = veil(pic(457, 3.2, (0.5, 0.4), 1.0, sat=0.7), top=0.35, bottom=0.75); strip(b2, "NICKELLOH")
lines(b2, 1010, "“A name had to do more\nthan sound beautiful.\nIt had to describe a feeling.”", 46, x=64, al="l", wt=400); out(b2, "b2")
b3 = veil(pic(472, 4.2, (0.5, 0.56), 1.0, ev=1.1, k=0.4), top=0.3, bottom=0.8); strip(b3, "NICKELLOH")
lines(b3, 960, "“That moment when a woman\nleaves, shoulders back, and\nwalks into the room like it\nwas waiting for her.”", 46, x=64, al="l", wt=400); out(b3, "b3")
b4 = veil(pic(440, 2.0, (0.5, 0.5), 1.0, blur=9), mid=0.28); strip(b4, "NICKELLOH")
for i, t in enumerate(["“YOU CAN’T FAKE IT,", "AND YOU CAN’T", "RUSH IT.”"]): line(b4, W / 2, 540 + i * 92, t, 68)
out(b4, "b4")
b5 = veil(pic(452, 3.6, (0.5, 0.4), 1.0, k=0.35, sat=0.7), top=0.6, bottom=0.8, mid=0.1); strip(b5, "NICKELLOH")
mark(b5, MONO, W / 2, 250, 250, CREAM); lines(b5, 1120, "“But you can create\nthe space for it.”", 46, wt=400); out(b5, "b5")
S = Image.new("RGB", (5 * 436, 2 * 544), "white")
for r, c in enumerate("ab"):
    for i in range(5): S.paste(Image.open(f"carousels/{c}{i + 1}.jpg").resize((432, 540), Image.LANCZOS), (i * 436, r * 544))
S.save("check_carousels.jpg", quality=90)
