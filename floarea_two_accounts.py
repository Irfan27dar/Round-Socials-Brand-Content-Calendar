from brandlib import *
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
import datetime as dt
wb=load_workbook(F); COL="7A1F2B"
HDR=["Brand","Account","Post #","Publish date","Day","Format","Pillar","Concept","On-screen text / headline","Caption draft","Instagram reference","Pinterest reference","Needs shoot?","Assigned to","Due date","Client status","Production status"]
W=[10,24,7,12,6,10,16,52,28,40,56,58,26,12,12,12,14]
def tab(name, cols, rows, widths, after):
    if name in wb.sheetnames: del wb[name]
    s=wb.create_sheet(name, wb.sheetnames.index(after)+1); s.append(cols)
    for c in s[1]: c.fill=PatternFill("solid",fgColor=COL); c.font=Font(bold=True,color="FFFFFF"); c.alignment=Alignment(wrap_text=True,vertical="center")
    for r in rows: s.append(list(r))
    for i,w in enumerate(widths,1): s.column_dimensions[get_column_letter(i)].width=w
    for row in s.iter_rows(min_row=2):
        for c in row: c.alignment=Alignment(wrap_text=True,vertical="top")
    s.freeze_panes="E2"; s.auto_filter.ref=s.dimensions
# ---- main: keep the 13 existing main rows, replace the 7 event slots
old=wb["Floarea Jan posts"]; oh=[c.value for c in old[1]]; g=lambda r,k: old.cell(r,oh.index(k)+1).value
keep={}
for r in range(2,old.max_row+1):
    n=g(r,"Post #")
    keep[n]=tuple(g(r,k) for k in ["Format","Pillar","Concept","On-screen text / headline","Caption draft","Instagram reference","Pinterest reference","Needs shoot?"])
FL="No foam or empty stands in frame"
new_main={
2:("Reel","Unboxing","Recipient lifts the lid of a forever-rose box; close on her face, then the roses. 8s","They outlast the chocolates","Blossoms that last. Delivered in 60 minutes.",ig(("DW1lPFeiCs2","Darcey premium roses, 129k")),pins(("817966351075441295","hand lifting preserved-rose box"),("1089941547344678543","rose dome unboxing, video")),"Yes - 30 min"),
4:("Reel","Studio","A morning in the Floarea studio: buckets, stems, wrapping, van loaded. Quick cuts, natural light","Before your doorbell rings","This is what 60 minutes looks like from our side.",ig(("DeHNPgHAJMZ","Amore making clip, 17.6k")),pins(("130956301658769266","team working with flowers, video")),"Yes - studio, 1 hour. "+FL),
7:("Carousel","Guide","Which bouquet for which occasion: sorry, thank you, congratulations, just because, I love you","Say it properly","Five occasions, five bouquets. Save for the next time words aren't enough.",ig(("@blissflowerboutique","occasion guides")),pins(("1094163672043225863","luxury flower boutique grid"),("654288652156297032","macro petals with serif")),"Product stills"),
8:("Reel","Engagement","Our biggest bouquet built stem by stem with a counter on screen; final reveal","Guess how many roses","Closest guess in the comments gets a surprise.",ig(("DegTXYLipxp","Flowers.ae oversized gesture, 458k")),pins(("955466877223921574","large bouquet held, video")),"Yes - studio, 45 min; prize needs approval"),
9:("Static","Proof","Real customer message on a clean card over a bouquet still (with permission)","\"(real customer message)\"","The messages we keep 🤍",ig(("@darceyflowers","customer posts")),pins(("908179081092491875","large serif over roses")),"No - design"),
15:("Static","Locations","Still of the Floarea boutique at FIVE, one line","Find us at FIVE Palm Jumeirah and FIVE Luxe JBR","Walk in, or we come to you in 60 minutes.",ig(("@blissflowerboutique","store posts")),pins(("1097682109242489433","dark, rich rose display")),"Yes - on site, 20 min"),
19:("Reel","Valentine's teaser","Macro red roses in slow motion, date appears at the end","14.02","You know what to do.",ig(("DW1lPFeiCs2","Darcey rose film, 129k")),pins(("957226095828241068","dark red roses, video"),("654288652156297032","macro petals")),"Yes - studio macro, 30 min"),
}
MA="@floareauae"; rows=[]
for n in range(1,21):
    p=new_main.get(n,keep[n]); d=dt.date(2027,1,DAYS[n-1])
    rows.append(["Floarea",MA,n,d.isoformat(),d.strftime("%a"),*p,"","","Pending","Not started"])
