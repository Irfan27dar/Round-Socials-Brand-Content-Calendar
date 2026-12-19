"""Round Social January 2027 (rs-jan) into the team calendar.
Adds tab 'Round Social Jan posts' to the workbook, copies covers/slides to grids/roundsocial-2027-01*, and patches ONLY this
brand's January into the published data in grids/content-grids.html. Then: KEEP_DATA=1 python build_grid.py
(never a plain build: the workbook holds teammates' unsaved edits). Run: uv run --with openpyxl --with pillow python rs_jan_calendar.py"""
import json, os, re, glob, shutil, datetime as dt
from PIL import Image
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font
F, TAB, KEY = "Content_Planning_Dec_2026.xlsx", "Round Social Jan posts", "2027-01"
COLS = ["Brand", "Account", "Post #", "Publish date", "Day", "Format", "Pillar", "Concept", "On-screen text / headline",
        "Caption draft", "Instagram reference", "Pinterest reference", "Needs shoot?", "Assigned to", "Due date", "Client status", "Production status"]
X = {  # post: pillar, headline, concept, check before posting
 1: ("Seasonal", "JANUARY. New year. Same orange.", "Big tall orange month name on pink with the model cut out over it, like the Hello October and Monday posts.", "Aurique shoot model: get an OK from the client and the model."),
 2: ("Teach", "UAE dates to plan around in Q1", "Newspaper cover, then January, February and March dates, then 'count back four weeks'.", "Ramadan and Eid dates are expected, subject to moon sighting. Photos: Aurique, Lavash, Floarea, client OK needed."),
 3: ("Culture", "Agency bingo, January edition", "Nine things every agency hears in January, three circled. Asks people to count theirs.", None),
 4: ("Teach", "Five marketing resolutions you'll actually keep", "One small habit per slide over real client photos. Made to be saved.", "Photos: Floarea, Lavash, client OK needed."),
 5: ("Teach", "Ramadan is four weeks away", "One job per week: offer, shoot, Arabic copy, schedule. DM keyword RAMADAN.", "Photos: Biryaniwalla, client OK needed. Someone has to answer the RAMADAN DMs."),
 6: ("Opinion", "\u201cPost more\u201d is not a strategy", "One bold line on yellow, like the 'Marketing isn't magic' post.", None),
 7: ("Client work", "One table. Five posts.", "Five kinds of post from one Biryaniwalla shoot: person, movement, close-up, quiet one, extra.", "Biryaniwalla and the chef in the photo: OK needed. Check the 'Shot by Round Social' credit."),
 8: ("Orange", "They say blue Monday. We only do orange.", "One drink split down the middle, blue on one side and orange on the other.", "Lavash drink, recoloured on purpose: client OK needed."),
 9: ("Culture", "One quick post (the receipt)", "A joke receipt of everything that goes into one post.", "The numbers are made up. The caption says so, keep that line."),
 10: ("Opinion", "Be the brand they screenshot", "The Aurique jar cut out on pink inside screenshot corners.", "Aurique: client OK needed."),
 11: ("Teach", "Interview your agency", "Five questions to ask before you hire an agency. DM keyword ROUND.", "Question four says the client owns the footage and the ad account. Only post if Round Social works that way."),
 12: ("Client work", "Round magazine: the details issue", "Magazine cover parody with Floarea flowers over the title.", "Floarea: client OK needed."),
 13: ("Teach", "Valentine's falls in Ramadan this year", "Four ways to change a Valentine's plan: warm tone, gifts, family, after sunset.", "Floarea: client OK needed. Check the 'shot by Round Social' credit."),
 # Tue/Thu set from the RS - CLIENTS Drive + Haneefa's references + the team's "Ads content text" sheet (18 Dec)
 14: ("Behind the scenes", "What you see. What we see.", "Our real set on one side, the finished picture pinned on top. Crew photos from the Floarea and Biryaniwalla shoots in the Drive.", "OK needed from Floarea, Biryaniwalla, the model and the crew. The dinner photo and the light photo are from the same restaurant, not proven to be the same day."),
 15: ("Teach", "Your content is pretty. So why isn't it selling?", "The team's own line from the 'RS - Ads content text' sheet, turned into three reasons. DM keyword PRETTY.", "The likes and orders numbers on the cover are made up as an example. Someone has to answer the PRETTY DMs."),
 16: ("Culture", "Things you'll hear on our shoots", "Five lines with our real crew cut out on bright flat colours.", "The quotes are jokes, not real ones. Crew, model, Aurique and Biryaniwalla: OK needed."),
 17: ("Teach", "Your customers are asking AI. Does it know you?", "The team's SEO, GEO and AEO idea, in plain words, with three things to fix first.", None),
 18: ("Teach", "You asked. We answered.", "Haneefa's question-bubble reference in our own look: one question each on ads, PR, SEO and social.", "Crew and chef in the cover photo: OK needed. Make sure the answers match what the team tells clients."),
 19: ("Client work", "308,613 views, and the part most agencies skip", "Real Instagram numbers from the Drive screenshots (1 to 30 June 2026), with the ads share shown openly.", "The client isn't named, but still get their OK. The top reel was a collab, so say so if anyone asks."),
 20: ("Client work", "Good brands get noticed. Smart brands get featured.", "The team's PR line with three real headlines about our clients.", "Both Khaleej Times pieces are in its KT Network section. Check if they were paid, and that Honeypot and Two Guys are happy to be shown."),
 21: ("Opinion", "Your problem. Our job.", "Haneefa's chat-bubble reference: three problems owners bring us and our short answer.", "Crew photo: OK needed."),
 # 19 Dec: replaces the old 'Merry Christmas from the Round' and '2027' cards. Colours from the team's rock-paper-scissors carousel.
 23: ("Seasonal", "If Santa was our client", "Santa as a client who sends feedback. One joke per slide, one flat colour per slide, real cut-outs from our own shoots.", "The jokes are about clients, so get a yes from the team lead. Floarea, Lavash, Biryaniwalla, the crew and the model: OK needed."),
 24: ("Seasonal", "Another round? 2027", "The 0 in 2027 is a real round thing on every slide: coffee, roses, pizza, then the Round logo. It works as a thank you to clients and crew.", "Lavash and Floarea photos: client OK needed."),
}
src = open("rs-jan/finish.py").read(); ns = {}
exec(src[src.index("P=["):src.index("shutil.rmtree")], ns)
posts = []
shutil.rmtree("grids/roundsocial-2027-01-slides", ignore_errors=True)
for d in ("grids/roundsocial-2027-01", "grids/roundsocial-2027-01-slides"): os.makedirs(d, exist_ok=True)
for i, dd, t, f, c, k in ns["P"]:
    n = int(i); day = dt.date(2026, 12, int(dd[:2])) if "Dec" in dd else dt.date(2027, 1, int(dd[:2])); pil, h, con, chk = X[n]
    fs = sorted(glob.glob(f"rs-jan/slides/{i}.png") + glob.glob(f"rs-jan/slides/{i}-*.png"))
    Image.open(fs[0]).convert("RGB").save(f"grids/roundsocial-2027-01/{i}.jpg", quality=88)
    p = {"n": n, "iso": day.isoformat(), "d": day.strftime("%a %-d %b"), "f": "Static" if f == "Single" else f, "p": pil, "c": con, "h": h,
         "cap": c + "\n\n" + " \u00b7 ".join(x.strip() for x in k.split(",")), "ig": [], "pin": [],
         "shoot": "Ready, design done." + (" Check first: " + chk if chk else ""), "collab": False, "img": f"roundsocial-2027-01/{i}.jpg"}
    if len(fs) > 1:
        p["slides"] = []
        for j, x in enumerate(fs, 1):
            o = f"roundsocial-2027-01-slides/{i}-{j}.jpg"; Image.open(x).convert("RGB").save("grids/" + o, quality=90); p["slides"].append(o)
    posts.append(p)
