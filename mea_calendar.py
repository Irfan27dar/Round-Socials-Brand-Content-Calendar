from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
import datetime as dt
wb = load_workbook("Content_Planning_Jan_2027.xlsx")
I="https://www.instagram.com/p/"; P="https://www.pinterest.com/pin/"; U="https://www.instagram.com/"
COL="6F8780"
def tab(name, cols, rows, widths, freeze="A2"):
    if name in wb.sheetnames: del wb[name]
    s = wb.create_sheet(name); s.append(cols)
    for c in s[1]: c.fill = PatternFill("solid", fgColor=COL); c.font = Font(bold=True, color="FFFFFF"); c.alignment = Alignment(wrap_text=True, vertical="center")
    for r in rows: s.append(r)
    for i,w in enumerate(widths,1): s.column_dimensions[get_column_letter(i)].width = w
    for row in s.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
    s.freeze_panes = freeze; s.auto_filter.ref = s.dimensions
# competitors
ws = wb["Competitors"]
for r in range(ws.max_row, 1, -1):
    if ws.cell(r,1).value == "mea Beauty Lounge": ws.delete_rows(r)
C=[("The Salon Dubai","Hair, nails, lashes; price-led, very active","thesalon.dubai","134k","~4.1k","Daily volume; stunt reel (SKIMS advent hidden under chairs) is the breakout","p/DftjEXeNdXc (52k)"),
("Tips & Toes","44-location nail/spa chain","tipsandtoesme","64.4k","~5k","Creator-hosted events (Pilates morning, Atlantis lunch) posted as collabs","p/DfIRrpnI_x_ (231k), p/DgIb40zI6f7 (207k), p/DfNaujdsndM (83k)"),
("Belle Femme","Luxury beauty since 1999, Jumeirah + home service","bellefemmedubai","56.3k","hidden on most","Influencer behind-the-scenes collab","p/Ddq9I4vOV4y (12.1k)"),
("SISTERS Beauty Lounge","8 UAE locations, homegrown","sistersbl","49.4k","~2k","Influencer blonde transformation collab; RSVP blow-dry event invite","p/DeBvKGaofmH (172k), p/DgJ_sOSITHi (12.6k)"),
("Reign Beauty Bar","Al Barsha salon","reignbeautybar_","28.6k","~480","High posting volume, low reach - example of what not to copy",""),
("Snob","Jumeirah Beach Road salon & spa","snob.ae","22.7k","~2k","Steady polished salon clips; no breakout","p/Db3Xu3ENigr (4.9k)"),
("Paulista Beauty Salon","Colour + extensions","paulista_beauty_salon","19.8k","~3k","Collabs with their stylist's personal account and with clients; 'watch the full transformation' reels","p/DeH5Cb5RYdv (1m, client collab), p/DdjsJBvKljb (84.4k), p/DeJjwjqquf- (52.5k), p/DgHuf4qIh_V (34.6k), p/DgSQw3QoVkF (29.3k)"),
("Pastels Salon","20-year Dubai salon, curly specialist","pastelssalon","14.1k","~1.8k","Client-posted glow-up collabs","p/DdWymw1gC9l (26.7k), p/Dc6HLf8ijNC (21.4k), p/DdoiD9ksXk0 (13.1k)"),
("The Nest Salon","Salon of the Year 2026, blondes + extensions","thenestdubai","13.3k","~1.35k","Closest positioning to mea; consistent, polished, modest reach","p/DezqywPsEeQ (3.2k)"),
("InHair by Indira Nobile","Blonde and balayage boutique","inhairsalondubai","766","~690","Small boutique; before/after collabs","p/DeW976DuTwk (3k)")]
for n,why,h,f,med,fmt,refs in C:
    links="; ".join(U+x.split(" ")[0]+"/ "+" ".join(x.split(" ")[1:]) for x in refs.split(", ")) if refs else ""
    ws.append(["mea Beauty Lounge",n,why,"Instagram check","@"+h,"Yes, 30 Nov 2026",f,fmt+f" | typical reel views {med}",links])
    for c in ws[ws.max_row]: c.alignment=Alignment(wrap_text=True,vertical="top")