tab("Floarea Jan posts",HDR,rows,W,"Floarea findings")
# ---- events: 20 posts
EVN="@floarea.events"; CO=EVN+" (Collab with @floareauae)"
OWN=ig(("@floarea.events","own grid"))
ev=[
(EVN,"Static","Brand","Hero still of a finished event room","Flowers for moments worth gathering for","Weddings, private parties, corporate events in Dubai. Enquire by DM.",ig(("@darcey_events","events grid")),pins(("9359111720385668","white florals and crystal, video"),("118008452731801683","reflective aisle, video")),"Existing event photos. "+FL),
(CO,"Reel","Story reel","He leads her in, hands held, eyes closed; reveal of the room; her reaction. Flowers and decor carry most of the screen time","He said it was just dinner","Some plans are worth keeping secret 🤍",ig(("DfmELiTx9WR","Pop Shop reveal, 177k"),("DgPv16kxX3N","Marry Me Dubai, 229k")),pins(("796011302918208737","couple in candle-lit room, video"),("635077984995862010","dark candle path, video")),"Yes - couple + full set-up, half day"),
(EVN,"Carousel","What we do","Three slides, three event types, one real photo each: weddings, private parties, corporate","Weddings. Private parties. Corporate.","One team for all three. Swipe.",ig(("@darcey_events","service posts")),pins(("179581103890487728","gold wedding table, video"),("504614333269844832","branded flower installation")),"Existing event photos"),
(CO,"Reel","Walk-through","One continuous gimbal move through a finished set-up, door to centrepiece, no cuts","The grand arrival","Walk in with us.",ig(("Deq9UdRh73_","Pop Shop at Atlantis, 155k")),pins(("863283822378201846","red rose arch reveal, video"),("585468020327920462","rooftop set-up at dusk, video")),"Same day as post 2"),
(EVN,"Static","Corporate","Corporate welcome florals still (name the client only with permission)","Before the first handshake, the room has already said welcome","Corporate florals, delivered and installed.",OWN,pins(("986288387166803040","branded floral cubes"),("504614333269844832","flower cloud on plinth")),"Existing corporate photos"),
(EVN,"Reel","Time-lapse","Empty room to finished event in 10 seconds, locked-off camera, ends on a slow push-in","Empty at 2pm. Ready by 6.","What four hours and a van of flowers can do.",ig(("Dfeh5-4R_Wb","Proposal Dubai, 174k")),pins(("522417625540520903","team installing, video"),("130956301658769266","set-up in progress, video")),"Time-lapse at next event. "+FL),
(EVN,"Carousel","Behind the scenes","How a Floarea event comes together: brief, flowers chosen, build, lighting, the moment","From a message to the moment","Five steps, one evening people remember.",ig(("Dfeh5-4R_Wb","Proposal Dubai, 174k")),pins(("1071716042583972022","planner POV of finished set-up")),"Photos during a build. "+FL),
(EVN,"Reel","Hook + build","Typed hook over quick cuts of an event build ending on the finished room","Your event deserves a team","We plan it, build it and light it. You walk in.",ig(("Dfeh5-4R_Wb","Proposal Dubai hook, 174k"),("DdjewQGN1vP","72.4k")),pins(("928234173218113914","florist finishing an arch, video")),"B-roll at next event"),
(EVN,"Static","Proof","Real thank-you message from an event client over a still of their set-up (with permission)","\"(real client message)\"","The messages we keep. Enquire by DM for your date.",ig(("@thepopshopae","client reaction posts")),pins(("908179081092491875","large serif over roses")),"No - design"),
(EVN,"Reel","Wedding","Slow glide down a long wedding table: candles, florals, place settings; music-led, no text until the end","Every seat, considered","Wedding florals by Floarea.",ig(("@darcey_events","wedding reels")),pins(("189010515618855683","long candle-lit table, video"),("770889661258027583","reception florals, video")),"Next wedding or styled table"),
(EVN,"Carousel","Private parties","Birthday set-ups, three styles: romantic, golden, playful - real past work","Three ways to say happy birthday","Hotel room, villa or yacht. We set it up before they arrive.",OWN,pins(("947585577857332050","petal and candle room")),"Existing birthday photos"),
(EVN,"Reel","Craft","Florist's hands building a staircase or arch garland, stem by stem; macro, sound-led","Made on site, by hand","Sound on.",ig(("DeHNPgHAJMZ","Amore making clip, 17.6k")),pins(("604115737563501740","florist building a floral column, video"),("547468898475038755","arch being dressed, video")),"At next install. "+FL),
(EVN,"Static","Installations","Staircase or entrance florals still from past work","Make an entrance","Staircases, doorways, arches. Enquire by DM.",OWN,pins(("1000221398497486047","floral column installation")),"Existing photos"),
(EVN,"Reel","Corporate","Brand event from load-in to doors open: 5 shots, ends on guests arriving","Doors open in 3, 2, 1","Brand launches and corporate dinners, florals handled.",ig(("Df4rgLnsYXY","Bliss x Crate & Barrel, 171k")),pins(("553168766752734845","suspended floral installation over a gala, video"),("428616089561049685","florist building an installation, video")),"Next corporate event; client permission"),
(EVN,"Static","Brand","Table florals still with the three event types in one line","Weddings. Private parties. Corporate events.","Flowers for moments worth gathering for.",ig(("@darcey_events","brand stills")),pins(("1094163672043225863","boutique grid look")),"Existing event photos. "+FL),
(EVN,"Carousel","Valentine's","Valentine's room set-ups: three options for home, hotel or rooftop (names and prices from client)","Valentine's, set up for you","Limited dates around 14 February. Enquire early.",ig(("DfmELiTx9WR","Pop Shop, 177k")),pins(("863283822378201846","rose arch 'will you marry me'"),("947585577857332050","petal room")),"Past set-up photos"),
(CO,"Reel","Story reel","He plans it alone: picks the flowers, sets the room, waits. She walks in. (Client's own reference line)","Boys talk, men act 🤍","Plan yours with Floarea.",ig(("DgPv16kxX3N","Marry Me Dubai, 229k"),("Dfeh5-4R_Wb","Proposal Dubai, 174k")),pins(("796011302918208737","couple in candle room"),("863283822378201846","rose arch reveal")),"Second set-up or footage from post 2"),
(EVN,"Static","Booking","Enquiry card for February dates and Ramadan gatherings (Ramadan expected around 8 Feb 2027)","Now booking February and Ramadan gatherings","Iftar tables, suhoor evenings, Valentine's. DM your date.",ig(("@darcey_events","booking posts")),pins(("908179081092491875","serif announcement over florals")),"No - design"),
(EVN,"Reel","First look","Guests' or the host's first look as the doors open; reactions, then the room","You haven't seen the room yet","But you're already reaching for your camera 🌸",OWN,pins(("9359111720385668","white florals and crystal, video"),("118008452731801683","aisle reveal, video")),"At next event; guest consent"),
(EVN,"Carousel","Ramadan","Ramadan table florals: four ideas for iftar and suhoor gatherings","Flowers for the iftar table","Four looks. One call. Enquire by DM.",ig(("@darcey_events","seasonal posts")),pins(("179581103890487728","gold-toned table florals"),("189010515618855683","candle-lit long table")),"Styled table shoot, 1 hour"),
]
rows=[]
for n,(a,*p) in enumerate(ev,1):
    d=dt.date(2027,1,DAYS[n-1]); rows.append(["Floarea",a,n,d.isoformat(),d.strftime("%a"),*p,"","","Pending","Not started"])
