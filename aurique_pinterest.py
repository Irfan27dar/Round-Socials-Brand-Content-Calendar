from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
wb = load_workbook("Content_Planning_Jan_2027.xlsx"); s = wb["Aurique Jan posts"]
hdr=[c.value for c in s[1]]
if "Pinterest reference" in hdr: s.delete_cols(hdr.index("Pinterest reference")+1)
hdr=[c.value for c in s[1]]; s.cell(1,hdr.index("Reference")+1).value="Instagram reference"
col=hdr.index("Reference")+2; s.insert_cols(col)
P="https://www.pinterest.com/pin/"
R={1:[("654147914671978452","jar on black rock, low-key light"),("4605282585842488640","stacked jars, deep green set")],
2:[("948992952726941003","B&W macro cream video"),("1076149273487651019","gold spoon through cream, video")],
3:[("1108730002045678022","warm-brown luxury skincare grid"),("1052716481654638994","sage minimal carousel set")],
4:[("673991900489636284","founder at desk, brand wall behind"),("543176405080578688","tight interview close-up, dark background")],
5:[("1108730002048027235","niacinamide informational post set")],
6:[("1146377280185223909","'Slow light, soft skin' morning routine"),("1096274734325016555","mirror + robe morning moment")],
7:[("984177324832547240","'Repair your skin barrier overnight' type layout"),("1134203487437136706","skincare education carousel set")],
8:[("975310863083064671","cream on cheek with jar in hand, close"),("1114640976548815421","application close-up, headband")],
9:[("1077908492065473171","review card over product backdrop"),("1081638035549558898","'Loved by our clients' quote on skin close-up")],
10:[("1119637157381433740","lamp-lit evening application, cinematic"),("1024920827719686668","sleep-mask night video with jar")],
11:[("1108730002048027235","ingredient slides with serif headlines"),("927460117017552396","golden texture swirl for slide backgrounds")],
12:[("942307922057267764","'Overnight Glow' bedside scene"),("879609370994252007","calm night skincare tray")],
13:[("826621706618233410","dark moody jar video"),("597430706864537621","amber jar on rock, warm rim light")],
14:[("1141099625188993783","week 0 / 2 / 4 progress layout"),("869968853047193905","serif before / after layout")],
15:[("570409109077231693","model with jar among flowers"),("606086062400877917","golden-hour garden skincare")],
16:[("1134203487437136706","education carousel set"),("1108730002045678022","warm-brown grid for myth/fact slides")],
17:[("94083079709172328","talking-to-camera framing, soft background"),("678214025176743049","presenter with products on table")],
18:[("1137229343434967209","layout only - no strong 'as seen in' pin found")],
19:[("1099652434032836564","hands opening cream jar, video"),("957648308279556163","hands holding gold-lid jar, soft light")],
20:[("947585577847444482","'New habits, fresh glow' arch product set"),("692217405267934738","blue cinematic jar, Ramadan greeting")]}
c=s.cell(1,col); c.value="Pinterest reference"; c.fill=PatternFill("solid",fgColor="0C5158"); c.font=Font(bold=True,color="FFFFFF"); c.alignment=Alignment(wrap_text=True,vertical="center")
for r in range(2,s.max_row+1):
    n=s.cell(r,2).value
    s.cell(r,col).value=" ; ".join(f"{P}{i}/ ({d})" for i,d in R[n]); s.cell(r,col).alignment=Alignment(wrap_text=True,vertical="top")
from openpyxl.utils import get_column_letter
s.column_dimensions[get_column_letter(col)].width=58
s.auto_filter.ref=s.dimensions; wb.save("Content_Planning_Jan_2027.xlsx"); print([c.value for c in s[1]])
