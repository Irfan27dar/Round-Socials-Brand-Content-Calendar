"""Step 4: finishing. Round the latte handle the photo cut off; drop the chef's loose plate so the jacket runs off the bottom."""
import numpy as np,cv2
from PIL import Image
a=np.asarray(Image.open('img/cut_latte_raw.png')).copy();h,w=a.shape[:2];y=np.where(a[:,w-1,3]>128)[0]
if len(y):
    print('flat edge',y.min(),y.max());y0,y1=y.min(),y.max();n=26;a=np.pad(a,((0,0),(0,n),(0,0)))
    c=(y0+y1)/2;r=(y1-y0)/2+1
    for j in range(y0,y1+1):
        e=n*np.sqrt(max(0,1-((j-c)/r)**2))
        for x in range(n):a[j,w+x,:3]=a[j,w-1,:3];a[j,w+x,3]=int(255*np.clip(e-x,0,1))
    al=cv2.GaussianBlur(a[...,3].astype('float32'),(0,0),1.2);a[:,w-30:,3]=al[:,w-30:];Image.fromarray(a).save('img/cut_latte.png')
c=Image.open('img/cut_chef.png')
if c.height/c.width>1.6:c.crop((0,0,c.width,round(c.height*.852))).save('img/cut_chef.png')
# Jar: the photo's own edge is soft, so give it one smooth fitted outline (straight sides, curved top and base, round corners)
im=Image.open('img/cut_jar.png');a=np.asarray(im).astype('float32');h,w=a.shape[:2];m=a[...,3]>128;yy,xx=np.mgrid[0:h,0:w]
def fit(u,v,deg):
    k=np.ones(len(u),bool)
    for _ in range(6):
        p=np.polyfit(u[k],v[k],deg);r=v-np.polyval(p,u);s=r[k].std()+.5;k=np.abs(r)<1.8*s
    return p
R=np.arange(int(h*.1),int(h*.9));C=np.arange(int(w*.12),int(w*.88))
L=fit(R,np.array([m[r].argmax() for r in R]),2);Rr=fit(R,np.array([w-1-m[r][::-1].argmax() for r in R]),2)
To=fit(C,np.array([m[:,c].argmax() for c in C]),2);Bo=fit(C,np.array([h-1-m[:,c][::-1].argmax() for c in C]),2);i=7
g=((xx>np.polyval(L,yy)+i)&(xx<np.polyval(Rr,yy)-i)&(yy>np.polyval(To,xx)+i)&(yy<np.polyval(Bo,xx)-i)).astype('float32')
q=int(h*.035);K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*q+1,2*q+1));g=cv2.morphologyEx(cv2.copyMakeBorder(g,q*2,q*2,q*2,q*2,0),cv2.MORPH_OPEN,K)[2*q:-2*q,2*q:-2*q];g=np.clip((cv2.GaussianBlur(g,(0,0),2)-.2)/.6,0,1)
hole=(~m)&(g>.5);rgb=a[...,:3].astype('uint8')
if hole.any():rgb=cv2.inpaint(rgb,cv2.dilate(hole.astype('uint8'),np.ones((7,7))),5,cv2.INPAINT_TELEA)
Image.fromarray(np.dstack([rgb,(g*255).astype('uint8')])).save('img/cut_jar.png');print('jar',hole.sum())
