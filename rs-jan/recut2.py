"""Step 2: fresh BiRefNet mask on the hi-res crop, edge snapped to the photo, old background colour removed from the rim."""
import sys,json,glob,os,numpy as np,cv2
from PIL import Image
from rembg import new_session,remove
from pymatting import estimate_foreground_ml
def guided(I,p,r,eps):
    b=lambda x:cv2.blur(x,(2*r+1,2*r+1));g=I@np.float32([.299,.587,.114]);mi,mp=b(g),b(p);a=(b(g*p)-mi*mp)/(b(g*g)-mi*mi+eps);return b(a)*g+b(mp-a*mi)
D=sys.argv[1];only=sys.argv[2:];ss=new_session('birefnet-general')
for p in sorted(glob.glob(D+'/*.json')):
    k=os.path.basename(p)[:-5]
    if only and k not in only:continue
    q=json.load(open(p));im=Image.open(f'{D}/{k}.png').convert('RGB');I=np.asarray(im).astype('float32')/255;H,W=I.shape[:2]
    a=np.asarray(remove(im,session=ss,only_mask=True)).astype('float32')/255
    # drop stray islands
    n,lb,st,_=cv2.connectedComponentsWithStats((a>.3).astype('uint8'));big=st[1:,4].max() if n>1 else 1
    keep=np.isin(lb,[i for i in range(1,n) if st[i,4]>big*.012]);keep=cv2.dilate(keep.astype('uint8'),np.ones((9,9)));a=a*keep
    # snap to the picture: guided filter on colour at two sizes
    r=max(4,round(max(H,W)/400));g=guided(I,a,r,2e-4);g=g*.7+a*.3
    g=np.clip((g-.30)/.52,0,1);g=g*g*(3-2*g)                     # tighter, slightly inside the old edge
    F=estimate_foreground_ml(I.astype('float64'),g.astype('float64'))
    solid=(cv2.erode(g,np.ones((5,5)))>.98)[...,None];F=np.where(solid,I,F)
    x,y,w,h=q['crop'];o=np.dstack([F,g]).clip(0,1);o=(o[y:y+h,x:x+w]*255+.5).astype('uint8')
    Image.fromarray(o,'RGBA').save(f'{D}/out_{k}.png');print(k,o.shape,flush=True)
