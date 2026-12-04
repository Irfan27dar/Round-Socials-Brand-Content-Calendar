src=open("site_carousels.py",encoding="utf-8").read().split("# A. Coming soon")[0]; exec(src)
import glob; S='../../elan-site-reels/carousels'
from PIL import ImageOps
R="/Users/mac/Documents/Projects/round media/Elan Founder/"
raw=ImageOps.exif_transpose(Image.open(glob.glob(R+"*/000A4629.JPG")[0])).convert("RGB")
o=cover(raw,(W,H),(.53,.40),1.5); im=warmify(o,.16)
m=Image.new("L",(W,H),0); ImageDraw.Draw(m).ellipse((330,230,720,820),fill=255)
im=Image.composite(o,im,m.filter(ImageFilter.GaussianBlur(50)))   # her skin keeps the photo's own colour
y=((np.linspace(0,1,H)-.58)/.40).clip(0,1); a=.70*(y*y*(3-2*y))                      # eased shade: no visible edge across the wall
im=Image.composite(Image.new("RGB",im.size,(58,44,32)),im,Image.fromarray((np.repeat(a[:,None],W,1)*255).astype(np.uint8)))
lines(im,1150,"Founder of Élan\nby Nickelloh",34,x=64,al="l",wt=500); line(im,W-64,1158,"NICKELLOH",72,al="r",wt=400)
im.save(f"{S}/b1 white suit.jpg",quality=94,subsampling=0)
