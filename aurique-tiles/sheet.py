import glob,sys
from PIL import Image, ImageDraw
fs=sorted(glob.glob("thumbs/*.jpg")); 
def sheet(fs,name):
    ims=[Image.open(f) for f in fs]; rot=[i.rotate(90,expand=True) if i.width>i.height else i for i in ims]
    w,h=150,200; cols=12; rows=(len(rot)+cols-1)//cols
    S=Image.new("RGB",(cols*w,rows*(h+14)),"white"); d=ImageDraw.Draw(S)
    for k,(f,i) in enumerate(zip(fs,rot)):
        i=i.resize((w,h)); x,y=(k%cols)*w,(k//cols)*(h+14); S.paste(i,(x,y)); d.text((x+3,y+h+1),f.split("/")[-1][4:8],fill="black")
    S.save(name,quality=80)
half=len(fs)//2; sheet(fs[:half],"sheet1.jpg"); sheet(fs[half:],"sheet2.jpg"); print(len(fs))
