from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
F="Content_Planning_Jan_2027.xlsx"; wb=load_workbook(F)
MAIN="@floareauae (main)"; EV="@floarea.events (events)"; BOTH="@floarea.events, Collab with @floareauae"
acct={2:BOTH,4:BOTH,7:EV,8:EV,9:EV,15:EV,19:BOTH}
edits={
 7:{"Concept":"How a Floarea event comes together, for a proposal, a wedding table or a corporate dinner: brief, flowers chosen, build, lighting, the moment","On-screen text / headline":"From a message to the moment","Caption draft":"Weddings, private parties, corporate events. Five steps, one evening people remember."},
 8:{"Concept":"Hook over a time-lapse of an event build ending on the finished room","On-screen text / headline":"Your event deserves a team","Caption draft":"We plan it, build it and light it. You walk in."},
 9:{"Pillar":"Proof","Concept":"Real thank-you message from an event client on a clean card over a still of their set-up (with permission)","Caption draft":"The messages we keep. Enquire by DM for your date."},
 15:{"Concept":"Wedding or corporate table florals still from real event work; one line naming the three event types","On-screen text / headline":"Weddings. Private parties. Corporate events.","Caption draft":"Flowers for moments worth gathering for. Enquire by DM."},
}
s=wb["Floarea Jan posts"]; hdr=[c.value for c in s[1]]
if "Account" in hdr: s.delete_cols(hdr.index("Account")+1); hdr=[c.value for c in s[1]]
s.insert_cols(2); c=s.cell(1,2); c.value="Account"; c.fill=PatternFill("solid",fgColor="7A1F2B"); c.font=Font(bold=True,color="FFFFFF"); c.alignment=Alignment(wrap_text=True,vertical="center")
hdr=[c.value for c in s[1]]; pn=hdr.index("Post #")+1
for r in range(2,s.max_row+1):
    n=s.cell(r,pn).value; s.cell(r,2).value=acct.get(n,MAIN); s.cell(r,2).alignment=Alignment(wrap_text=True,vertical="top")
    for k,v in edits.get(n,{}).items(): s.cell(r,hdr.index(k)+1).value=v
s.column_dimensions["B"].width=26
for i,w in enumerate([10,26,7,12,6,10,16,52,28,40,56,58,26,12,12,12,14],1): s.column_dimensions[get_column_letter(i)].width=w
s.freeze_panes="E2"; s.auto_filter.ref=s.dimensions
# stories
t=wb["Floarea Jan stories"]; h=[c.value for c in t[1]]
if "Account" in h: t.delete_cols(h.index("Account")+1)
t.insert_cols(2); c=t.cell(1,2); c.value="Account"; c.fill=PatternFill("solid",fgColor="7A1F2B"); c.font=Font(bold=True,color="FFFFFF")
h=[c.value for c in t[1]]; ty=h.index("Type")+1
for r in range(2,t.max_row+1):
    t.cell(r,2).value = EV+", reshared on main" if t.cell(r,ty).value=="Setup of the week" else MAIN
t.column_dimensions["B"].width=30; t.auto_filter.ref=t.dimensions
# findings
f=wb["Floarea findings"]
for r in range(f.max_row,1,-1):
    if f.cell(r,1).value=="Two accounts, one brand": f.delete_rows(r)
f.insert_rows(3)
vals=["Two accounts, one brand","Main @floareauae has 2,562 followers; events @floarea.events has 15 followers and reels at 33-287 views. Monthly quota is 20 posts for the brand in total (confirmed by lead, 30 Nov 2026).","Split 13 main / 7 events. The three biggest event reels go out as Collab posts so they appear on both grids and the main account's audience feeds the events account. The 30 stories run on the main account, with the weekly set-up story originating from events."]
for i,v in enumerate(vals,1): f.cell(3,i).value=v; f.cell(3,i).alignment=Alignment(wrap_text=True,vertical="top")
b=wb["Brands"]
for r in b.iter_rows(min_row=2):
    if r[0].value=="Floarea":
        r[1].value="Luxury flowers (main) + weddings, private parties, corporate events (events account), Dubai"
        r[2].value="@floareauae (main) + @floarea.events (events)"; r[3].value="20 total: 13 main / 7 events"
wb.save(F)
from collections import Counter; print(Counter(s.cell(r,2).value for r in range(2,s.max_row+1)))