ws.auto_filter.ref=ws.dimensions
tab("mea findings",["Finding","Evidence (Instagram, 30 Nov 2026)","What it means for mea's January calendar"],[
 ("mea baseline","@mea.beauty.lounge: 585 posts, 2,544 followers; last 20 reels 650-5,271 views, typical ~1.9k","mea's own reels already match accounts 5-20x its size (Snob ~2k, Pastels ~1.8k, SISTERS ~2k). The gap is followers and breakouts, not everyday quality."),
 ("Every breakout is a collab","Paulista 1m and 84k, SISTERS 172k, Tips & Toes 231k and 207k, Pastels 26.7k, Belle Femme 12.1k - all posted by a client, creator or stylist as a collab","Plan 3 collab reels: one creator visit, one stylist-account collab, one client glow-up. Needs client approval and a creator shortlist."),
 ("Events create creator content","Tips & Toes Pilates morning and Atlantis lunch; SISTERS RSVP blow-dry day","One small hosted morning at the salon in January gives several creator reels from one day."),
 ("Stunts travel","The Salon Dubai: gift hidden under salon chairs, 52k vs ~4k typical","One playful in-salon stunt with mea props (mug, candle)."),
 ("Full transformations with a payoff","Paulista 'watch to the end' reels 29-35k","Keep transformation reels, but open with the 'before' and hold the reveal to the end."),
 ("Humour is mea's own edge","mea's best reels are staff/client skits (5.2k, 3.9k, 3.7k); competitors rarely do this","Keep 2-3 skits; they are the brand's signature."),
 ("Volume alone does not work","Reign Beauty Bar: 3,399 posts, 28.6k followers, ~480 views a reel","20 strong posts beat daily filler."),
 ("Caveat","Public view counts can include paid boosts. Typical-views figures are my estimate from the 20 most recent reels. Belle Femme hides most counts.","Treat outliers as format ideas."),
],[30,70,70])
MT=I+"DecCYaIAGMY/ (mea's own top reel, 5.3k)"
Pn=lambda *a: " ; ".join(f"{P}{i}/ ({d})" for i,d in a)
Pp=[
 (1,"Static","Brand","New year still of the salon interior, small mea logo top-centre, serif line","Here's to your best hair year","A new year at mea. Book your first visit of 2027 - DM us 🤍",U+"thenestdubai/ (polished salon grid)",Pn(("1019572803154400682","salon interior with serif type"),("618048748910629626","soft New Year beauty layout")),"Existing interior shots or quick reshoot"),
 (2,"Reel","Humour skit","Single take, one static line: client mid-blow-dry checking her phone","POV: your only 2027 resolution is to stop cancelling your hair appointments","We'll hold you to it. DM to book ✨",MT,Pn(("644929609178711537","client-in-mirror framing, warm light")),"Yes - staff + client, 20 min"),
 (4,"Carousel","Education","The January Reset Edit: what festive season did to your hair and the 3 things that fix it","The January Reset Edit","Heat, parties, pool days. Here's how we bring hair back. Save this.",U+"thesalon.dubai/ (education carousels)",Pn(("824299538088583326","clean feed layout, muted green"),("1027454102540219570","post + carousel system")),"No - design"),
 (6,"Reel","Transformation","Blonde transformation: open on the 'before', 1.3s cuts through process, hold the reveal to the last 2s. Stabilised, natural warm grade","Wait for it","The blonde edit, January chapter.",I+"DgHuf4qIh_V/ (Paulista, 34.6k) ; "+I+"DeBvKGaofmH/ (SISTERS collab, 172k)",Pn(("705798572893769086","back-view reveal"),("4600356741565233408","in-chair back view in salon")),"Yes - colour client, half day"),
 (7,"Static","Nails","Milky nude manicure close-up, hand on mea mug or robe","Quiet luxury, ten times over","January nails are soft, clean and short. Book yours.",U+"tipsandtoesme/ (nail close-ups)",Pn(("1146588386415782705","milky nude, editorial"),("1122170432174247682","manicure in progress, close")),"Yes - 15 min at nail desk"),
 (9,"Reel","Creator collab","Dubai creator visit for a blonde refresh, posted as a Collab","(creator's own hook)","(creator's words)",I+"DdWymw1gC9l/ (Pastels client collab, 26.7k) ; "+I+"DeBvKGaofmH/ (SISTERS, 172k)",Pn(("13018286423722123","team styling client, editorial"),("807692514459648728","soft waves result shot")),"Creator shoots + our b-roll"),
 (11,"Carousel","Education","Things we wouldn't do to our own hair as professionals, part 2 (mea's existing series)","THINGS WE WOULDN'T DO TO OUR OWN HAIR","From the people who see the damage every day. Which one are you guilty of?",U+"mea.beauty.lounge/ (own series)",Pn(("936608053780783486","sage hair-content template set")),"No - design + existing photos"),
 (13,"Reel","Stylist personality","'I'm a nail artist but I'm also a...' - one take, labels pop on around the frame (mea's 3.7k format, new team member)","I'm a nail artist but I'm also a...","Therapist, hype woman, snack dealer.",MT,Pn(("761952830753019938","salon wide, stylist + client")),"Yes - 15 min"),
 (14,"Static","Proof","Real client review on a sage card over a result photo","\"(real client review)\"","Voices of mea 🤍",U+"mea.beauty.lounge/ ('voices of mea' highlight)",Pn(("1077908492065473171","review card over photo")),"No - design"),
 (16,"Reel","Treatment as feeling","Facial in warm low light, word-by-word text build, sound-led","how / a / mea / facial / feels","Sixty minutes of nobody needing anything from you.",MT,Pn(("866661522061117770","dark cinematic facial video"),("656399714470873487","top-down brush application")),"Yes - treatment room, 30 min"),
 (18,"Carousel","Team","The Colourist Edit: meet the colour team, one slide each with a signature look","Meet your colourist","Swipe to find your match.",U+"thenestdubai/ (team posts)",Pn(("369365606969899580","'Our Team' carousel"),("370350769381508111","team portrait in salon, moody")),"Yes - portraits, 1 hour"),
 (20,"Reel","Stylist collab","Colour transformation posted as a Collab with the stylist's personal account","Guess the 'before'","Colour by (stylist) at mea.",I+"DdjsJBvKljb/ (Paulista x stylist, 84.4k) ; "+I+"DeJjwjqquf-/ (52.5k)",Pn(("1145251380269186859","close curls detail video")),"Same day as post 4 or new client"),
 (21,"Static","Lashes / brows","Lash lift or brow close-up, natural skin, minimal serif line","Low maintenance to look high maintenance","Lash lift + brow lamination at mea.",U+"bellefemmedubai/ (service close-ups)",Pn(("1138847824558303128","B&W editorial with that line"),("553731716714372146","lash lift close-up")),"Yes - 15 min"),
 (23,"Reel","Stunt","A mea candle or mug hidden under one salon chair each day this week - film the find","Check under your chair","One chair a day, all week. That's the whole game.",I+"DftjEXeNdXc/ (The Salon Dubai, 52k)",Pn(("989525349402102690","salon wide with arches, video")),"Yes - needs client approval + gifts"),
 (24,"Static","Lifestyle","Sunday still: mea mug, candle, robe on the chair","Sundays at mea","Coffee's on us.",U+"snob.ae/ (calm salon stills)",Pn(("1019572803154400682","interior mood")),"Existing or 10 min"),
 (25,"Carousel","Education","How to keep your blonde bright in Dubai water: 5 slides","Keep your blonde, blonde","Save this before your next wash.",U+"inhairsalondubai/ (blonde care posts)",Pn(("1027454102540219570","hair wellness carousel"),("936608053780783486","sage template set")),"No - design"),
 (27,"Reel","Community event","Invite to a small hosted blow-dry + coffee morning at mea for JGE residents and 3-4 creators","You're invited","Limited chairs. RSVP by DM 💌",I+"DgJ_sOSITHi/ (SISTERS RSVP blow-dry, 12.6k) ; "+I+"DgIb40zI6f7/ (Tips & Toes event, 207k)",Pn(("1023513452835953212","'Welcome to' stylist video")),"Needs client approval + date"),
 (28,"Static","Service","Home service reminder: therapist kit at a villa door","mea, at yours","Hair, nails and lashes at home across Jumeirah Golf Estates. DM to book.",U+"bellefemmedubai/ (home service posts)",Pn(("794744665537992045","layout only - arch salon offer card")),"Existing or 15 min"),
 (30,"Reel","ASMR / process","Healthy-hair wash and treatment in macro: water, foam, comb-through, slow motion","The reset","Sound on.",I+"DgHuf4qIh_V/ (Paulista process reel)",Pn(("954974296007839346","hair-wash macro"),("1145251380269186859","curls close-up video")),"Yes - backwash, 20 min"),
 (31,"Carousel","Seasonal","Pick your Ramadan mood board: 4 hair + nail looks to book ahead (Ramadan expected around 8 Feb 2027, moon-dependent)","PICK YOUR mood board","Ramadan and Eid slots open now. DM to book.",U+"mea.beauty.lounge/ (own 'mood board' format)",Pn(("705798572893769086","result back view"),("666955026111365224","nail cover layout")),"No - design + result photos"),
]
rows=[]
for n,(d,fmt,pil,con,txt,cap,ig,pin,shoot) in enumerate(Pp,1):
    date=dt.date(2027,1,d); rows.append(["mea",n,date.isoformat(),date.strftime("%a"),fmt,pil,con,txt,cap,ig,pin,shoot,"","","Pending","Not started"])
