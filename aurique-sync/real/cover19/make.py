"""Post 19 'Our 2026, in photos' new cover (8 Dec 2026, user: old 2x2 collage looked shabby).
a.png = Higgsfield GPT Image 2.6 from the real BOTH-jars ref (teal linen, photo prints). -> cover.jpg 1080x1350"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1350; FD = "../../../../aurique-arabic-reel/fonts/"; CREAM = (250, 246, 238)
def rosario(s):
    f = ImageFont.truetype(FD + "Rosario.ttf", s)
    try: f.set_variation_by_axes([560])
    except Exception: pass
    return f
im = Image.open("a.png").convert("RGB").resize((W, H), Image.LANCZOS)
x = np.asarray(im).astype(np.float32) / 255; x = .02 + .98 * x ** .93; im = Image.fromarray((x * 255 + .5).clip(0, 255).astype(np.uint8))
L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
d.text((W / 2, 150), "Our 2026", font=rosario(132), fill=CREAM + (255,), anchor="ma")
d.line([(W / 2 - 46, 330), (W / 2 + 46, 330)], fill=(214, 186, 128, 255), width=3)
d.text((W / 2, 362), "in photos", font=ImageFont.truetype(FD + "Montserrat-Medium.ttf", 40), fill=CREAM + (255,), anchor="ma")
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(L.getchannel("A").filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * .35))
im = im.convert("RGBA"); im.alpha_composite(sh); im.alpha_composite(L); im.convert("RGB").save("cover.jpg", quality=94, subsampling=0)
