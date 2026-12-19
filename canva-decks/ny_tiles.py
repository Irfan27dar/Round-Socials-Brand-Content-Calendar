"""One temp PPTX holding every changed Round Social tile + the New Year tiles (one picture per slide, slide order = ny_order.json)."""
import io,json,glob,os
from PIL import Image
from pptx import Presentation
from pptx.util import Emu
G='../grids/';L=[]
for k in open('/private/tmp/claude-501/s/148793567607/scratchpad/cut/ch.txt').read().split():
    k=os.path.basename(k)[:-4]
    if k[:2]=='03':continue
    L.append((k,f'../rs-jan/slides/{k}.png'))
for n in (25,26,27,29,30,31):L.append((f'r{n}',G+f'roundsocial-2027-01/{n}.jpg'))
for k in('aurique','floarea','events','elan','cleanfreak'):L.append(('ny_'+k,f'../new-year-2027/out/{k}_post.jpg'))
p=Presentation();p.slide_width=Emu(9000000);p.slide_height=Emu(12000000)
for k,f in L:
    im=Image.open(f).convert('RGB');im=im.resize((960,960*im.height//im.width),Image.LANCZOS) if im.width>960 else im
    b=io.BytesIO();im.save(b,'JPEG',quality=87,subsampling=0);b.seek(0);s=p.slides.add_slide(p.slide_layouts[6]);s.shapes.add_picture(b,0,0,width=Emu(9000000))
p.save('final/ny/RS tiles 19 Dec.pptx');json.dump([k for k,_ in L],open('final/ny/ny_order.json','w'));print(len(L),os.path.getsize('final/ny/RS tiles 19 Dec.pptx')/1e6)