tab("mea Jan posts",["Brand","Post #","Publish date","Day","Format","Pillar","Concept","On-screen text / headline","Caption draft","Instagram reference","Pinterest reference","Needs shoot?","Assigned to","Due date","Client status","Production status"],rows,[8,7,12,6,10,16,52,28,40,56,58,26,12,12,12,14],"D2")
week={0:("This or that poll","Two looks side by side: which would you book?"),1:("Behind the chair","5s clip of a service in progress"),2:("Feed reshare + question box","Share today's post, 'Ask our colourist anything'"),3:("Voices of mea","Client review or tagged story reshare (real ones only)"),4:("Weekend slots","Open slots for Sat/Sun with a DM sticker"),5:("Result of the day","One finished look, stylist tagged"),6:("Salon moment","mea mug, candle or team candid")}
S=[]
for i in range(30):
    date=dt.date(2027,1,2)+dt.timedelta(days=i); k,desc=week[date.weekday()]
    S.append(["mea",i+1,date.isoformat(),date.strftime("%a"),k,desc,"Template: "+k,"","Pending","Not started"])
tab("mea Jan stories",["Brand","Story #","Date","Day","Type","What it is","Design template","Assigned to","Client status","Production status"],S,[8,8,12,6,26,60,30,12,12,14],"D2")
wb.save("Content_Planning_Jan_2027.xlsx")
from collections import Counter; print(Counter(r[4] for r in rows), wb.sheetnames)
