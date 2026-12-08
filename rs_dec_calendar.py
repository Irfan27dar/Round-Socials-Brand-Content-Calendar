"""Write Round Social's own December plan (rs-dec/index.html) into the team workbook as 'Round Social Dec posts'
and copy its tiles into grids/roundsocial/. Tiles come from headless Chrome: rs-dec/index.html?tile=N at 648x810
into rs-dec/tiles/NN.png. Run: uv run --with openpyxl --with pillow python rs_dec_calendar.py"""
import json, re, subprocess, os, datetime as dt
from PIL import Image
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font

F = "Content_Planning_Dec_2026.xlsx"
TAB = "Round Social Dec posts"
COLS = ["Brand", "Account", "Post #", "Publish date", "Day", "Format", "Pillar", "Concept", "On-screen text / headline",
        "Caption draft", "Instagram reference", "Pinterest reference", "Needs shoot?", "Assigned to", "Due date",
        "Client status", "Production status"]
js = re.search(r"(const IG=.*?\n\];)", open("rs-dec/index.html").read(), re.S).group(1) + "\nconsole.log(JSON.stringify(P))"
posts = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)

ST = {"ok": "Ready", "sh": "Team shoot", "ap": "Needs OK"}
wb = load_workbook(F)
if TAB in wb.sheetnames:
    s = wb[TAB]; s.delete_rows(2, s.max_row)
else:
    s = wb.create_sheet(TAB); s.append(COLS)
    for c in s[1]: c.font = Font(bold=True)
os.makedirs("grids/roundsocial", exist_ok=True)
for n, p in enumerate(posts, 1):
    day = dt.date(2026, 12, p["d"])
    cap = p["c"] + "\n\n" + " · ".join(k.strip() for k in p["k"].split(","))
    s.append(["Round Social", "@roundsocial", n, day.isoformat(), day.strftime("%a"), p["f"], p["p"], re.sub(r"</?b>", "", p["h"]) + ": " + p["b"],
              re.sub(r"</?b>", "", p["h"]), cap,
              " ; ".join(f"https://www.instagram.com/reel/{c}/ ({l})" for c, l in p.get("ig", [])) or None,
              " ; ".join(f"https://www.pinterest.com/pin/{c}/ ({l})" for c, l in p.get("pin", [])) or None,
              (p["src"] if p["src"].lower().startswith(ST[p.get("st")].lower()[:5]) else ST[p.get("st")] + ": " + p["src"]) + ("".join("\n" + u for u in p.get("fl", []))), None, None,
              "Needs client OK" if p.get("st") == "ap" and "client" in p["src"].lower() else "Pending", "Not started"])
    for c in s[s.max_row]: c.alignment = Alignment(wrap_text=True, vertical="top")
    Image.open(f"rs-dec/tiles/{n:02d}.png").convert("RGB").save(f"grids/roundsocial/{n:02d}.jpg", quality=86)
s.auto_filter.ref = s.dimensions
wb.save(F)
print(TAB, len(posts))