# Reel, 18 Dec: built in ../rs-bts-reel (reel.py + mix.py)
Image.open("../rs-bts-reel/cover.jpg").convert("RGB").save("grids/roundsocial-2027-01/22.jpg", quality=90)
posts.append({"n": 22, "iso": "2026-12-23", "d": "Wed 23 Dec", "f": "Reel", "p": "Behind the scenes", "h": "Behind every pretty shot, there\u2019s someone\u2026",
    "c": "25 second reel. Five funny crew moments from the Drive, each one followed by the finished shot it made. Ends on 'That someone is us.'",
    "cap": "Behind the scenes at a content agency in Dubai. The squats, the softbox fights, and the last take that is never the last take.\n\nYou see the pretty shot. We remember how we got it.\n\nTag the person on your team who always says \u201cone more\u201d.\n\ncontent agency dubai \u00b7 behind the scenes shoot \u00b7 product videography dubai \u00b7 food videography dubai \u00b7 social media agency dubai",
    "ig": [], "pin": [], "shoot": "Ready, edit done. Check first: OK needed from Aurique, Floarea and Biryaniwalla, both Aurique models, the Floarea model, the chef and the crew.",
    "collab": False, "img": "roundsocial-2027-01/22.jpg", "vid": "roundsocial-2027-01-reels/22.mp4"})
