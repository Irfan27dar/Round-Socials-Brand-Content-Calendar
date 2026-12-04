"""Copies finished carousel slides from carousels/<handle>/<NN>/ into grids/<folder>-slides/
and makes slide 1 the grid cover. Usage: uv run --with pillow python publish_slides.py [handle ...]"""
import glob, os, re, shutil, sys
from PIL import Image
F = {"the_aurique": "aurique", "mea.beauty.lounge": "mea", "floareauae": "floarea", "floarea.events": "floarea-events", "kyshmyshdubai": "kyshmysh",
     "empress.balinese.massage": "empress", "elanbynickelloh": "elan", "thecleanfreak.ae": "cleanfreak"}
for h in sys.argv[1:] or F:
    for d in sorted(glob.glob(f"carousels/{h}/[0-9][0-9]")):
        n, out = os.path.basename(d), f"grids/{F[h]}-slides"
        os.makedirs(out, exist_ok=True)
        src = sorted(glob.glob(d + "/*.jpg"), key=lambda p: int(re.sub(r"\D", "", os.path.basename(p)) or 0))
        for i, p in enumerate(src, 1):
            shutil.copy(p, f"{out}/{n}-{i}.jpg")
        Image.open(src[0]).convert("RGB").resize((648, 810), Image.LANCZOS).save(f"grids/{F[h]}/{n}.jpg", quality=88)
        print(h, n, len(src))
