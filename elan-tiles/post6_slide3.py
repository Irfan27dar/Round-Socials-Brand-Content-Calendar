"""Slide 3 of the Élan 'Nickelloh' carousel: woman at a lit mirror in a shimmery dress, softly blurred (Envato, look_studio)."""
src=open("site_carousels.py",encoding="utf-8").read().split("# A. Coming soon")[0]; exec(src)
D="../../elan-site-reels/"
def bokeh(a, r):
    """Lens blur: a disc, weighted to the highlights, so sequins turn into soft points of light."""
    h,w=a.shape[:2]; p=int(r)+2; b=np.pad(a,((p,p),(p,p),(0,0)),mode="edge"); H2,W2=b.shape[:2]
    yy,xx=np.mgrid[-p:p+1,-p:p+1]; d=(r+.5-np.hypot(yy,xx)).clip(0,1); k=np.zeros((H2,W2)); k[:2*p+1,:2*p+1]=d/d.sum(); k=np.roll(k,(-p,-p),(0,1)); K=np.fft.rfft2(k)
    e=(b/255.)**5
    return np.stack([np.fft.irfft2(np.fft.rfft2(e[...,c])*K,s=(H2,W2)) for c in range(3)],-1)[p:p+h,p:p+w].clip(0,1)**.2*255
def make(rd=6, rf=12, ph=950, fx=.8, k=.4, sat=.5):
    """The photo sits low on the slide (ph px tall) so both figures and the dress stay readable; its top edge melts into a plain shade for the quote."""
    im=cover(Image.open(D+"stock/mirror-shimmer-dress.jpg").convert("RGB"),(W,ph),(fx,.5),1.0); top=H-ph
    full=np.pad(np.asarray(im),((top,0),(0,0),(0,0)),mode="edge"); fi=Image.fromarray(full)
    near,far=bokeh(full.astype(np.float64),rd),np.asarray(fi.filter(ImageFilter.GaussianBlur(rf))).astype(np.float64)
    vfar=np.asarray(fi.filter(ImageFilter.GaussianBlur(70))).astype(np.float64); vfar[:]=vfar[:top].mean((0,1)); y=np.arange(H,dtype=float)
    ss=lambda t:(lambda u:u*u*(3-2*u))(t.clip(0,1))
    m=ss((y-top-ph*.55)/(ph*.15))[:,None,None]; a=far*(1-m)+near*m
    q=ss((top+50-y)/90)[:,None,None]; a=a*(1-q)+vfar*q
    im=warmify(expose(Image.fromarray(a.clip(0,255).astype(np.uint8)),.93,sat),k)
    sh=.80*(1-ss((y-top*.75)/(ph*.42)))
    im=Image.composite(Image.new("RGB",im.size,(62,48,36)),im,Image.fromarray((np.repeat(sh[:,None],W,1)*255).astype(np.uint8)))
    strip(im,"NICKELLOH")
    lines(im,165,"“That moment when a woman\nleaves, shoulders back, and\nwalks into the room like it\nwas waiting for her.”",42,x=64,al="l",wt=400,lead=1.36)
    return im
if __name__=="__main__": make().save(D+"carousels/b3 shimmer dress.jpg",quality=94,subsampling=0)
