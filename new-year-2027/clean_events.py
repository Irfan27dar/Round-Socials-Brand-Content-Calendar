"""Take the floor scuffs off the Floarea Events story. Petals stay untouched."""
import cv2,numpy as np,sys
src,dst=sys.argv[1:3]
im=cv2.imread(src);lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(int)
bl=cv2.cvtColor(cv2.medianBlur(im,61),cv2.COLOR_BGR2LAB).astype(int);d=bl[...,0]-lab[...,0]
petal=cv2.dilate((lab[...,1]>146).astype(np.uint8),np.ones((3,3)))
m=((d>6)&(petal==0)).astype(np.uint8)
k=np.zeros_like(m)
for x0,y0,x1,y1 in((840,1480,1030,1590),(780,1640,965,1800),(900,1885,1080,1920)):k[y0:y1,x0:x1]=m[y0:y1,x0:x1]
n,lb,st,_=cv2.connectedComponentsWithStats(((d>9)&(cv2.dilate(petal,np.ones((9,9)))==0)).astype(np.uint8))
for i in range(1,n):
    x,y,w,h,a=st[i]
    if y>1200 and 6<a<170 and max(w,h)<20:k[lb==i]=1
k=cv2.dilate(k,np.ones((9,9)));k[petal==1]=0
o=cv2.inpaint(im,k*255,5,cv2.INPAINT_TELEA)
w=cv2.GaussianBlur(k.astype(np.float32),(0,0),2)[...,None]
o=np.clip(o+np.random.default_rng(1).normal(0,1.6,o.shape[:2])[...,None]*w,0,255).astype(np.uint8)
cv2.imwrite(dst,o,[cv2.IMWRITE_JPEG_QUALITY,94,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
cv2.imwrite(sys.argv[3],np.hstack([im[1300:],o[1300:]]))
