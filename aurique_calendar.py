from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
import datetime as dt
wb = load_workbook("Content_Planning_Jan_2027.xlsx")
I="https://www.instagram.com/p/"
def tab(name, cols, rows, widths, idx):
    if name in wb.sheetnames: del wb[name]
    s = wb.create_sheet(name, idx); s.append(cols)
    for c in s[1]: c.fill = PatternFill("solid", fgColor="0C5158"); c.font = Font(bold=True, color="FFFFFF"); c.alignment = Alignment(wrap_text=True, vertical="center")
    for r in rows: s.append(r)
    for i,w in enumerate(widths,1): s.column_dimensions[get_column_letter(i)].width = w
    for row in s.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
    s.freeze_panes = "D2"; s.auto_filter.ref = s.dimensions
P = [
 (1,"Static","Brand","New year hero still: both jars, dark teal set, single light sweep","New year. Same you. Better skin days.","New year, no 12-step plan. Two creams, morning and night. #EffortlesslyUnique",I+"DM3MNihML6p/ (MAAKE product hero - check visually)","Yes - studio product"),
 (2,"Reel","Texture / ASMR","Hydra Glow scoop, swirl and melt in macro, 8-10s, sound-led. Repeat of Aurique's best format","Creamy on contact.","The texture you asked to see again. Hydra Glow, up close.",I+"DeY2qXcuATN/ (Aurique, 219k) ; "+I+"DTsWTEWEjME/ (Camel Soap, 75.3k)","Yes - macro"),
 (4,"Carousel","Education","Two steps, that's the routine: slide 1 hook, 2 day cream, 3 night cream, 4 how much, 5 save this","Two steps. That's it.","Day: Hydra Glow. Night: Rejuvenate+. Save this for the mornings you are running late.",I+"DgACQg6iPOB/ (KJ Serums carousel - check visually)","No - design"),
 (6,"Reel","Founder / expert","Founder on camera, one question: why only two creams? Locked-off, shallow depth, 20-25s","Why we only made two creams","Skincare got complicated. We went the other way.",I+"DNVz9h-OL4G/ (Shiffa founder tip, 440k)","Yes - founder interview"),
 (7,"Static","Ingredient","Niacinamide spotlight: jar + one line of what it does in Hydra Glow","Niacinamide, explained in one line","One of four actives in Hydra Glow. Swipe-free, jargon-free.",I+"DWgabhRCJuE/ (Clean Rebel - check visually)","No - design on existing still"),
 (9,"Reel","Creator collab 1","Dubai creator morning routine, posted as a Collab so views land on Aurique's grid","My 2-step morning in Dubai","(creator's own words) - brief: real routine, no script read",I+"DKg0-DpRNhS/ (Clean Rebel collab, 231k)","Creator shoots"),
 (11,"Carousel","Education","What AC and winter air do to your skin barrier, and what helps","Your AC is drying your skin","Dubai winter: cooler outside, AC still on inside. Here is what your barrier is dealing with.","https://www.instagram.com/reel/DgEz6QNIhzF/ (KJ Serums 'damaged skin barrier' reel)","No - design"),
 (13,"Reel","Claim demo","Show it, don't say it: absorption test, then makeup over the top, no pilling. Real time, no cuts in the test","Does it sit under makeup?","We tested it so you don't have to guess.",I+"DaIPe11MPsx/ (Passion Labs demo, 112k)","Yes - model + macro"),
 (14,"Static","Proof","Customer review card - real review only, name with permission","\"(real customer quote)\"","Thank you for this one. More of your words in Highlights.","https://www.instagram.com/kjserums/ (review-card style on grid)","No - design"),
 (16,"Reel","Night routine","Cinematic wind-down: lamp light, robe, Rejuvenate+ application, slow motion, music-led","Night is when skin does the work","Rejuvenate+, the last step of the day.",I+"C7ZVegpvqXu/ (MAAKE brand film, 3.4m)","Yes - model, evening set"),
 (18,"Carousel","Ingredient","Hydra Glow decoded: Niacinamide, Vitamin C derivative, Sodium Hyaluronate, Ceramide NP - one slide each","What's inside Hydra Glow","Four actives, one jar. Save for your next label read.",I+"DQUBsXgCZfX/ (Clean Rebel carousel - check visually)","No - design"),
 (20,"Reel","Creator collab 2","Arabic-speaking Gulf creator, evening routine, Collab post, Arabic captions","روتيني المسائي بخطوتين","(creator's own words, Arabic)",I+"Da5isDpoHi-/ (Kamira collab, 232k)","Creator shoots"),
 (21,"Static","Product","Rejuvenate+ hero: jar on dark surface, warm rim light, gold detail","While you sleep.","Rejuvenate+ night cream.",I+"DM0aBu9sq0o/ (MAAKE product hero - check visually)","Yes - studio product"),
 (23,"Reel","Proof","14-day diary: same person, same light, day 1 / 7 / 14. Only publish if the result is real and visible","14 days. Two creams.","Her words, her skin, no filter.",I+"DSma_uCAs6n/ (KJ Serums before & after, 111k)","Yes - start filming by 5 Jan"),
 (24,"Static","Lifestyle","Model in garden light with jar, editorial crop, small serif line","Effortlessly unique.","The everyday, reimagined.","https://www.instagram.com/izilbeauty/ (editorial grid style)","Existing garden footage 6500-6511 or reshoot"),
 (25,"Carousel","Myths","3 skincare myths we hear in the Gulf (e.g. oily skin doesn't need moisturiser) - wording to be checked by the brand's formulator","3 myths, 3 facts","Which one did you believe? Tell us below.",I+"DeteClyNlvz/ (Shiffa education, 161k)","No - design"),
 (27,"Reel","Founder / expert","One tip: how much cream is enough, and the order with SPF and makeup","You're using too much","A pea-sized amount, warmed between fingers. Here is the order.",I+"DNVz9h-OL4G/ (Shiffa tip format)","Same day as post 4 shoot"),
 (28,"Static","Press","'Mentioned in Emirates Woman' card with the jar - confirm the exact title and get the link/cutting first","As seen in","Grateful for the mention.",I+"DgJ-XGBoNho/ (KJ Serums press-style post - check visually)","No - design"),
 (30,"Reel","Satisfying / trend","Unboxing ASMR: ribbon, lid twist, first scoop - 7-9s loop","That first scoop.","Sound on.",I+"DTcF45ckr-D/ (Camel Soap, 41.6k)","Yes - macro, same day as post 2"),
 (31,"Carousel","Seasonal","Ramadan glow prep starts now: 4-week skin plan (Ramadan expected around 8 Feb 2027, moon-dependent)","Start now, glow by Ramadan","Four weeks, two steps. Save and start tonight.","https://www.instagram.com/clean.rebel/ (Ramadan grid posts)","No - design"),
]
rows=[]
for n,(d,fmt,pil,con,txt,cap,ref,shoot) in enumerate(P,1):
    date=dt.date(2027,1,d)
    rows.append(["Aurique",n,date.isoformat(),date.strftime("%a"),fmt,pil,con,txt,cap,ref,shoot,"","","Pending","Not started"])
