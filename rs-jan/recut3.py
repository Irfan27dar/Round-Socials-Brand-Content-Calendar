"""Step 3: install the new cutouts into img/ (old ones are kept in img_before_recut/)."""
import glob,os,sys,numpy as np,cv2
from PIL import Image
D=sys.argv[1]
for p in sorted(glob.glob(D+'/out_*.png')):
    k=os.path.basename(p)[4:-4];im=Image.open(p)
    if k in('mock','santa','setchair'):im=im.crop(im.getchannel('A').point(lambda v:255*(v>12)).getbbox())
    if k=='mock': # clear glass: let the flat colour show through the stem and foot
        a=np.asarray(im).astype('float32');h=a.shape[0];y=np.arange(h)[:,None]/h;g=a[...,:3].mean(2);sat=a[...,:3].max(2)-a[...,:3].min(2)
        st=np.clip((y-.545)/.05,0,1)*np.clip(1-(sat-40)/60,0,1);op=np.clip(.42+np.abs(g-190)/190*1.1,0,1);op=cv2.GaussianBlur(op,(0,0),4)
        a[...,3]*=1-st*(1-op);im=Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA')
    t={'glass_b':'glass_b','pinkclose':'full_pinkclose','full':'cut_model_full','side':'cut_side'}.get(k,'cut_'+k)
    o=f'img_before_recut/{t}.png';d=''
    if os.path.exists(o):
        q=Image.open(o).convert('RGBA');d='%s aspect %.3f>%.3f'%(q.size,q.width/q.height,im.width/im.height)
        if k not in('mock','santa'):
            r=np.asarray(im.resize(q.size,Image.LANCZOS)).astype(float);q=np.asarray(q).astype(float);m=(r[...,3]>250)&(q[...,3]>250);df=(q[...,:3][m].mean(0)-r[...,:3][m].mean(0));d+=' colour %s'%df.round(1)
    im.thumbnail((2400,2400),Image.LANCZOS);im.save(f'img/{t}.png');print(t,im.size,d)
d=Image.open('img/glass_b.png');hsv=np.array(d.convert('RGB').convert('HSV')).astype(int);h=hsv[...,0];nh=h.copy();m=(h>95)&(h<185);nh[m]=np.interp(h[m],[95,185],[30,10]);nh[(h>=80)&(h<=95)]=32;hsv[...,0]=nh
Image.fromarray(np.dstack([np.array(Image.fromarray(hsv.astype('uint8'),'HSV').convert('RGB')),np.array(d)[...,3]])).save('img/glass_o.png')
import json # pink bouquet keeps its old full-photo frame
q=json.load(open('cut_map.json'))['pinkclose'];f=1.5;im=Image.open(D+'/out_pinkclose.png').resize((round(q['w']*f),round(q['h']*f)),Image.LANCZOS);c=Image.new('RGBA',(2600,3900),(0,0,0,0));c.paste(im,(round(q['x']*f),round(q['y']*f)));c.save('img/full_pinkclose.png')
