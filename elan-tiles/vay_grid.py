"""Élan December 2026 grid, rebuilt on the VAY Beauty (@vaybeauty.uae) method: every tile is a photo or a
texture (no flat colour cards), everything sits in one warm hue band, light and dark tiles alternate.
Run from this folder: /usr/bin/python3 vay_grid.py   -> tiles-vay/NN.jpg, vay_grid_preview.jpg, ../elan-vay/index.html
"""
import os, json, base64, io, html
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

exec(open("make_tiles.py").read().split("\ntypo(1,")[0])   # helpers + logo masks from the approved tile script
OUT = "tiles-vay"; os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)

# ---------- grade: one warm tonal ladder, Oak shadows -> Sand mids -> Cream highlights ----------
STOPS = [(0.0, (45, 43, 35)), (0.30, (96, 72, 48)), (0.55, (160, 124, 84)), (0.80, (216, 198, 170)), (1.0, (242, 238, 230))]
def ladder(v):
    xs = [s[0] for s in STOPS]
    return np.stack([np.interp(v, xs, [s[1][c] for s in STOPS]) for c in range(3)], -1)

def tone(im, k=0.5, gamma=1.0, lo=0.0, hi=1.0):
    """k = how far the picture is pulled onto the ladder (0 = untouched, 1 = duotone)."""
    a = np.asarray(im).astype(np.float32) / 255
    lum = (a @ np.array([.2126, .7152, .0722], dtype=np.float32))
    p2, p98 = np.percentile(lum, [1, 99]); v = ((lum - p2) / max(1e-3, p98 - p2)).clip(0, 1) ** gamma
    v = lo + v * (hi - lo)
    grad = ladder(v) / 255
    # original, rescaled to the same luminance, cools removed, warmed
    scale = (v / np.maximum(lum, 1e-3))[..., None]; o = (a * scale)
    o = o * np.array([1.04, 1.0, 0.92]); mean = o.mean(2, keepdims=True); o = mean + (o - mean) * 0.85
    out = grad * k + o.clip(0, 1) * (1 - k)
    return Image.fromarray((out.clip(0, 1) * 255).astype(np.uint8))

def fade(im, col, amt=0.85, start=0.5, top=0.0):
    h = im.height; y = np.linspace(0, 1, h); al = amt * ((y - start) / (1 - start)).clip(0, 1) ** 1.3
    if top: al = np.maximum(al, top * ((0.3 - y) / 0.3).clip(0, 1) ** 1.3)
    m = Image.fromarray((np.repeat(al[:, None], im.width, 1) * 255).astype(np.uint8))
    return Image.composite(Image.new("RGB", im.size, col), im, m)

