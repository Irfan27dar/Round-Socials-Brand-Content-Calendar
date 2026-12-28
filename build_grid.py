"""Build the content-plan page (grids/content-grids.html) from the planning workbook.
Months are discovered from tab names: '<Brand> <Mon> posts' and '<Brand> <Mon> stories'.
Run: uv run --with openpyxl python build_grid.py"""
import json, re, os, datetime as dt
from openpyxl import load_workbook

WORKBOOK = "Content_Planning_Dec_2026.xlsx"
wb = load_workbook(WORKBOOK)
# handle, display name, niche, tab prefix, image folder, palette
H = [
    ("the_aurique", "Aurique", "Skincare", "Aurique", "aurique",
     dict(dark="#0C5158", mid="#4A918B", light="#FAF8F5", accent="#D8B868", font="'Rosario', Georgia, serif", caps=0)),
    ("mea.beauty.lounge", "mea Beauty Lounge", "Boutique salon", "mea", "mea",
     dict(dark="#534F48", mid="#647C76", light="#F7F5F4", accent="#C6CBC7", font="'Cormorant Garamond', Georgia, serif", caps=0)),
    ("floareauae", "Floarea", "Luxury flowers", "Floarea", "floarea",
     dict(dark="#3A0F16", mid="#7A1F2B", light="#F6EDE8", accent="#D9A7A0", font="'Playfair Display', Georgia, serif", caps=0)),
    ("floarea.events", "Floarea Events", "Weddings, parties, corporate", "Floarea Events", "floarea-events",
     dict(dark="#26302A", mid="#7F8E79", light="#F5F1EA", accent="#C9A66B", font="'Playfair Display', Georgia, serif", caps=0)),
    ("kyshmyshdubai", "Kyshmysh", "Printed cotton womenswear", "Kyshmysh", "kyshmysh",
     dict(dark="#232323", mid="#B8860B", light="#FAF4EA", accent="#D9467A", font="'Jost', 'Helvetica Neue', sans-serif", caps=0)),
    ("empress.balinese.massage", "Empress Balinese Massage", "Home massage", "Empress", "empress",
     dict(dark="#2E2422", mid="#CBA590", light="#F8F1EA", accent="#F0D3CA", font="'Bodoni Moda', Georgia, serif", caps=0)),
    ("elanbynickelloh", "Élan by Nickelloh", "Luxury beauty salon, pre-launch", "Élan", "elan",
     dict(dark="#2D2B23", mid="#917A4A", light="#F2EEE6", accent="#C1642F", font="'Montserrat', 'Helvetica Neue', sans-serif", caps=1)),
    ("thecleanfreak.ae", "Clean Freak", "Window and sofa cleaning", "Clean Freak", "cleanfreak",
     dict(dark="#0073BC", mid="#4F9FD0", light="#F3F8FC", accent="#F58D1C", font="'Montserrat', 'Helvetica Neue', sans-serif", caps=0)),
    ("element6.cc", "elementsix", "Carbon and ESG consultancy", "elementsix", "elementsix",
     dict(dark="#0F3D33", mid="#1E8C8A", light="#F3F6F4", accent="#73CDAB", font="'Montserrat', 'Helvetica Neue', sans-serif", caps=0)),
    ("roundsocial", "Round Social", "Digital agency, our own account", "Round Social", "roundsocial",
     dict(dark="#0B0B0B", mid="#EB641D", light="#FFF7F0", accent="#FFD23F", font="'Satoshi', 'Helvetica Neue', sans-serif", caps=0)),
]
# Paused clients: left off the calendar, nothing deleted (workbook tabs, artwork, comments and edits all stay). Remove a handle here and rebuild to bring it back.
HIDDEN = {"kyshmyshdubai", "empress.balinese.massage", "mea.beauty.lounge", "element6.cc"}  # empress: back on the calendar from January 2027 (user, 28 Dec 2026), added by jan-2027/ebm.py; stays here so its old December workbook drafts stay off. mea: ads only, not social media (user, 5 Dec 2026); element6: removed by user 11 Dec 2026
FIRST_MONTH = "2026-12"
# Story direction (goal, frames, sticker, how to post, tip): story-direction/out_<handle>.json, keyed "<YYYY-MM>_<handle>_sNN"
import glob
DIRS = {}
for _f in glob.glob("story-direction/out_*.json"):
    DIRS.update(json.load(open(_f)))  # image folders for this month have no suffix; later months use '<folder>-YYYY-MM'


def refs(s):
    out = []
    for part in (s or "").split(" ; "):
        m = re.match(r"(https?://\S+)\s*(?:\((.*)\))?\s*$", part.strip())
        if m:
            out.append({"u": m.group(1), "t": m.group(2) or "open"})
    return out


