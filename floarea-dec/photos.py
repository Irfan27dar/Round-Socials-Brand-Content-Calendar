"""Crop and grade the photo behind each December tile -> img/sNN.jpg (1080x1350).
Sources: Floarea's own shop product photos (public product feed) and frames of the client's footage, plain and full size.
Never AI-upscaled frames: the client dislikes the look.
Run: uv run --with pillow --with numpy python photos.py [post numbers]"""
import json, subprocess, sys, pathlib
import numpy as np
from PIL import Image, ImageOps
H = pathlib.Path(__file__).parent; C = H / "src"; C.mkdir(exist_ok=True)
FOOT = "/Users/mac/Documents/Projects/round media/Floarea/"
FF = "/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg"
SPEC = json.load(open(H / "photos.json"))
def src(s):
    if "file" in s: return Image.open(FOOT + s["file"]).convert("RGB")
    p = C / (s["id"] + ".jpg")
    if not p.exists():
        if "url" in s: subprocess.run(["curl", "-sfL", "-o", str(p), s["url"] + ("&" if "?" in s["url"] else "?") + "width=2600"], check=True)
        else: subprocess.run([FF, "-v", "error", "-y", "-ss", str(s["t"]), "-i", FOOT + s["clip"], "-frames:v", "1", "-vf", "null" if s.get("up") else "transpose=2", "-q:v", "2", str(p)], check=True, stdin=subprocess.DEVNULL)
    return ImageOps.exif_transpose(Image.open(p)).convert("RGB")
only = sys.argv[1:]
for n, s in SPEC.items():
    if only and n not in only: continue
    im = src(s)
    if "bg" in s:                                                 # recolour the red studio backdrop to a soft neutral, keep its shading
        a = np.asarray(im).astype(np.float32) / 255; r, g_, b = a[..., 0], a[..., 1], a[..., 2]
        mx = a.max(-1); mn = a.min(-1); sat = (mx - mn) / (mx + 1e-6)
        redness = np.clip((r - np.maximum(g_, b)) / (mx + 1e-6), 0, 1)        # 1 = pure red hue
        m = np.clip((sat - .3) / .25, 0, 1) * np.clip((redness - .45) / .25, 0, 1)
        lum = mx; ref = np.percentile(lum[m > .9], 70) if (m > .9).any() else 1
        tgt = np.array(s["bg"], np.float32) / 255 * np.clip(lum / ref, .55, 1.12)[..., None]
        a = a * (1 - m[..., None]) + tgt * m[..., None]
        im = Image.fromarray((np.clip(a, 0, 1) * 255).round().astype(np.uint8))
    if "pad" in s:                                                # extend the plain studio background upwards for the headline
        w, h = im.size; n_ = round(h * s["pad"]); q = round(h * s.get("strip", .11)); strip = im.crop((0, 0, w, q)); big = Image.new("RGB", (w, h + n_))
        y_ = n_; flip = True                                      # only the top 11% is mirrored, so no product shows up twice
        while y_ > 0: y_ -= q; big.paste(ImageOps.flip(strip) if flip else strip, (0, y_)); flip = not flip
        big.paste(im, (0, n_)); im = big
    w, h = im.size; ch = h * s.get("z", 1); cw = ch * .8
    if cw > w: cw = w; ch = w / .8
    x = min(max(s.get("x", .5) * w - cw / 2, 0), w - cw); y = min(max(s.get("y", .5) * h - ch / 2, 0), h - ch)
    im = im.crop((round(x), round(y), round(x + cw), round(y + ch))).resize((1080, 1350), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255
    if "wb" in s: a = a * np.array(s["wb"], np.float32)           # neutralise yellow room light
    a = np.clip(a, 0, 1) ** s.get("g", 1)                         # g < 1 lifts shadows
    Image.fromarray((np.clip(a, 0, 1) * 255).round().astype(np.uint8)).save(H / f"img/s{int(n):02d}.jpg", quality=88)
    print(n, s["id"], w, h, "crop px", round(cw))
