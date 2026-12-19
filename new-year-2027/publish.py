"""Put the set in the calendar base data, the image folders and the client folders."""
import json,os,shutil
from PIL import Image
from data import A
G='../grids/';H=G+'content-grids.html';h=open(H).read();i=h.index("const MONTHS=")+13;M,e=json.JSONDecoder().raw_decode(h[i:])
R=os.path.expanduser('~/Documents/Projects/round media/')
for k,(hd,fo,mi,n,sn,cl,p,hl,cap,pc,sc,st,goal,stick,when) in A.items():
    b=next(b for b in M[mi]['brands'] if (b.get('handle') or b.get('h'))==hd)
    P=Image.open(f'out/{k}_post.jpg');S=Image.open(f'out/{k}_story.jpg')
    (P if k=='roundsocial' else P.resize((648,810),Image.LANCZOS)).save(f'{G}{fo}/{n:02}.jpg',quality=90)
    os.makedirs(f'{G}{fo}-stories',exist_ok=True);q=88;sp=f'{G}{fo}-stories/{sn:02}.jpg'
    while True:
        S.save(sp,quality=q)
        if os.path.getsize(sp)<440000:break
        q-=4
    b['posts']=[x for x in b['posts'] if x['n']!=n]+[dict(n=n,iso='2027-01-01',d='Fri 1 Jan',f='Static',p=p,c=pc,h=hl,cap=cap,ig=[],pin=[],shoot='No - ready',collab=False,img=f'{fo}/{n:02}.jpg')]
    im=f'{fo}-stories/{sn:02}.jpg'
    b['stories']=[x for x in b.get('stories') or [] if x.get('img')!=im]+[dict(iso='2027-01-01',t='Static',w=f"{hl if 0 else 'New Year 2027'}. Artwork ready. On screen: '{st}' Add when posting: {stick}",img=im,dir=dict(goal=goal,frames=[sc],text=st,sticker=stick,post=when))]
    if cl:
        tag='@floarea.events ' if k=='events' else '@floareauae ' if k=='floarea' else ''
        B=f"{R}{cl}/December Calendar"+(f"/{hd}" if cl=='Floarea' else '');a=B+'/Posts';c=B+'/Stories/01 Jan';tag=''
    else: tag='';a=c='../rs-jan/Final/01 Jan Fri - Happy New Year'
    os.makedirs(a,exist_ok=True);os.makedirs(c,exist_ok=True)
    shutil.copy(f'out/{k}_post.jpg',f'{a}/01 Jan - {tag}Happy New Year.jpg');shutil.copy(f'out/{k}_story.jpg',f'{c}/{tag}Happy New Year story.jpg');open(f'{a}/01 Jan - {tag}Happy New Year (caption).txt','w').write(cap+'\n');print(k,a,q)
open(H,'w').write(h[:i]+json.dumps(M,ensure_ascii=False)+h[i+e:])
