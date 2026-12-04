"""Replace both Floarea December posts tabs (main and events) with the plans in floarea-dec/ and floarea-events-dec/
and copy their rendered tiles into grids/floarea/ and grids/floarea-events/. Tiles come from headless Chrome: floarea-dec/index.html?tile=N
at 648x810 into floarea-dec/tiles/NN.png. Run: uv run --with openpyxl --with pillow python floarea_dec_calendar.py"""
import json, re, subprocess, datetime as dt
from PIL import Image
from openpyxl import load_workbook
from openpyxl.styles import Alignment
F = "Content_Planning_Dec_2026.xlsx"
IG, PIN = "https://www.instagram.com/p/", "https://www.pinterest.com/pin/"
wb = load_workbook(F)
for src_dir, tab, acct, out in (("floarea-dec", "Floarea Dec posts", "@floareauae", "floarea"), ("floarea-events-dec", "Floarea Events Dec posts", "@floarea.events", "floarea-events")):
    js = re.search(r"(const IG=.*?)\nconst ICON=", open(f"{src_dir}/index.html").read(), re.S).group(1) + "\nconsole.log(JSON.stringify(POSTS))"
    posts = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)
    s = wb[tab]; s.delete_rows(2, s.max_row)
    for p in posts:
        day = dt.date(2026, 12, p["d"])
        s.append(["Floarea", acct, p["n"], day.isoformat(), day.strftime("%a"), p["f"], p["p"], f"{p['t']}: {p['c']}", p["x"], p["cap"],
                  " ; ".join(f"{IG}{i}/ ({l})" for i, l in p["ig"]), " ; ".join(f"{PIN}{i}/ ({l})" for i, l in p["pin"]), p["s"] + (f" Sound: {p['snd']}" if p.get("snd") else ""), None, None, "Pending", "Not started"])
        for c in s[s.max_row]: c.alignment = Alignment(wrap_text=True, vertical="top")
        Image.open(f"{src_dir}/tiles/{p['n']:02d}.png").convert("RGB").save(f"grids/{out}/{p['n']:02d}.jpg", quality=86)
    s.auto_filter.ref = s.dimensions; print(tab, len(posts))
f = wb["Floarea findings"]
if not any(r[0].value == "Own grid, measured" for r in f.iter_rows(min_row=2)):
    f.append(["Own grid, measured", "@floareauae, 180 posts read 3 Dec 2026: 112 reels / 49 singles / 19 carousels. Since late Aug the grid is bright (white 26% of pixels, blue 3%); burgundy is the campaign-card colour; raw reel covers are where colour slips. Best reels are people, games and collabs (4.1M, 2.3M, 893K) against 550-1,200 for a product reel.",
              "December stays white with wine as the one festive accent, every reel gets a cover, and reels reuse the challenge, joke, collab and surprise-story formats. Full analysis: https://claude.ai/artifact/LWx6Ae43wo1gWrMb4v9jWH"])
    for c in f[f.max_row]: c.alignment = Alignment(wrap_text=True, vertical="top")
wb.save(F)