tab("Aurique Jan posts",["Brand","Post #","Publish date","Day","Format","Pillar","Concept","On-screen text / headline","Caption draft","Reference","Needs shoot?","Assigned to","Due date","Client status","Production status"],rows,[10,7,12,6,10,16,52,28,44,58,26,12,12,12,14],3)

week = {0:("Poll","Morning or night person? / This or that skincare poll"),1:("Ingredient fact","One-line fact card on one active, tap-to-reveal"),2:("Feed reshare + question box","Share today's post, ask 'What do you want us to explain next?'"),3:("Review / UGC","Customer review or tagged story reshare (real ones only)"),4:("Texture clip","5s macro texture loop, sound on"),5:("AM routine","Hydra Glow in a real morning: 3 quick frames"),6:("PM wind-down","Rejuvenate+ evening frame + 'link in bio' sticker")}
S=[]
for i in range(30):
    date=dt.date(2027,1,2)+dt.timedelta(days=i)
    k,desc=week[date.weekday()]
    S.append(["Aurique",i+1,date.isoformat(),date.strftime("%a"),k,desc,"Template: "+k,"","Pending","Not started"])
tab("Aurique Jan stories",["Brand","Story #","Date","Day","Type","What it is","Design template","Assigned to","Client status","Production status"],S,[10,8,12,6,26,60,30,12,12,14],4)
wb.save("Content_Planning_Jan_2027.xlsx")
from collections import Counter; print(Counter(r[4] for r in rows))