tab("Floarea Events Jan posts",HDR,rows,W,"Floarea Jan posts")
from collections import Counter; print("events",Counter(r[5] for r in rows))
# ---- stories: main (existing, reset account) + events (new 30)
t=wb["Floarea Jan stories"]; h=[c.value for c in t[1]]
for r in range(2,t.max_row+1): t.cell(r,h.index("Account")+1).value=MA
wk={0:("Poll","Which set-up: candles or roses?"),1:("Build clip","5s of an installation going up"),2:("Feed reshare + question box","Share today's post, 'Planning an event? Ask us'"),3:("Client reaction","Reshare a tagged story or thank-you message"),4:("Dates open","Available dates this month + DM sticker"),5:("Set-up of the week","One finished event, slow pan"),6:("Detail","Macro of table florals with one line")}
S=[]
for i in range(30):
    d=dt.date(2027,1,2)+dt.timedelta(days=i); k,desc=wk[d.weekday()]
    S.append(["Floarea",EVN,i+1,d.isoformat(),d.strftime("%a"),k,desc,"Template: "+k,"","Pending","Not started"])
tab("Floarea Events Jan stories",["Brand","Account","Story #","Date","Day","Type","What it is","Design template","Assigned to","Client status","Production status"],S,[10,22,8,12,6,26,60,30,12,12,14],"Floarea Jan stories")
# ---- findings, brands, workload
f=wb["Floarea findings"]
for r in range(2,f.max_row+1):
    if f.cell(r,1).value=="Two accounts, one brand":
        f.cell(r,2).value="Main @floareauae: 2,562 followers. Events @floarea.events: 28 posts, 15 followers, reels at 33-287 views; its grid already shows corporate florals, staircase and entrance installs, Christmas trees and birthday rooms. Quota is 20 posts per account per month (confirmed by lead, 30 Nov 2026)."
        f.cell(r,3).value="Separate 20-post tabs for each account. Three event reels go out as Collab posts with the main account so its audience feeds the events account. I added 30 stories for the events account too - confirm the story quota."
b=wb["Brands"]
for r in b.iter_rows(min_row=2):
    if r[0].value=="Floarea": r[3].value="40: 20 main + 20 events"; r[4].value="30 main + 30 events (confirm)"
w=wb["Workload"]
for r in w.iter_rows(min_row=2):
    if r[0].value=="Feed posts per month": r[1].value=160; r[2].value="7 brands x 20, plus 20 for Floarea's events account"
    if r[0].value=="Feed posts to finish per working day": r[1].value=7.3; r[2].value="160 / 22, across 4 people = ~1.8 each"
wb.save(F); print(wb.sheetnames[9:16])
