"""Brand colour grade for grid covers and carousel slides, so each grid reads in the brand's colours.
Grades grids/<folder>/NN.jpg and grids/<folder>-slides/*.jpg from untouched copies kept in grids/_ungraded/ (safe to re-run).
Re-run after merge.py / publish_slides.py replace a cover or slide (a changed file is re-backed up automatically).
Usage: uv run --with pillow --with numpy python brand_grade.py [folder ...] [--preview OUTDIR]"""
import glob, hashlib, json, os, shutil, sys
import numpy as np
from PIL import Image

# per brand: shadow tint, highlight tint, strengths, and saturation by hue band (degrees): (lo, hi, sat_mult, hue_pull_to, pull)
B = {
    # Aurique v2 (user, 5 Dec: "looking dull"): keep real colour, light teal in the shadows, warm cream highlights,
    # a gentle S-curve for depth, bright overall. Only the cover and the first carousel slide are graded.
    "aurique": dict(dark=(12, 81, 88), light=(252, 247, 238), sh=.14, hi=.10, sat=1.04, curve=.10, gain=1.03,
                    first_slide_only=True,
                    bands=[(185, 260, .85, 182, .35),   # sky/navy blues lean to brand teal, colour kept
                           (0, 22, .9, None, 0), (330, 360, .9, None, 0),  # reds a touch calmer
                           (60, 160, .9, 175, .2)]),    # greens lean teal
    "floarea": dict(dark=(58, 15, 22), light=(247, 239, 230), sh=.22, hi=.14, sat=.92,
                    bands=[(60, 170, .45, None, 0), (170, 260, .4, None, 0)]),  # greens and blues fade, reds/pinks stay
}
B["floarea-events"] = B["floarea"]  # same Floarea family colours

def rgb2hsv(a):
    mx, mn = a.max(-1), a.min(-1); d = mx - mn; r, g, b = a[..., 0], a[..., 1], a[..., 2]
    h = np.zeros_like(mx); m = d > 1e-6
    rr = m & (mx == r); gg = m & (mx == g) & ~rr; bb = m & ~rr & ~gg
    h[rr] = ((g - b)[rr] / d[rr]) % 6; h[gg] = (b - r)[gg] / d[gg] + 2; h[bb] = (r - g)[bb] / d[bb] + 4
    return h * 60, np.where(mx > 0, d / np.maximum(mx, 1e-6), 0), mx

def hsv2rgb(h, s, v):
    c = v * s; x = c * (1 - abs((h / 60) % 2 - 1)); m = v - c; z = np.zeros_like(h); k = (h // 60).astype(int) % 6
    r = np.select([k == 0, k == 1, k == 2, k == 3, k == 4, k == 5], [c, x, z, z, x, c])
    g = np.select([k == 0, k == 1, k == 2, k == 3, k == 4, k == 5], [x, c, c, x, z, z])
    b = np.select([k == 0, k == 1, k == 2, k == 3, k == 4, k == 5], [z, z, x, c, c, x])
    return np.stack([r + m, g + m, b + m], -1)

def grade(im, p):
    a = np.asarray(im.convert("RGB"), dtype=np.float32) / 255
    h, s, v = rgb2hsv(a); s = s * p["sat"]
    for lo, hi, sm, to, pull in p["bands"]:
        w = ((h >= lo) & (h < hi)).astype(np.float32)
        s = s * (1 - w + w * sm)
        if to is not None: h = h + w * pull * (to - h)
    a = hsv2rgb(h, np.clip(s, 0, 1), v)
    L = (a @ np.array([.2126, .7152, .0722], dtype=np.float32))[..., None]
    dk, lt = np.array(p["dark"], np.float32) / 255, np.array(p["light"], np.float32) / 255
    a = a + p["sh"] * (1 - L) ** 2 * (dk - a) * .9      # shadows lean to the brand's dark colour
    a = a + p["hi"] * L ** 2 * (lt - a)                  # highlights lean to the brand's light colour
    if p.get("curve"):                                    # S-curve: depth without crushing (lifted below)
        c = p["curve"]; a = a + c * np.sin(2 * np.pi * a) * -.5 / np.pi * 2
    a = a * p.get("gain", 1)
    a = a * .97 + .03                                    # house rule: bright, lifted shadows
    return Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8))

def files(folder):
    sl = "-1.jpg" if B[folder].get("first_slide_only") else ".jpg"
    return sorted(glob.glob(f"grids/{folder}/[0-9][0-9].jpg") + glob.glob(f"grids/{folder}-slides/*{sl}"))

def restore_slides(folder, log):
    """Brands graded on the first slide only: later slides go back to their original colours."""
    if not B[folder].get("first_slide_only"): return
    for f in glob.glob(f"grids/{folder}-slides/*.jpg"):
        if f.endswith("-1.jpg"): continue
        bk = "grids/_ungraded/" + f[len("grids/"):]
        if f in log and os.path.exists(bk):
            if log[f] == hashlib.md5(open(f, "rb").read()).hexdigest(): shutil.copy(bk, f)  # still our graded copy
            del log[f]

def main():
    args = sys.argv[1:]; prev = None
    if "--preview" in args: i = args.index("--preview"); prev = args[i + 1]; del args[i:i + 2]
    folders = args or list(B)
    log_p = "grids/_ungraded/graded.json"; log = json.load(open(log_p)) if os.path.exists(log_p) else {}
    for fo in folders:
        if not prev: restore_slides(fo, log)
        for f in files(fo):
            bk = "grids/_ungraded/" + f[len("grids/"):]
            cur = hashlib.md5(open(f, "rb").read()).hexdigest()
            if not os.path.exists(bk) or log.get(f) != cur:  # new or replaced artwork: back up the new original
                os.makedirs(os.path.dirname(bk), exist_ok=True); shutil.copy(f, bk)
            out = grade(Image.open(bk), B[fo])
            if prev:
                d = os.path.join(prev, os.path.dirname(f)); os.makedirs(d, exist_ok=True); out.save(os.path.join(prev, f), quality=92)
            else:
                out.save(f, quality=92, subsampling=0); log[f] = hashlib.md5(open(f, "rb").read()).hexdigest()
    if not prev:
        os.makedirs("grids/_ungraded", exist_ok=True); json.dump(log, open(log_p, "w"), indent=0)
main()