# Reels, 19 Dec: built in ../rs-grid-reels (eng.py, reels.py, mix.py; texts in info.py). Covers come from cov.py.
for r in json.load(open("../rs-grid-reels/reels.json")):
    day = dt.date.fromisoformat(r["iso"])
    posts.append({"n": r["n"], "iso": r["iso"], "d": day.strftime("%a %-d %b"), "f": "Reel", "p": r["p"], "h": r["h"], "c": r["c"],
        "cap": r["cap"] + "\n\n" + " \u00b7 ".join(x.strip() for x in r["kw"].split(",")), "ig": [], "pin": [],
        "shoot": "Ready, edit done. Check first: " + r["chk"], "collab": False,
        "img": f"roundsocial-2027-01/{r['n']}.jpg", "vid": f"roundsocial-2027-01-reels/{r['n']}.mp4"})
posts.sort(key=lambda p: p["iso"])
wb = load_workbook(F)
if TAB in wb.sheetnames: s = wb[TAB]; s.delete_rows(2, s.max_row)
else:
    s = wb.create_sheet(TAB); s.append(COLS)
    for c in s[1]: c.font = Font(bold=True)
for p in posts:
    s.append(["Round Social", "@roundsocial", p["n"], p["iso"], p["d"][:3], p["f"], p["p"], p["c"], p["h"], p["cap"], None, None, p["shoot"], None, None, "Pending", "Not started"])
    for c in s[s.max_row]: c.alignment = Alignment(wrap_text=True, vertical="top")
wb.save(F)
g = "grids/content-grids.html"; h = open(g).read(); a = h.index("const MONTHS=") + 13
data, b = json.JSONDecoder().raw_decode(h[a:])
rs = next(x for x in data[0]["brands"] if x["handle"] == "roundsocial")
m = next(x for x in data if x["key"] == KEY)
jan = [p for p in posts if p["iso"] >= "2027"]
m["brands"] = [x for x in m["brands"] if x["handle"] != "roundsocial"] + [{**{q: rs[q] for q in ("handle", "name", "niche", "pal")}, "posts": jan, "stories": []}]
# 19 Dec: user moved 17 posts to 19-31 Dec. They replace the old plan there (all of it since 19 Dec).
# December numbers are n+23 so they never clash with the old posts' saved edits. Replaced posts are kept in rs-dec/hidden_posts.json.
new = [{**p, "n": p["n"] + 23} for p in posts if p["iso"] < "2027"]
hid = [p for p in rs["posts"] if p["n"] <= 23 ]  # 19 Dec: the whole old plan is replaced, Christmas and New Year too (the team did not like the plain shape cards)
if hid:
    old = json.load(open("rs-dec/hidden_posts.json")) if os.path.exists("rs-dec/hidden_posts.json") else []
    keep = {p["n"]: p for p in old + hid}
    json.dump(sorted(keep.values(), key=lambda p: p["n"]), open("rs-dec/hidden_posts.json", "w"), ensure_ascii=False, indent=1)
rs["posts"] = sorted([p for p in rs["posts"] if p["n"] <= 23 and p not in hid] + new, key=lambda p: (p["iso"], p["n"]))
print("december", len(rs["posts"]), "hidden", len(hid), "january", len(jan))
open(g, "w").write(h[:a] + json.dumps(data, ensure_ascii=False) + h[a + b:])
print(len(posts), sum(len(p.get("slides", [])) for p in posts))