# ---------- textures (stand-ins for shot material: silk, plaster, sand, leaf shadow) ----------
def noise(scale, seed):
    r = np.random.default_rng(seed).random((H // scale + 2, W // scale + 2)).astype(np.float32)
    return np.asarray(Image.fromarray((r * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
def grain(v, amt=0.018, seed=1): return v + (np.random.default_rng(seed).random(v.shape) - .5) * amt * 2
Y, X = np.mgrid[0:H, 0:W].astype(np.float32); Xn, Yn = X / W, Y / H

def silk(seed, lo, hi, ang=0.9, freq=9.0):
    n = noise(260, seed); n2 = noise(120, seed + 1)
    ph = freq * (Xn * np.cos(ang) + Yn * np.sin(ang)) + 2.6 * n + 0.8 * n2
    v = 0.5 + 0.5 * np.sin(ph); v = v ** 1.4 * 0.75 + 0.25 * noise(400, seed + 2)
    return ladder(grain(lo + v * (hi - lo)).clip(0, 1))
def plaster(seed, lo, hi, pool=(0.3, 0.25)):
    v = 0.55 * noise(300, seed) + 0.25 * noise(60, seed + 1) + 0.2 * noise(14, seed + 2)
    d = np.sqrt((Xn - pool[0]) ** 2 + ((Yn - pool[1]) * 1.25) ** 2); v = v * 0.45 + 0.55 * (1 - d / 1.1).clip(0, 1)
    return ladder(grain(lo + v * (hi - lo), 0.03).clip(0, 1))
def sand(seed, lo, hi):
    n = noise(220, seed)
    v = 0.5 + 0.5 * np.sin(Yn * 46 + Xn * 9 + 7 * n); v = 0.6 * v + 0.4 * (1 - Yn * 0.7)
    return ladder(grain(lo + v * (hi - lo), 0.03).clip(0, 1))
def leafshadow(seed, lo, hi):
    base = plaster(seed, lo, hi, pool=(0.6, 0.35)).astype(np.float32)
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); r = np.random.default_rng(seed)
    for b in range(3):
        x0, y0 = r.uniform(-100, 300), r.uniform(200, 1300); ang = r.uniform(-0.9, -0.2)
        for i in range(11):
            t = i * 95; cx, cy = x0 + t * np.cos(ang), y0 + t * np.sin(ang)
            for side in (-1, 1):
                leaf = Image.new("L", (240, 90), 0); ImageDraw.Draw(leaf).ellipse((0, 0, 240, 90), fill=255)
                leaf = leaf.rotate(np.degrees(-ang) + side * 55 + r.uniform(-12, 12), expand=True)
                m.paste(255, (int(cx - leaf.width / 2 + side * 60), int(cy - leaf.height / 2 + side * 70)), leaf)
        d.line((x0, y0, x0 + 1100 * np.cos(ang), y0 + 1100 * np.sin(ang)), fill=255, width=10)
    sh = np.asarray(m.filter(ImageFilter.GaussianBlur(26))).astype(np.float32)[..., None] / 255
    oak = np.array(STOPS[1][1], dtype=np.float32)
    return base * (1 - 0.42 * sh) + oak * 0.42 * sh
def tex(arr): return Image.fromarray(np.asarray(arr).clip(0, 255).astype(np.uint8))

# ---------- type ----------
def header(im, col):
    """Micro header on every tile: real wordmark, hairline, season. Borrowed from VAY's 'VAY BEAUTY ---- 2026/27'."""
    d = ImageDraw.Draw(im); mark(im, WORD, 70 + 55, 62, 110, col)
    d.line((200, 80, W - 190, 80), fill=col, width=1); tracked(d, (W - 118, 68), "2026/27", mont(20, 500), col, 3)
def headline(im, head, sub, col, y=None, size=58, bottom=True):
    d = ImageDraw.Draw(im)
    if bottom:
        y0, _ = caps(d, W / 2, H - (190 if sub else 130), head, size, col, bottom=True, lead=1.42, track=size * 0.16, wt=400)
        if sub: caps(d, W / 2, H - 150, sub, 22, col, track=6, wt=500)
    else:
        _, y1 = caps(d, W / 2, y, head, size, col, lead=1.42, track=size * 0.16, wt=400)
        if sub: d.line((W / 2 - 36, y1 + 26, W / 2 + 36, y1 + 26), fill=col, width=2); caps(d, W / 2, y1 + 60, sub, 22, col, track=6, wt=500)

def lift(im, orig, face, amt=0.9, rx=0.17, ry=0.14):
    """Keep Nickelloh's skin natural: inside a soft mask over the face the grade is taken off and the
    original photo shows through (user rule: never a dark face, never a washed-out one, blurred or not)."""
    if not face: return im
    g = np.exp(-(((Xn - face[0]) / rx) ** 2 + ((Yn - face[1]) / ry) ** 2))[..., None] ** 0.7 * min(amt, 1.0)
    a = np.asarray(im).astype(np.float32); o = np.asarray(orig).astype(np.float32)
    return Image.fromarray((a * (1 - g) + o * g).clip(0, 255).astype(np.uint8))

def soft(img, focus=(0.5, 0.5), zoom=1.0, r=40, k=0.5, lo=0.0, hi=1.0, gamma=1.0, motion=0, face=None, amt=0.6):
    """Out-of-focus background for the 'coming soon' tiles: the picture is there, but you cannot quite see it yet."""
    im = cover(img, (W, H), focus, zoom)
    if motion: im = im.resize((max(2, W // motion), H), Image.BILINEAR).resize((W, H), Image.BICUBIC)
    im = im.filter(ImageFilter.GaussianBlur(r)); im = lift(tone(im, k, gamma=gamma, lo=lo, hi=hi), im, face, amt, 0.2, 0.17)
    return grain(np.asarray(im).astype(np.float32) / 255, 0.012) * 255

def P(n, img, head, sub=None, focus=(0.5, 0.3), zoom=1.0, dark=False, k=0.45, g=None, spot=None, blur=0, face=None, amt=0.6):
    im = cover(img, (W, H), focus, zoom)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if dark and spot:   # low-key tile that keeps the face bright: light the face, let the room fall away
        im = lift(tone(im, k, gamma=0.95, hi=0.96), im, face or spot, amt); d = np.sqrt(((Xn - spot[0]) / 0.42) ** 2 + ((Yn - spot[1]) / 0.34) ** 2)
        m = (0.5 + 0.5 * np.exp(-d ** 2 * 0.9))[..., None]
        im = Image.fromarray((np.asarray(im) * m + np.array(OAK) * (1 - m) * 0.55).clip(0, 255).astype(np.uint8))
        im = fade(im, OAK, 0.9, 0.5, top=0.25); hc = CREAM
    elif dark: im = fade(tone(im, k, gamma=g or 1.25, hi=0.86 if not g else 0.72), OAK, 0.92, 0.42, top=0.45); hc = CREAM
    else: im = fade(lift(tone(im, k, gamma=0.9, lo=0.16), im, face, amt, *((0.22, 0.19) if blur else (0.17, 0.14))), (52, 44, 34), 0.93, 0.44); hc = OAK
    header(im, hc); headline(im, head, sub, CREAM); save(im, n)
def T(n, arr, head, sub=None, col=CREAM, lock=False, size=58):
    im = tex(arr); header(im, col)
    if lock: y = mark(im, LOCK, W / 2, 400, 400, col); headline(im, head, sub, col, y=y + 80, size=40, bottom=False)
    else:
        lines = head.count("\n") + 1; headline(im, head, sub, col, y=H / 2 - lines * size * 0.71 - (30 if sub else 0), size=size, bottom=False)
    save(im, n)
def scattered(n, arr, words, col):
    """VAY's poetic layout: one phrase broken across the tile in small type."""
    im = tex(arr); header(im, col); d = ImageDraw.Draw(im); f = mont(34, 400)
    for (x, y, t) in words: tracked(d, (x, y), t.upper(), f, col, 7, anchor="l")
    mark(im, MONO, W / 2, H - 170, 70, col); save(im, n)

# ---------- the plan ----------
IG = "https://www.instagram.com/"
REF = {"coming": ("VAY logo on stone, 'coming soon'", IG + "vaybeauty.uae/"), "nails": ("VAY 'New Year's nail trends' carousel", IG + "p/DgXLFRxjR2U/"),
       "pause": ("VAY 'Meet The Pause' carousel", IG + "p/DgKPVS6jWUo/"), "bts": ("VAY 'Behind the scenes' reel", IG + "reel/DgPMXqLtS28/"),
       "journey": ("VAY 'It started with an idea' reel", IG + "reel/DgcBESJNC8B/"), "founder": ("VAY founder tiles 'Valeriya' / 'What is VAY?'", IG + "vaybeauty.uae/"),
       "manifesto": ("VAY 'Beauty as a way back to yourself'", IG + "vaybeauty.uae/"), "services": ("VAY 'Our services' / 'Beauty rituals'", IG + "vaybeauty.uae/"),
       "details": ("VAY 'The details matter.' carousel", IG + "vaybeauty.uae/"), "hiring": ("VAY 'VAY is hiring'", IG + "vaybeauty.uae/"),
       "brands": ("VAY 'Brands' carousel", IG + "vaybeauty.uae/"), "event": ("VAY 'An evening with Peng Partners' (their one B&W tile)", IG + "vaybeauty.uae/")}
KW = "\n\nÉlan by Nickelloh · luxury beauty salon Dubai · hair · nails · makeup · bridal glam · coming soon"
# n, date, format, pillar, value, headline, sub, visual direction, caption, asset status, vay ref
POSTS = [
 (1, "Fri 4 Dec", "Static", "Brand", "Light", "Coming soon", "Dubai · 2027", "Lockup over the reception render thrown fully out of focus: warm light and shapes, nothing readable. The first hint that there is a space.",
  "A luxury beauty salon in Dubai, coming soon.\nÉlan by Nickelloh. Where elegance meets extravagance.", "Design ready (blurred render)", "coming"),
 (2, "Sat 5 Dec", "Reel", "Looks", "Dark", "Red lip\nglam", "The first look", "Existing Teaser 1 (Red Lip Glam). Cover frame graded onto the warm ladder so the red lip is the only strong colour.",
  "Red lip glam makeup, start to finish.\nBare skin to the finished look in fifteen seconds.", "Edit ready (Teaser 1)", "bts"),
 (3, "Mon 7 Dec", "Reel", "Founder", "Light", "Meet the\nfounder", "The woman behind Élan", "Existing reel 'The Standard Part 1'. Cover is her portrait out of focus, so the grid asks who she is and the reel answers.",
  "Meet Nickelloh Ferguson, founder of Élan, a luxury beauty salon coming to Dubai.\n\"I've sat in the best chairs in the world. And I still saw what was missing.\"", "Edit ready", "founder"),
 (4, "Tue 8 Dec", "Carousel", "Brand", "Dark", "Opulence.\nIndulgence.\nElegance.", "Three words. Swipe.", "Four slides on dark oak plaster: cover, then one word per slide with one line on what it means in the chair.",
  "What a luxury beauty salon should feel like: opulence, indulgence, elegance.\nThree words we built Élan around.", "Design; copy for approval", "manifesto"),
 (5, "Thu 10 Dec", "Reel", "Founder", "Light", "Why Élan", "In her words", "Founder reel 3 'Why Élan' (interview take 90.2 to 112.0s), same series treatment as reels 1 and 2.",
  "Why Nickelloh built Élan, a luxury beauty salon in Dubai.\nThe answer is shorter than you'd think.", "To edit from existing footage", "founder"),
 (6, "Fri 11 Dec", "Carousel", "Expert tips", "Dark", "Skin\nbefore glam", "Five steps. Save this.", "Macro application frame as cover, then five text slides on sand and cream textures. Steps to come from Nickelloh.",
  "How to prep skin before makeup: five steps from the artists at Élan.\nSave it for your next event.", "Cover ready; steps from founder", "services"),
 (7, "Sun 13 Dec", "Static", "Brand", "Light", "", "", "The tagline in small type over a motion-blurred frame of the founder in the white suit: movement and light, no detail.",
  "Where elegance meets extravagance.\nA luxury beauty salon, coming soon to Dubai.", "Design ready (blurred still)", "manifesto"),
 (8, "Mon 14 Dec", "Reel", "Looks", "Dark", "Bridal\nglow", "Soft, lit from within", "Existing Teaser 2 (Bridal Glow, r10 cut).",
  "Bridal makeup in Dubai: a soft glow that lasts through the last dance.\nWatch the look come together.", "Edit ready (Teaser 2)", "bts"),
 (9, "Wed 16 Dec", "Reel", "Founder", "Light", "Five things\nI live by", None, "Existing reel 2 'Five Things I Live By'.",
  "Five rules a Dubai beauty founder lives by.\nNumber four is the one people skip.", "Edit ready", "founder"),
 (10, "Thu 17 Dec", "Carousel", "Details", "Dark", "The details\nmatter", "Inside the kit", "Flat-lay of brushes, palettes and tools on dark stone or wood with one hard shadow. Six slides, one tool each.",
  "Inside the glam kit at Élan, a luxury beauty salon in Dubai.\nEvery brush has one job.", "To shoot (kit flat-lay)", "details"),
 (11, "Sat 19 Dec", "Carousel", "Founder", "Light", "Who is\nÉlan for?", "Swipe", "Founder portrait cover, then three statement slides ('For the woman who...'). Lines to be approved by Nickelloh.",
  "Who Élan is for: women who want beauty that still looks like them.\nSwipe to see if it's you.", "Cover ready; copy for approval", "founder"),
 (12, "Sun 20 Dec", "Reel", "Process", "Dark", "Behind\nthe brush", "Sound on", "Slow real-time application clips from the client-look footage, natural sound, no music. 10 to 12 seconds.",
  "Makeup application ASMR: the sound of a full glam coming together.\nSound on.", "To edit from existing footage", "bts"),
 (13, "Tue 22 Dec", "Static", "Waiting list", "Light", "Be first\nin the chair", "Join the list · link in bio", "Type on warm plaster with a leaf shadow. Needs a working waiting-list link.",
  "Join the Élan waiting list for a new luxury beauty salon in Dubai.\nFounding guests hear first. Link in bio.", "Design ready; needs link", "coming"),
 (14, "Wed 23 Dec", "Reel", "Founder", "Dark", "On being\nunderestimated", None, "Founder reel 5 (take 3.8 to 32.6s, curtain set-up). Cover graded low and warm.",
  "On being underestimated as a woman building a beauty brand.\nThey did. She built it anyway.", "To edit from existing footage", "founder"),
 (15, "Fri 25 Dec", "Static", "Seasonal", "Light", "A season of\nindulgence", "With love, Élan", "Greeting on cream silk. No red or green: the season is carried by warm light and the word, not by colour.",
  "Festive beauty season in Dubai.\nWishing you a beautiful one, from all of us at Élan.", "Design ready", "manifesto"),
 (16, "Sat 26 Dec", "Carousel", "Trends", "Dark", "New Year's Eve\nglam", "The Élan edit", "Finished-look cover, then five looks (one per slide) with a one-line note each. Uses the existing client looks.",
  "New Year's Eve makeup ideas: five glam looks worth saving.\nWhich one are you wearing into 2027?", "Stills ready; copy to write", "nails"),
 (17, "Mon 28 Dec", "Carousel", "Experience", "Light", "The Élan\nritual", "What to expect", "Four slides on sand texture: arrival, consultation, the chair, the mirror. The arrival slide can use the reception render now; replace the rest with real shots once the space exists.",
  "What to expect from an appointment at Élan, a luxury beauty salon in Dubai.\nFrom the door to the mirror.", "Design; details from client", "pause"),
 (18, "Tue 29 Dec", "Reel", "Journey", "Dark", "2026,\nin the making", None, "Recap from the founder shoot and client-look footage: set-ups, outtakes, the bloopers, the first finished looks.",
  "Building a beauty brand in Dubai: our 2026 behind the scenes.\nThe part you didn't see.", "To edit from existing footage", "journey"),
 (19, "Wed 30 Dec", "Reel", "Founder", "Light", "A letter to\nthe woman I was", None, "Founder reel 6 (take 3.2 to 29.4s).",
  "A letter to my younger self, from a beauty founder in Dubai.\nKeep going. It becomes this.", "To edit from existing footage", "founder"),
 (20, "Thu 31 Dec", "Static", "Brand", "Dark", "2027.\nThe year of Élan.", "Coming soon", "Lockup over the café bar render out of focus, dark. Sits in the centre of the top row, between the two founder tiles.",
  "2027 is the year of Élan, a new luxury beauty salon in Dubai.\nSee you on the other side.", "Design ready", "coming"),
]
EXTRAS = [
 ("E1", "Extra", "Static", "Team", "Light", "Join the\nartists", "Élan is hiring", "Only if the client is recruiting. Type on cream plaster.", "Beauty salon jobs in Dubai: Élan is building its team.", "Needs client go-ahead", "hiring"),
 ("E2", "Extra", "Carousel", "Brands", "Dark", "What we\nwork with", "Good glam starts with good choices", "Product still life in hard sunlight on stone. The one place a product's own colour may break the palette.", "The beauty brands a luxury salon in Dubai trusts.", "To shoot; brand list from founder", "brands"),
 ("E3", "Extra", "Static", "Founder", "Light", "“Founder quote\ngoes here”", "Nickelloh Ferguson", "Portrait with one line pulled from the interviews.", "Words from the founder of Élan by Nickelloh.", "Quote to pick", "founder"),
 ("E4", "Extra", "Reel", "Process", "Dark", "POV: you're\nbuilding a brand", None, "The interview bloopers cut as a light, human reel. VAY's most personal reel is the same idea.", "POV: building a beauty brand in Dubai is not all glam.", "To edit from existing footage", "bts"),
 ("E5", "Extra", "Static", "Location", "Dark", "Find us\n(location)", "Dubai", "Hold until the location is confirmed.", "Élan by Nickelloh location in Dubai.", "Needs location from client", "coming"),
 ("E6", "Extra", "Static", "Looks", "Dark", "The finished\nlook", None, "Single finished-look portrait, eyes open, face centred. Swap in for any reel that slips.", "Soft glam makeup look by Élan, Dubai.", "Still ready", "nails"),
]

REF["space"] = ("VAY 'VAY is coming' parts 1 to 3 (interior renders)", IG + "vaybeauty.uae/")
KW2 = "\n\nÉlan by Nickelloh · luxury beauty salon Dubai · nails · hair · VIP room · coming soon"
RS = "Design render supplied (27 Nov 2025 set)"
SPACE = [
 ("S1", "", "Reel", "Space", "Dark", "Élan is\ncoming", "Part 1 · The arrival", "Reception render, heavily blurred on the cover. Reel = a slow focus pull from blur towards sharp that stops just short, 8 to 10 seconds, ending on the wordmark.",
  "A first look inside Élan, a new luxury beauty salon coming to Dubai.\nThis is where you arrive.", RS + "; reel to build from stills", "space"),
 ("S2", "", "Carousel", "Space", "Light", "From drawing\nto door", "The plan", "The architect's floor plan in Oak line on cream silk, then one slide per area: reception, nails, hair, pedicure lounge, VIP room, café bar.",
  "The floor plan of a luxury beauty salon in Dubai: reception, nails, hair, a pedicure lounge, a VIP room and a café bar.\nSwipe to walk through it.", "Floor plan supplied; slides to design", "space"),
 ("S3", "", "Carousel", "Space", "Dark", "Élan is\ncoming", "Part 2 · The pedicure lounge", "Pedicure lounge render as cover, half in focus: clearer than Part 1, not yet sharp. Part 3 is the first fully sharp view, so the space comes into focus across the three parts.",
  "The pedicure lounge at Élan: two chairs, warm stone, soft light.\nPart two of the space.", RS, "space"),
 ("S4", "", "Reel", "Space", "Light", "Élan is\ncoming", "Part 3 · The VIP room", "VIP room renders (arch niche and vanity), slow push-in and one dissolve between the two angles.",
  "A private VIP room for beauty appointments in Dubai.\nOne door, one guest, no rush.", RS + "; reel to build from stills", "space"),
 ("S5", "", "Carousel", "Space", "Dark", "The\ncafé bar", "Stay a little longer", "Café bar render as cover, then crops of the marble counter, the brass light and the arch.",
  "A café bar inside a beauty salon in Dubai.\nArrive early. Stay after.", RS, "space"),
]
EXTRAS += [
 ("E7", "Extra", "Static", "Space", "Dark", "Take\na seat", "Hair at Élan", "Hair stations render. Spare for the space series.", "Hair styling stations at Élan, a luxury beauty salon in Dubai.", RS, "space"),
 ("E8", "Extra", "Static", "Space", "Light", "Every corner,\nconsidered", None, "Corridor render with the fluted wall and lit shelving.", "Interior details of a luxury beauty salon in Dubai.", RS, "space"),
]
# ---------- site shoot, 26 Nov (Ankit): two carousels and two reels that replace founder portraits ----------
REF.update({"rituals": ("VAY 'Beauty Rituals' carousel", IG + "p/Df377vIDQDj/"), "vsreal": ("VAY 'What people think opening a salon looks like' reel", IG + "reel/DfexVJct75r/"),
            "valeriya": ("VAY 'Valeriya' carousel", IG + "p/DfZLFk6DdZF/"), "site": ("VAY site details reel", IG + "reel/Dbcy6_atkKL/")})
SITE = [
 ("N1", "", "Carousel", "Space", "Dark", "Coming\nsoon", "You're not meant to see it yet", "Five slides from the site shoot: Coming soon, The plan, The hands, The hair, then the lockup over a blurred arch. Her back and hands only, no face.",
  "Something new is coming to Dubai: a luxury beauty salon for hair, nails and beauty.\nYou're not meant to see it yet.", "Ready; copy for client approval", "rituals"),
 ("N2", "", "Carousel", "Founder", "Light", "Nickelloh", "Founder of Élan by Nickelloh", "Five slides: one portrait, then four lines in her own words from the 'Why Élan' recording, over the site. Replaces three separate founder reels.",
  "Meet Nickelloh, founder of Élan, a luxury beauty salon coming to Dubai.\n\"A name had to do more than sound beautiful. It had to describe a feeling.\"", "Ready; copy for client approval", "valeriya"),
 ("N3", "", "Reel", "Space", "Light", "Something\nis coming", "Sound on", "15 second reel cut to the beat: grinder, plaster, floor plan, hair, the pink skirt through the doorway. Opens and closes out of focus.",
  "Inside the build of a new luxury beauty salon in Dubai.\nSomething is coming.", "Reel ready (v1)", "site"),
 ("N4", "", "Reel", "Founder", "Dark", "Opening a salon\nvs reality", "Sound on", "19 second reel: the outfit, the bag, the hair, then a dark card and what it actually looks like. She walks out of the salon small in the frame on the cover.",
  "What people think opening a beauty salon in Dubai looks like, and what it actually looks like.\nWhich part surprised you?", "Reel ready (v1); labels for client approval", "vsreal"),
]
EXTRAS += [("E9", "Extra", "Reel", "Hair", "Dark", "Twelve months\nfor this hair", "Her words", "Nickelloh on site, holding the extensions: 12 months of sourcing. Clip 468 is the cleanest take. Confirm the 'only provider in the UAE' claim before it is used.",
  "Raw human hair extensions in Dubai: twelve months of sourcing, in the founder's words.", "To edit from site footage", "site")]
for e_, k_ in (("E10", 3), ("E11", 5), ("E12", 14), ("E13", 6)):      # moved out of the dated grid: too many founder portraits
    p_ = next(p for p in POSTS if p[0] == k_); EXTRAS.append((e_, "Extra") + p_[2:])
# running order: the space series opens the month; the original 20 keep their order. Light and dark still alternate.
import datetime
ORDER = [("S1", 4), (1, 5), (2, 6), ("S2", 7), ("S3", 8), ("N2", 9), (4, 10), ("N3", 11), ("N1", 12), ("S4", 13), ("S5", 14), (7, 15), (8, 16), (9, 17), (10, 18),
         (11, 19), (12, 20), (13, 22), ("N4", 23), (15, 25), (16, 26), (17, 28), (18, 29), (20, 30), (19, 31)]
def space(n): return Image.open(f"space/r-{n:02d}.jpg").convert("RGB")
def plan_tile(n, head, sub):
    im = tex(silk(15, 0.7, 0.99, ang=0.7, freq=6)); header(im, OAK)
    p = Image.open("space/plan-01.png").convert("L").crop((1755, 330, 3015, 3000))
    hgt = 830; p = p.resize((round(p.width * hgt / p.height), hgt), Image.LANCZOS)
    ink = Image.fromarray((255 - np.asarray(p)).clip(0, 255).astype(np.uint8)).point(lambda v: min(255, int(v * 1.25)))
    im.paste(Image.new("RGB", p.size, OAK), ((W - p.width) // 2, 130), ink)
    headline(im, head, sub, OAK, y=1010, size=46, bottom=False); save(im, n)

# ---------- render ----------
T(1, soft(space(5), (0.45, 0.5), 1.0, r=46, k=0.55, lo=0.5, hi=1.0), "Coming soon", "Dubai · 2027", OAK, lock=True)
P(2, teaser("1_4"), "Red lip\nglam", "The first look", focus=(0.5, 0.36), zoom=1.35, dark=True, k=0.3)
P(3, still(4622), "Meet the\nfounder", "The woman behind Élan", focus=(0.5, 0.3), zoom=1.15, blur=14, face=(0.51, 0.42), amt=1.1)
T(4, plaster(21, 0.02, 0.36, pool=(0.7, 0.2)), "Opulence.\nIndulgence.\nElegance.", "Three words · swipe")
P(5, still(4628), "Why Élan", "In her words", focus=(0.5, 0.25), zoom=1.15, face=(0.47, 0.37))
P(6, teaser("2_2"), "Skin\nbefore glam", "Five steps · save this", focus=(0.5, 0.42), zoom=1.3, dark=True, k=0.4)
from site_lib import grab, expose
def site(n, t, ev=1.0): return expose(grab(n, t), ev)
scattered(7, soft(site(479, 1.2), (0.5, 0.4), 1.0, r=26, k=0.7, lo=0.5, hi=0.98), [(150, 380, "Where"), (300, 470, "elegance"), (520, 600, "meets"), (330, 730, "extravagance")], OAK)
P(8, teaser("2_5"), "Bridal\nglow", "Soft, lit from within", focus=(0.5, 0.32), zoom=1.25, dark=True, k=0.3)
P(9, site(457, 1.6), "Five things\nI live by", focus=(0.5, 0.3), k=0.3)
T(10, leafshadow(41, 0.05, 0.42), "The details\nmatter", "Inside the kit")
P(11, site(436, 2.5), "Who is\nÉlan for?", "Swipe", focus=(0.5, 0.62), k=0.3)
P(12, teaser("1_3"), "Behind\nthe brush", "Sound on", focus=(0.5, 0.38), zoom=1.3, dark=True, k=0.4)
T(13, leafshadow(51, 0.6, 0.97), "Be first\nin the chair", "Join the list · link in bio", OAK)
P(14, still(4605), "On being\nunderestimated", focus=(0.5, 0.3), zoom=1.1, dark=True, k=0.45, spot=(0.47, 0.4), face=(0.44, 0.46), amt=0.9)
T(15, silk(61, 0.66, 0.99, ang=0.5, freq=7), "A season of\nindulgence", "With love, Élan", OAK)
P(16, teaser("1_5"), "New Year's Eve\nglam", "The Élan edit", focus=(0.5, 0.34), zoom=1.3, dark=True, k=0.3)
T(17, sand(71, 0.52, 0.9), "The Élan\nritual", "What to expect", OAK)
P(18, site(476, 6.4), "2026,\nin the making", focus=(0.5, 0.45), dark=True, k=0.5, g=1.1)
P(19, still(4611), "A letter to\nthe woman I was", focus=(0.5, 0.3), zoom=1.0, face=(0.47, 0.28))
T(20, soft(space(14), (0.6, 0.5), 1.0, r=34, k=0.55, hi=0.62, gamma=1.15), "2027. The year of Élan.", "Coming soon", lock=True)
T(21, plaster(91, 0.6, 0.97), "Join the\nartists", "Élan is hiring", OAK)
T(22, leafshadow(92, 0.04, 0.4), "What we\nwork with", "Good glam starts with good choices")
P(23, still(4621), "“Founder quote\ngoes here”", "Nickelloh Ferguson", focus=(0.5, 0.3), zoom=1.15, face=(0.5, 0.47))
P(24, still(4588), "POV: you're\nbuilding a brand", focus=(0.5, 0.33), zoom=1.3, dark=True, k=0.45, spot=(0.45, 0.62), amt=0.9)
T(25, sand(93, 0.02, 0.38), "Find us\n(location)", "Dubai")
P(26, teaser("1_5"), "The finished\nlook", focus=(0.5, 0.36), zoom=1.15, dark=True, k=0.3)

P(27, space(6), "Élan is\ncoming", "Part 1 · The arrival", focus=(0.5, 0.5), dark=True, k=0.5, g=1.1, blur=30)
plan_tile(28, "From drawing\nto door", "The plan")
P(29, space(9), "Élan is\ncoming", "Part 2 · The pedicure lounge", focus=(0.42, 0.5), dark=True, k=0.5, g=1.1, blur=11)
P(30, space(13), "Élan is\ncoming", "Part 3 · The VIP room", focus=(0.6, 0.5), k=0.5)
P(31, space(14), "The\ncafé bar", "Stay a little longer", focus=(0.6, 0.5), dark=True, k=0.5, g=1.1)
P(32, space(10), "Take\na seat", "Hair at Élan", focus=(0.7, 0.5), dark=True, k=0.5, g=1.1)
P(33, space(11), "Every corner,\nconsidered", focus=(0.5, 0.5), k=0.5)
for n_, c_ in ((34, "a1"), (35, "b1")): Image.open(f"carousels/{c_}.jpg").save(f"{OUT}/{n_}.jpg", quality=94)
P(36, site(428, 2.85, 0.8), "Something\nis coming", "Sound on", focus=(0.5, 0.36), k=0.6)
im = fade(cover(site(472, 3.3, 1.5), (W, H), (0.7, 0.835), 1.15), (45, 38, 30), 0.9, 0.5, top=0.35)   # whole-frame exposure only, so her face stays natural
header(im, CREAM); headline(im, "Opening a salon\nvs reality", "Sound on", CREAM); save(im, 37)
P(38, site(471, 2.2), "Twelve months\nfor this hair", "Her words", focus=(0.5, 0.5), dark=True, k=0.4, g=1.0)
TILE = {**{i + 1: i + 1 for i in range(20)}, **{f"E{i + 1}": 21 + i for i in range(6)}, "S1": 27, "S2": 28, "S3": 29, "S4": 30, "S5": 31, "E7": 32, "E8": 33, "N1": 34, "N2": 35, "N3": 36, "N4": 37, "E9": 38, "E10": 3, "E11": 5, "E12": 14, "E13": 6}

# ---------- preview sheet: 3 columns, newest first, as Instagram shows it ----------
tw_, th = 360, 450
seq = [TILE[k] for k, _ in ORDER][::-1]
S = Image.new("RGB", (3 * tw_ + 8, 9 * (th + 4)), (255, 255, 255))
for k_, n in enumerate(seq):
    S.paste(Image.open(f"{OUT}/{n:02d}.jpg").resize((tw_, th), Image.LANCZOS), ((k_ % 3) * (tw_ + 4), (k_ // 3) * (th + 4)))
S.save("vay_grid_preview.jpg", quality=88)
E = Image.new("RGB", (len(EXTRAS) * (tw_ + 4), th), (255, 255, 255))
for i, e in enumerate(EXTRAS): E.paste(Image.open(f"{OUT}/{TILE[e[0]]:02d}.jpg").resize((tw_, th), Image.LANCZOS), (i * (tw_ + 4), 0))
E.save("vay_extras_preview.jpg", quality=88)

# ---------- measured tile colours (to prove the grid holds one hue band) ----------
import colorsys
def stats(n):
    a = np.asarray(Image.open(f"{OUT}/{n:02d}.jpg").resize((108, 135))).reshape(-1, 3) / 255.0
    return "#%02X%02X%02X" % tuple(int(v * 255) for v in a.mean(0))
def b64(n, w=540):
    im = Image.open(f"{OUT}/{n:02d}.jpg").resize((w, round(w * 1.25)), Image.LANCZOS); b = io.BytesIO(); im.save(b, "JPEG", quality=80)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
data = []
byid = {p[0]: p for p in POSTS + SPACE + SITE + EXTRAS}
def slides(k):
    if k not in ("N1", "N2"): return []
    o = []
    for i in range(1, 6):
        b = io.BytesIO(); Image.open(f"carousels/{'a' if k == 'N1' else 'b'}{i}.jpg").resize((432, 540), Image.LANCZOS).save(b, "JPEG", quality=80); o.append("data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode())
    return o
def item(p, day=None, serial=None):
    n = TILE[p[0]]; sp = p[10] == "space" or p[0] in ("N1", "N3")
    date = datetime.date(2026, 12, day).strftime("%a ") + f"{day} Dec" if day else "Extra"
    return dict(id=str(serial or p[0]), day=day or 0, date=date, fmt=p[2], pillar=p[3], value=p[4], head=p[5].replace("\n", " ") or "Where elegance meets extravagance", sub=p[6] or "",
                visual=p[7], caption=p[8] + (KW2 if sp else KW), status=p[9], ref=REF[p[10]][0], refurl=REF[p[10]][1], avg=stats(n), img=b64(n), extra=day is None, space=sp, slides=slides(p[0]))
for i_, (k, day) in enumerate(ORDER): data.append(item(byid[k], day, i_ + 1))   # serial = posting order
for e in EXTRAS: data.append(item(e))
os.makedirs("../elan-vay", exist_ok=True)
page = open("../elan-vay/template.html").read().replace("/*DATA*/[]", json.dumps(data, ensure_ascii=False))
open("../elan-vay/index.html", "w").write(page); print("done", len(page) // 1024, "KB")