months = {}
for handle, name, niche, prefix, folder, pal in H:
    if handle in HIDDEN:
        continue
    for sheet in wb.sheetnames:
        m = re.match(rf"^{re.escape(prefix)} ([A-Z][a-z]{{2}}) posts$", sheet)
        if not m:
            continue
        s = wb[sheet]
        h = [c.value for c in s[1]]
        g = lambda r, k: s.cell(r, h.index(k) + 1).value
        posts, key = [], None
        for r in range(2, s.max_row + 1):
            d = dt.date.fromisoformat(g(r, "Publish date"))
            key = key or d.strftime("%Y-%m")
            n = g(r, "Post #")
            p = {"n": n, "iso": d.isoformat(), "d": d.strftime("%a %-d %b"), "f": g(r, "Format"), "p": g(r, "Pillar"),
                 "c": g(r, "Concept"), "h": g(r, "On-screen text / headline"), "cap": g(r, "Caption draft"),
                 "ig": refs(g(r, "Instagram reference")), "pin": refs(g(r, "Pinterest reference")), "shoot": g(r, "Needs shoot?"),
                 "collab": ("Collab" in (g(r, "Account") or "")) if "Account" in h else False}
            img = f"{folder if key == FIRST_MONTH else folder + '-' + key}/{n:02d}.jpg"
            if os.path.exists("grids/" + img):
                p["img"] = img
            sdir = os.path.dirname(img) + "-slides"  # designed carousel slides: <folder>-slides/NN-1.jpg …
            sl = [f"{sdir}/{n:02d}-{i}.jpg" for i in range(1, 21) if os.path.exists(f"grids/{sdir}/{n:02d}-{i}.jpg")]
            if p["f"] == "Carousel" and len(sl) > 1 and sl[-1].endswith(f"-{len(sl)}.jpg"):  # only complete sets
                p["slides"] = sl
            rv = f"{os.path.dirname(img)}-reels/{n:02d}.mp4"  # finished reels that ship with the page: <folder>-reels/NN.mp4
            if p["f"] == "Reel" and os.path.exists("grids/" + rv):
                p["vid"] = rv
            posts.append(p)
        stories = []
        st = f"{prefix} {m.group(1)} stories"
        if st in wb.sheetnames:
            t = wb[st]
            th = [c.value for c in t[1]]
            for r in range(2, t.max_row + 1):
                st_ = {"iso": t.cell(r, th.index("Date") + 1).value, "t": t.cell(r, th.index("Type") + 1).value,
                       "w": t.cell(r, th.index("What it is") + 1).value}
                simg = f"{folder if key == FIRST_MONTH else folder + '-' + key}-stories/{r - 1:02d}.jpg"
                if os.path.exists("grids/" + simg):
                    st_["img"] = simg
                if os.path.exists("grids/" + simg[:-4] + ".mp4"):  # video story: <folder>-stories/NN.mp4, jpg is its poster
                    st_["vid"] = simg[:-4] + ".mp4"
                d_ = DIRS.get(f"{key}_{handle}_s{len(stories) + 1:02d}")
                if d_:
                    st_["dir"] = d_
                stories.append(st_)
        label = dt.date.fromisoformat(key + "-01").strftime("%B %Y")
        months.setdefault(key, {"key": key, "label": label, "brands": []})["brands"].append(
            {"handle": handle, "name": name, "niche": niche, "pal": pal, "posts": posts, "stories": stories})

out = [months[k] for k in sorted(months)]
last = dt.date.fromisoformat(out[-1]["key"] + "-01")
nxt = (last.replace(day=28) + dt.timedelta(days=5)).replace(day=1)
out.append({"key": nxt.strftime("%Y-%m"), "label": nxt.strftime("%B %Y"), "brands": []})  # next month, not planned yet

# KEEP_DATA=1: reuse the posts/stories data already in grids/content-grids.html instead of the workbook, so a template or
# ads change can ship without publishing teammates' unfinished workbook edits.
if os.environ.get("KEEP_DATA"):
    _s = open("grids/content-grids.html").read(); _i = _s.index("const MONTHS=") + len("const MONTHS=")
    out = json.JSONDecoder().raw_decode(_s[_i:])[0]
# Ad creatives tab (ads-only clients): ads.json from ads.py, palettes from H.
_pal = {h: pal for h, _n, _ni, _sh, _f, pal in H}
ads = json.load(open("ads.json")) if os.path.exists("ads.json") else []
for _a in ads:
    _a["pal"] = _pal[_a["handle"]]
os.makedirs("grids", exist_ok=True)
tpl = open("grid_template.html").read()
page = tpl.replace("/*DATA*/", json.dumps(out, ensure_ascii=False)).replace("/*ADS*/", json.dumps(ads, ensure_ascii=False))
open("grids/content-grids.html", "w").write(page)
# Stand-alone copy for static hosting (GitHub Pages etc.). Status, owners and comments only work inside Claude.
note = '<p class="viewonly" style="margin:0 0 16px;font:700 12px var(--mono);letter-spacing:.05em;text-transform:uppercase;color:var(--fg);background:var(--chip);border:2px solid var(--ink);border-radius:999px;padding:8px 14px;display:inline-block">View only. To edit, comment or change status, open the <a href="https://claude.ai/artifact/XbTBMyXWMMZbrC9PeBaeob" style="color:inherit">team page in Claude</a>.</p>'
static_page = page.replace('<p class="lede" id="lede"></p>', note + '<p class="lede" id="lede"></p>', 1)
open("grids/index.html", "w").write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style></head><body>' + static_page + "</body></html>")
# Team build for Vercel: same page, saving through Supabase with team sign-in (team_shim.html).
cfg = json.load(open("supabase/config.json")) if os.path.exists("supabase/config.json") else {"url": "https://YOUR-PROJECT.supabase.co", "key": "YOUR-PUBLISHABLE-KEY"}
shim = open("team_shim.html").read().replace("/*SBCFG*/", json.dumps(cfg))
team = page.replace("'/_blob/'+e.img", "window.BLOB+e.img").replace(
    "text:'Loading status and comments…'", "text:window.__signedIn?'Loading status and comments…':'Sign in at the top of the page to see status, owners and comments.'").replace(
    '<p class="lede" id="lede"></p>', '<div id="authbar"></div><p class="lede" id="lede"></p>', 1)
assert team.count("window.BLOB+e.img") == 2 and "authbar" in team
open("grids/team.html", "w").write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Round Social content plan</title><link rel="icon" href="brand/round-logo.png"><style>body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style></head><body>' + shim + team + "</body></html>")
print([(m["label"], len(m["brands"]), sum(len(b["posts"]) for b in m["brands"]), sum(len(b["stories"]) for b in m["brands"])) for m in out])
