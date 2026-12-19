"""Round Social team: Happy New Year 2027, one post (1080x1350, RS 1080x1440) + one story (1080x1920) per account.
uv run -q --with pillow python make.py [id ...]   (headless Chrome; ITC Avant Garde is live from Adobe Fonts)"""
import subprocess,sys,os,tempfile
from PIL import Image
P={} # id: (w,h,html)
def s(i,w,h,css,html):P[i]=(w,h,f'<section id="{i}" style="width:{w}px;height:{h}px;{css}">{html}</section>')
ph=lambda f,pos='50% 50%',size='cover',x='':f'<div class=ph style="background:url(img/{f}) {pos}/{size} no-repeat;{x}"></div>'
T=lambda st,h,c='':f'<div class="t {c}" style="{st}">{h}</div>'
# Floarea: big 2027 behind the real rose dome
s('floarea_post',1080,1350,'',ph('fl_post.jpg')+T('top:118px;font:500 60px/1 M;letter-spacing:-.025em;color:#3B2F28','Happy New Year')+T('top:204px;font:500 452px/1 M;letter-spacing:-.065em;color:#D9BE97;left:-40px;right:-14px;white-space:nowrap','2027')+ph('fl_post_cut.png',size='100% 100%'))
s('floarea_story',1080,1920,'',ph('fl_story.jpg')+'<div class=ph style="background:linear-gradient(180deg,rgba(60,38,22,.34),rgba(60,38,22,.10) 30%,rgba(60,38,22,0) 40%)"></div>'+T('top:262px;font:600 104px/1.08 M;letter-spacing:-.035em;color:#fff','2027 is here.')+T('top:392px;font:500 46px/1.3 M;letter-spacing:-.015em;color:#fff','It brought flowers.<br>Happy New Year.'))
# Floarea events
s('events_post',1080,1350,'',ph('ev_post.jpg','58% 66%','1190px auto')+'<div class=ph style="background:linear-gradient(0deg,rgba(236,222,212,.96) 12%,rgba(236,222,212,.82) 22%,rgba(236,222,212,0) 42%)"></div>'+T('bottom:150px;font:600 92px/1.06 M;letter-spacing:-.035em;color:#5A2A2E','Happy New Year')+T('bottom:88px;font:500 38px/1.3 M;letter-spacing:-.01em;color:#5A2A2E','Here’s to more reasons to celebrate in 2027.'))
s('events_story',1080,1920,'',ph('ev_story.jpg','0% 100%','1180px auto')+'<div class=ph style="background:linear-gradient(180deg,rgba(252,243,238,.98) 0,rgba(252,243,238,.96) 30%,rgba(252,243,238,0) 47%)"></div>'+T('top:322px;font:600 96px/1.08 M;letter-spacing:-.035em;color:#5A2A2E','That was<br>some party.')+T('top:552px;font:500 46px/1.3 M;letter-spacing:-.01em;color:#5A2A2E','Happy New Year.'))
# Elan: quiet, small capitals, lots of air
W=lambda st,w:f'<img src=img/elan_word_c.png style="position:absolute;width:{w}px;{st}">'
s('elan_post',1080,1350,'',ph('el_post.jpg','0% 50%','auto 1350px')+'<div class=ph style="background:linear-gradient(90deg,rgba(240,232,222,.42),rgba(240,232,222,.18) 34%,rgba(240,232,222,0) 48%)"></div>'+T('left:72px;right:auto;top:322px;text-align:left;font:600 22px/1 M;letter-spacing:.26em;color:#4A3B2E','HAPPY NEW YEAR')+T('left:64px;right:auto;top:368px;text-align:left;font:300 148px/1 M;letter-spacing:-.02em;color:#4A3B2E','2027')+T('left:72px;right:auto;top:536px;text-align:left;font:500 25px/1.5 M;letter-spacing:.02em;color:#4A3B2E','This is the year.')+W('left:72px;bottom:76px',128))
s('elan_story',1080,1920,'',ph('el_story.jpg','30% 50%','auto 1920px')+T('left:96px;right:auto;top:600px;text-align:left;font:600 26px/1 M;letter-spacing:.2em;color:#4A3B2E','HAPPY<br><br>NEW YEAR')+T('left:86px;right:auto;top:730px;text-align:left;font:300 126px/1 M;letter-spacing:-.04em;color:#4A3B2E','2027')+T('left:96px;right:auto;top:884px;text-align:left;font:500 38px/1.4 M;color:#4A3B2E','Coming soon.')+W('left:96px;top:300px',190))
# Aurique: Dubai life, no product
s('aurique_post',1080,1350,'',ph('au_post.jpg','50% 0%','1080px auto')+'<div class=ph style="background:linear-gradient(0deg,rgba(6,42,48,.86),rgba(6,42,48,.55) 20%,rgba(6,42,48,0) 42%)"></div>'+T('bottom:166px;font:600 128px/1 R;letter-spacing:-.01em;color:#fff','Hello, 2027.')+T('bottom:92px;font:500 36px/1.3 M;color:#fff','Happy New Year from Dubai'))
s('aurique_story',1080,1920,'',ph('au_story.jpg')+T('top:318px;font:600 112px/1.08 R;color:#0C5158','Day one.<br>No alarm.')+T('top:600px;font:500 46px/1.35 M;color:#0C5158','Happy New Year.'))
# Clean Freak
CF='left:84px;right:60px;text-align:left;'
s('cleanfreak_post',1080,1350,'',ph('cf_post.png')+T(CF+'top:96px;font:600 88px/1.05 M;letter-spacing:-.03em;color:#fff','Stepping into 2027.<br>Covers on.')+T(CF+'top:304px;font:400 38px/1.3 Poppins;color:#fff','Happy New Year, Dubai'))
s('cleanfreak_story',1080,1920,'',ph('cf_story.jpg')+T(CF+'top:330px;font:600 104px/1.05 M;letter-spacing:-.032em;color:#0063a3','Good party?')+T(CF+'top:470px;font:400 46px/1.35 Poppins;color:#0063a3','Leave the confetti to us.<br>Happy New Year, Dubai.'))
# Round Social: flat colour, real cut-outs, brand fonts
D=lambda t,top:f'<div style="position:absolute;left:40px;top:{top}px;font:400 590px/1 AG;letter-spacing:-.075em;color:#FB9DB6;white-space:nowrap">{t}</div>'
s('roundsocial_post',1080,1440,'background:#BFEBAC',D('20',20)+D('27',480)+'<img src=../rs-jan/img/cut_water.png style="position:absolute;right:40px;bottom:-2px;height:1150px">'+T('left:66px;right:auto;bottom:78px;text-align:left;font:400 78px/1.08 AG;letter-spacing:-.04em','Show us your<br><i>good side.</i>')+T('left:68px;right:auto;bottom:262px;text-align:left;font:400 40px/1 AG;letter-spacing:-.03em','Happy New Year'))
s('roundsocial_story',1080,1920,'background:#B1D4E1',T('top:270px;font:400 150px/1 AG;letter-spacing:-.045em','First shot')+T('top:422px;font:400 150px/1 AG;letter-spacing:-.045em','of <i>2027.</i>')+T('top:600px;font:400 48px/1.2 AG;letter-spacing:-.03em','Happy New Year.')+'<img src=../rs-jan/img/cut_cam.png style="position:absolute;left:-3px;top:560px;width:1086px">')
css='''@font-face{font-family:M;src:url(img/M.ttf);font-weight:100 900}@font-face{font-family:R;src:url(img/R.ttf);font-weight:300 700}
@font-face{font-family:AG;src:local("ITCAvantGardePro-Bold")}@font-face{font-family:PI;src:url(img/PI.ttf);font-weight:400 900}
*{box-sizing:border-box;margin:0}body{font-variant-numeric:lining-nums}section{position:relative;overflow:hidden;color:#141312}.ph{position:absolute;inset:0}.t{position:absolute;left:60px;right:60px;text-align:center}i{font:italic 600 1.06em/0 PI;letter-spacing:-.02em}'''
if __name__=='__main__':
    from PIL import Image
    w=Image.open('img/elan_word.png').convert('L');c=Image.new('RGBA',w.size,(74,59,46,0));c.putalpha(w);c.save('img/elan_word_c.png')
    os.makedirs('out',exist_ok=True)
    for i in sys.argv[1:] or P:
        W_,H_,h=P[i];t=f'_{i}.html';open(t,'w').write(f'<!doctype html><meta charset=utf8><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400&display=block" rel=stylesheet><style>{css}</style>{h}')
        subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--hide-scrollbars","--allow-file-access-from-files",f"--user-data-dir={tempfile.mkdtemp()}","--virtual-time-budget=8000",f"--window-size={W_},{H_}",f"--screenshot=out/{i}.png","file://"+os.path.abspath(t).replace(' ','%20')],stdout=-3,stderr=-3,timeout=90)
        im=Image.open(f'out/{i}.png').convert('RGB');im.save(f'out/{i}.jpg',quality=94,subsampling=0);os.remove(t);os.remove(f'out/{i}.png');print(i,im.size)
