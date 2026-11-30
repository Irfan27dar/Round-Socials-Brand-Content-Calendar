from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
import datetime as dt
F="Content_Planning_Jan_2027.xlsx"
I="https://www.instagram.com/p/"; P="https://www.pinterest.com/pin/"; U="https://www.instagram.com/"
DAYS=[1,2,4,6,7,9,11,13,14,16,18,20,21,23,24,25,27,28,30,31]
def pins(*a): return " ; ".join(f"{P}{i}/ ({d})" for i,d in a)
def ig(*a): return " ; ".join((I+c+"/" if not c.startswith("@") else U+c[1:]+"/")+f" ({d})" for c,d in a)
def build(key, comp_name, color, comps, findings, posts, week, tag="30 Nov 2026"):
    wb=load_workbook(F)
    def tab(name, cols, rows, widths, freeze="A2"):
        if name in wb.sheetnames: del wb[name]
        s=wb.create_sheet(name); s.append(cols)
        for c in s[1]: c.fill=PatternFill("solid",fgColor=color); c.font=Font(bold=True,color="FFFFFF"); c.alignment=Alignment(wrap_text=True,vertical="center")
        for r in rows: s.append(list(r))
        for i,w in enumerate(widths,1): s.column_dimensions[get_column_letter(i)].width=w
        for row in s.iter_rows(min_row=2):
            for c in row: c.alignment=Alignment(wrap_text=True,vertical="top")
        s.freeze_panes=freeze; s.auto_filter.ref=s.dimensions
    ws=wb["Competitors"]
    for r in range(ws.max_row,1,-1):
        if ws.cell(r,1).value==comp_name: ws.delete_rows(r)
    for n,why,h,f,fmt,refs in comps:
        ws.append([comp_name,n,why,"Instagram check","@"+h,"Yes, "+tag,f,fmt,refs])
        for c in ws[ws.max_row]: c.alignment=Alignment(wrap_text=True,vertical="top")
    ws.auto_filter.ref=ws.dimensions
    tab(f"{key} findings",["Finding",f"Evidence (Instagram, {tag})",f"What it means for {key}'s January calendar"],findings,[30,70,70])
    rows=[]
    for n,(fmt,pil,con,txt,cap,igr,pin,shoot) in enumerate(posts,1):
        d=dt.date(2027,1,DAYS[n-1]); rows.append([key,n,d.isoformat(),d.strftime("%a"),fmt,pil,con,txt,cap,igr,pin,shoot,"","","Pending","Not started"])
    tab(f"{key} Jan posts",["Brand","Post #","Publish date","Day","Format","Pillar","Concept","On-screen text / headline","Caption draft","Instagram reference","Pinterest reference","Needs shoot?","Assigned to","Due date","Client status","Production status"],rows,[10,7,12,6,10,16,52,28,40,56,58,26,12,12,12,14],"D2")
    S=[]
    for i in range(30):
        d=dt.date(2027,1,2)+dt.timedelta(days=i); k,desc=week[d.weekday()]
        S.append([key,i+1,d.isoformat(),d.strftime("%a"),k,desc,"Template: "+k,"","Pending","Not started"])
    tab(f"{key} Jan stories",["Brand","Story #","Date","Day","Type","What it is","Design template","Assigned to","Client status","Production status"],S,[10,8,12,6,26,60,30,12,12,14],"D2")
    wb.save(F)
    from collections import Counter; print(key, Counter(r[4] for r in rows))
