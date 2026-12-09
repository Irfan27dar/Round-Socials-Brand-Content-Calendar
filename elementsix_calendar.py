"""Write elementsix's plan (elementsix-jan/index.html) into the team workbook as 'elementsix Dec posts'
(the 4 suggested posts, D1-D4; D1 and D4 are carousels with designed slides from elementsix-jan/render_slides.sh) and 'elementsix Jan posts' (posts 1-6), and copy the tiles into
grids/elementsix/ (December) and grids/elementsix-2027-01/ (January).
Tiles come from elementsix-jan/render.sh (index.html?tile=N at 648x810 -> elementsix-jan/tiles/N.png).
Run: uv run --with openpyxl --with pillow python elementsix_calendar.py"""
import json, re, subprocess, os, datetime as dt
from PIL import Image
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font

F = "Content_Planning_Dec_2026.xlsx"
COLS = ["Brand", "Account", "Post #", "Publish date", "Day", "Format", "Pillar", "Concept", "On-screen text / headline",
        "Caption draft", "Instagram reference", "Pinterest reference", "Needs shoot?", "Assigned to", "Due date",
        "Client status", "Production status"]

src = open("elementsix-jan/index.html").read()
js = src[src.index("const POSTS_RAW = ["):src.index("const DAYS =")]
js += "\nconsole.log(JSON.stringify({dec:DEC_RAW.map(p=>({...p,hd:p.title})),jan:POSTS}))"
data = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)

PILLAR = {"D1": "Education", "D2": "Education", "D3": "Education", "D4": "Thought leadership",
          1: "Brand / people", 2: "Climate Law, Simply (series)", 3: "Expert on camera", 4: "Education",
          5: "60-Second Carbon (series)", 6: "Lead generation (ValueScan)"}
REFS = {  # reference accounts from the research, per idea
    "D1": "https://www.instagram.com/carbonbrief/ (news-style explainer covers)",
    "D2": "https://www.instagram.com/planaearth/ (practical, business-first posts)",
    "D3": "https://www.instagram.com/carbonbrief/ (data-led explainer)",
    "D4": "https://www.instagram.com/greenly.earth/ (media-style strategy content)",
    1: "https://www.instagram.com/normative.io/ (team and people posts)",
    2: "https://www.instagram.com/carbonbrief/ (face or photo + big question cover)",
    3: "https://www.instagram.com/planaearth/reels/ (staff talking to camera)",
    4: "https://www.instagram.com/climatetown/ (plain, relatable explainers)",
    5: "https://www.instagram.com/greenly.earth/ (60-second quick-fire series)",
    6: "https://www.instagram.com/planaearth/reels/ (talking head + screen)",
}


def shoot(p):
    t = (p.get("tag") or "").lower()
    if "to shoot" in t or "shoot" in t:
        return "Shoot: " + p["visual"]
    if "stand-in" in t:
        return "Stand-in photo, shoot needed: " + p["visual"]
    if "add partner" in t:
        return "Screen recording + partner clip: " + p["visual"]
    return "Design only: " + p["visual"]


def write(tab, posts, folder, key_of):
    wb = load_workbook(F)
    if tab in wb.sheetnames:
        s = wb[tab]; s.delete_rows(2, s.max_row)
    else:
        s = wb.create_sheet(tab); s.append(COLS)
        for c in s[1]: c.font = Font(bold=True)
    os.makedirs(f"grids/{folder}", exist_ok=True)
    for i, p in enumerate(posts, 1):
        day = dt.date.fromisoformat(p["iso"])
        fmt = "Static" if p["fmt"] == "Photo" else p["fmt"]
        brief = p["goal"]
        if p.get("script"):
            brief += "\n\nScript:\n" + p["script"]
        if p.get("slides"):
            brief += "\n\nSlides:\n" + "\n".join(f"{k}. {t}" for k, t in enumerate(p["slides"], 1))
        if p.get("check"):
            brief += "\n\nCheck first: " + p["check"]
        s.append(["elementsix", "@element6.cc", i, day.isoformat(), day.strftime("%a"), fmt, PILLAR[key_of(p)],
                  p["title"] + ": " + brief, p.get("hd") or p["title"], p["cap"],
                  REFS[key_of(p)], None, shoot(p), None, None, "Pending", "Not started"])
        for c in s[s.max_row]: c.alignment = Alignment(wrap_text=True, vertical="top")
        Image.open(f"elementsix-jan/tiles/{p['n']}.png").convert("RGB").save(f"grids/{folder}/{i:02d}.jpg", quality=86)
        for k in range(1, 21):  # designed carousel slides: elementsix-jan/slides/<n>-<k>.jpg -> grids/<folder>-slides/NN-k.jpg
            src = f"elementsix-jan/slides/{p['n']}-{k}.jpg"
            if not os.path.exists(src):
                break
            os.makedirs(f"grids/{folder}-slides", exist_ok=True)
            Image.open(src).convert("RGB").save(f"grids/{folder}-slides/{i:02d}-{k}.jpg", quality=88)
    s.auto_filter.ref = s.dimensions
    wb.save(F)
    print(tab, len(posts))


write("elementsix Dec posts", sorted(data["dec"], key=lambda p: p["iso"]), "elementsix", lambda p: p["n"])
write("elementsix Jan posts", sorted(data["jan"], key=lambda p: p["iso"]), "elementsix-2027-01", lambda p: p["n"])
