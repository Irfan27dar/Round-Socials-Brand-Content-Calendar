"""Replace Élan's December posts tab with the VAY-method plan built by elan-tiles/vay_grid.py (25 dated posts),
and copy its tiles into grids/elan/. Run: uv run --with openpyxl --with pillow python elan_vay_calendar.py"""
import json, re, datetime as dt
from PIL import Image
from openpyxl import load_workbook
from openpyxl.styles import Alignment
F = "Content_Planning_Dec_2026.xlsx"
d = json.loads(re.search(r"const DATA = (\[.*?\]);\nconst \$", open("elan-vay/index.html").read(), re.S).group(1))
posts = [p for p in d if not p["extra"]]
import importlib.util, sys
PIN = "https://www.pinterest.com/pin/"
PINS = {"coming": ("897905244478994028", "'coming soon' salon announcement"), "founder": ("543176405080578688", "tight interview close-up"),
        "manifesto": ("919578817686678803", "detail-led type layout"), "space": ("1093389615807722838", "high-end salon interior")}
# tile number per serial comes from the running order in vay_grid.py
src = open("elan-tiles/vay_grid.py").read()
order = eval(re.search(r"ORDER = (\[.*?\])\n", src, re.S).group(1))
TILE = {**{i + 1: i + 1 for i in range(20)}, "S1": 27, "S2": 28, "S3": 29, "S4": 30, "S5": 31, "N1": 34, "N2": 35, "N3": 36, "N4": 37}
wb = load_workbook(F); s = wb["Élan Dec posts"]
head = [c.value for c in s[1]]; s.delete_rows(2, s.max_row)
for i, p in enumerate(posts):
    day = dt.date(2026, 12, p["day"]); kind = "space" if p["space"] else ("founder" if p["pillar"] == "Founder" else "coming" if p["pillar"] in ("Brand", "Waiting list", "Seasonal") else None)
    pin = f"{PIN}{PINS[kind][0]}/ ({PINS[kind][1]})" if kind in PINS else ""
    s.append(["Élan", i + 1, day.isoformat(), day.strftime("%a"), p["fmt"], p["pillar"], p["visual"], p["head"] + (f" / {p['sub']}" if p["sub"] else ""), p["caption"],
              f"{p['refurl']} ({p['ref']})", pin, p["status"], None, None, "Pending", "Not started"])
    for c in s[s.max_row]: c.alignment = Alignment(wrap_text=True, vertical="top")
    Image.open(f"elan-tiles/tiles-vay/{TILE[order[i][0]]:02d}.jpg").resize((648, 810), Image.LANCZOS).save(f"grids/elan/{i + 1:02d}.jpg", quality=84)
s.auto_filter.ref = s.dimensions
f = wb["Élan findings"]
if not any(r[0].value == "Grid method: VAY Beauty" for r in f.iter_rows(min_row=2)):
    f.append(["Grid method: VAY Beauty", "@vaybeauty.uae, 35 posts read 3 Dec 2026: 34 of 35 tiles in one orange-brown band, no flat colour cards, light and dark tiles alternate, 20 reels / 14 carousels / 1 single",
              "Every Élan post is graded onto an Oak to Sand to Cream ladder; type sits on photos, renders or textures; the space renders open the month. Full analysis: https://claude.ai/artifact/69JTSUakkKggkW9PniCgqj"])
    for c in f[f.max_row]: c.alignment = Alignment(wrap_text=True, vertical="top")
b = wb["Brands"]
for r in b.iter_rows(min_row=2):
    if r[0].value == "Élan by Nickelloh": r[1].value = "Luxury beauty salon, pre-launch: hair, nails, pedicure, VIP room, café bar (from the 2D/3D design set)"
wb.save(F); print(len(posts), "posts written")
