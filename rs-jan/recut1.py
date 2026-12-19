"""Step 1 (photo-enhance venv): hi-res crop for every cutout, same framing as before. Original photo when bigger, else Real-ESRGAN."""
import json,glob,os,sys,numpy as np,cv2
from PIL import Image,ImageOps
from realesrgan_ncnn_py import Realesrgan
Image.MAX_IMAGE_PIXELS=None
OUT=sys.argv[1];only=sys.argv[2:]
R="/Users/mac/Documents/Projects/round media/";A=R+"Aurique Skincare/Old Footage/Aurique - 24 Oct _26/000A";F=R+"Floarea/December shoot/Camera Shoot/IMG_"
b=lambda n:glob.glob(R+"Biryani Wala/Raw footages/November 25th Shoot/**/IMG_"+n+".jpg",recursive=True)
O=dict(model_full=[A+'4018.JPG'],model_side=[A+'4014.JPG'],model_hips=[A+'4022.JPG'],cream=[A+'4005.JPG'],chair=[R+'Aurique Skincare/Old Footage/Founder videos/IMG_0015.JPG'],pinkclose=[F+'0028.JPG'],roses2=[F+'0121.JPG'],box=[F+'0105.JPG'],candle=[F+'0013.JPG'],chef=b('0084'),sprinkle=b('0139'),close=b('0112'),plate=b('0208'),mocktail=b('0254'))
L=json.load(open('cut_map.json'));m=None
def ld(p):return np.asarray(ImageOps.exif_transpose(Image.open(p)).convert('RGB'))
FACE={'aurhand','green','greeng','two','water','sun','ronin','lens','soft','cam','flofinal'}
for k,q in L.items():
    if only and k not in only:continue
    s=ld(q['src']);H,W=s.shape[:2];x,y,w,h=(q[c] for c in'xywh');pad=round(.04*max(w,h))
    x0,y0,x1,y1=max(0,x-pad),max(0,y-pad),min(W,x+w+pad),min(H,y+h+pad);lo=s[y0:y1,x0:x1]
    n=os.path.basename(q['src'])[:-4];hi=None;how=''
    for p in O.get(n,[]):
        g=ld(p);f=g.shape[1]/W
        if f<1.2 or abs(g.shape[0]/H-f)>.02:continue
        c=g[round(y0*f):round(y1*f),round(x0*f):round(x1*f)];e=np.abs(cv2.resize(c,(lo.shape[1],lo.shape[0]),interpolation=3).astype(float)-lo).mean()
        if e<4:hi=c;how=f'original x{f:.2f} err {e:.2f}';break
    T=min(2.6,max(2.0,2400/max(w,h)))if max(w,h)<1500 else max(1.5,3000/max(w,h));T=min(T,3.2) # target scale
    tw,th=round(lo.shape[1]*T),round(lo.shape[0]*T)
    if hi is None or hi.shape[1]<tw*.75:
        base=hi if hi is not None else lo
        m=m or Realesrgan(gpuid=0,model=4)
        src=cv2.fastNlMeansDenoisingColored(base,None,2,3,5,15);up=np.asarray(m.process_pil(Image.fromarray(src))).astype('float32')
        u=cv2.resize(up,(tw,th),interpolation=3);z=cv2.resize(base,(tw,th),interpolation=cv2.INTER_LANCZOS4).astype('float32')
        u=u-cv2.GaussianBlur(u,(0,0),10)+cv2.GaussianBlur(z,(0,0),10);mix=.6 if k in FACE else .85
        r=u*mix+z*(1-mix);how+=' +esrgan'
    else:r=cv2.resize(hi,(tw,th),interpolation=3).astype('float32')
    Image.fromarray(r.clip(0,255).astype('uint8')).save(f'{OUT}/{k}.png')
    q['crop']=[round((x-x0)*T),round((y-y0)*T),round(w*T),round(h*T)];q['T']=T;json.dump(q,open(f'{OUT}/{k}.json','w'));print(k,how or 'x',r.shape[:2],'T %.2f'%T,flush=True)
