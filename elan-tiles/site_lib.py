"""Frames from Ankit's site shoot (26 Nov 2026) for Élan tiles and carousels."""
import subprocess, os, numpy as np
from PIL import Image
FF = "/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg"
SHOOT = "/Users/mac/Documents/Projects/round media/Elan Founder/Site shoot - Nov 26 (Ankit)/"
def grab(n, t):
    o = f"site/{n:04d}_{t:.2f}.png"
    if not os.path.exists(o):
        subprocess.run([FF, "-v", "error", "-y", "-ss", str(t), "-i", f"{SHOOT}IMG_{n:04d}.MP4", "-frames:v", "1", o], check=True)
    return Image.open(o).convert("RGB")
def expose(im, ev=1.0, sat=0.8, wb=(1.0, 1.035, 0.94)):
    """Whole-frame exposure and white balance: the shoot is a little under and leans magenta. No local work on faces."""
    a = (np.asarray(im).astype(np.float32) / 255) ** 2.2 * np.array(wb, np.float32) * 2 ** ev
    a = a * (1 + a / 2.2) / (1 + a)                       # soft shoulder so highlights hold
    a = a.clip(0, 1) ** (1 / 2.2); m = a @ np.array([.2126, .7152, .0722], np.float32)
    a = m[..., None] + (a - m[..., None]) * sat
    return Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8))
