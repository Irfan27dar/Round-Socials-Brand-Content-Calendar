"""Move the whole plan from January 2027 to December 2026 (lead's correction, 30 Nov 2026).
Run: uv run --with openpyxl python to_december.py   (reads Content_Planning_Jan_2027.xlsx, writes Content_Planning_Dec_2026.xlsx)"""
import datetime as dt
from openpyxl import load_workbook
from openpyxl.styles import Alignment

wb = load_workbook("Content_Planning_Jan_2027.xlsx")
H, C, T, P = "On-screen text / headline", "Concept", "Caption draft", "Pillar"

EDITS = {
 "Aurique": {
  1: {P: "Brand", C: "December hero still: both jars, dark teal set, single light sweep", H: "Winter skin starts here", T: "Cooler days, drier air, AC still on. Two creams, morning and night. #EffortlesslyUnique"},
  20: {P: "Seasonal", C: "2027 skin plan: four weeks, two steps - one slide per week", H: "New year, same two steps", T: "Four weeks, two creams. Save and start on the 1st."},
 },
 "mea": {
  1: {C: "Festive-season still of the salon interior, small mea logo top-centre, serif line", H: "Your festive appointment is calling", T: "December at mea. Book before the diary fills - DM us 🤍"},
  2: {H: "POV: you booked your festive blow-dry before the group chat made any plans", T: "Organised, for once. DM to book ✨"},
  3: {C: "The Party Season Edit: what a month of heat styling and events does to hair, and the 3 things that protect it", H: "The Party Season Edit", T: "Blow-dries, tongs, late nights. Here's how we keep hair healthy through December. Save this."},
  4: {T: "The blonde edit, December chapter."},
  5: {T: "Festive nails are soft, clean and short. Book yours."},
  20: {P: "Seasonal", C: "Pick your New Year's Eve mood board: 4 hair + nail looks to book for the 31st", T: "Last slots before midnight. DM to book."},
 },
 "Floarea": {
  1: {C: "Hero still of a signature rose arrangement, rich natural colour, small serif line", H: "December, said with flowers", T: "The festive season starts here. Free 60-minute delivery in Dubai."},
  16: {P: "New Year's Eve", C: "The New Year's Eve Edit: 5 signature pieces - names and prices from the client", H: "The New Year's Eve Edit", T: "Pre-orders open for the 31st. Choose yours before they're gone."},
  18: {P: "New Year's Eve", C: "Pre-order card with cut-off date (client to confirm)", H: "Order by (date) for New Year's Eve", T: "Don't leave it to the 31st."},
  19: {P: "New Year's Eve teaser", C: "Macro red roses in slow motion, date appears at the end", H: "31.12", T: "You know what to do."},
  20: {C: "New year gift guide: for her, for mum, for the host", H: "Who are you buying for?", T: "Three answers. All of them flowers."},
 },
 "Floarea Events": {
  5: {T: "Year-end dinners and festive florals, delivered and installed."},
  16: {P: "New Year's Eve", C: "New Year's Eve room set-ups: three options for home, hotel or rooftop (names and prices from client)", H: "New Year's Eve, set up for you", T: "Limited set-ups for the 31st. Enquire early."},
  18: {C: "Enquiry card for New Year's Eve and January celebrations", H: "Now booking New Year's Eve and January celebrations", T: "Countdown dinners, proposals, private parties. DM your date."},
  20: {P: "New Year's Eve", C: "New Year's Eve table florals: four ideas for a countdown dinner", H: "Flowers for the midnight table", T: "Four looks. One call. Enquire by DM."},
 },
 "Kyshmysh": {
  1: {T: "December, in full colour. Free UAE delivery over AED 400."},
  7: {C: "One kaftan, three ways: beach, brunch, New Year's Eve dinner"},
  14: {P: "Holiday teaser", C: "Teaser: hands, fabric, warm evening light; no full reveal", H: "Something's coming for the holidays", T: "Join the list. Link in bio."},
  16: {P: "Holiday", C: "The Holiday Edit: 5 pieces with names and prices (client to confirm)", H: "The Holiday Edit", T: "Kaftans for brunches, beach days and New Year's Eve."},
  17: {P: "Holiday launch", C: "Hero film for the Holiday Edit: 3 looks, golden hour, slow motion", H: "The Holiday Edit is here", T: "Shop now. Free UAE delivery over AED 400."},
  18: {P: "Delivery", C: "Free-delivery card (discount codes were removed from the ads, so none here)", H: "Free UAE delivery over AED 400", T: "Cash on delivery available. Delivered in 1-2 days."},
  20: {C: "New year gifting: for mum, for your sister, for yourself", T: "Three kaftans, three people, one checkout."},
 },
 "Empress": {
  1: {H: "DECEMBER. Same sofa, better evenings.", T: "Five-star massage, at yours. Book on WhatsApp."},
  16: {P: "Festive break", C: "The festive break at home: 3 ways (couples massage, a surprise for her, a voucher) - no prices until January rates are confirmed", H: "The festive break, sorted", T: "Slots between Christmas and New Year go first. Book early."},
  18: {C: "New-year couples-massage giveaway card (terms from client)", T: "A new-year treat for two. Tag who you'd share it with."},
 },
 "Élan": {},
}

FINDINGS = {
 "Floarea findings": ("Valentine's is 14 Feb", ["December is gifting season", "Festive gifting and New Year's Eve fall inside this month; Valentine's (14 Feb) is a February plan", "Last week of December = New Year's Eve pre-order posts. Prices and cut-off dates must come from the client."]),
 "Kyshmysh findings": ("Ramadan is the season", ["December is holiday season", "Winter is peak outdoor and travel season in Dubai; Ramadan (expected around 8 Feb 2027) belongs in the January and February plans", "December builds to a Holiday Edit in the last week. Keep the Ramadan Edit for January."]),
}

def weekday_map(ws, h):
    """Stories were assigned by weekday; rebuild that mapping so the rhythm survives the date change."""
    m = {}
    for r in range(2, ws.max_row + 1):
        d = dt.date.fromisoformat(ws.cell(r, h.index("Date") + 1).value)
        m[d.weekday()] = (ws.cell(r, h.index("Type") + 1).value, ws.cell(r, h.index("What it is") + 1).value, ws.cell(r, h.index("Design template") + 1).value)
    return m

for name in list(wb.sheetnames):
    ws = wb[name]; h = [c.value for c in ws[1]]
    if name.endswith("Jan posts"):
        key = name[:-len(" Jan posts")]
        for r in range(2, ws.max_row + 1):
            old = dt.date.fromisoformat(ws.cell(r, h.index("Publish date") + 1).value)
            d = dt.date(2026, 12, old.day)
            ws.cell(r, h.index("Publish date") + 1).value = d.isoformat(); ws.cell(r, h.index("Day") + 1).value = d.strftime("%a")
            for col, val in EDITS.get(key, {}).get(ws.cell(r, h.index("Post #") + 1).value, {}).items():
                ws.cell(r, h.index(col) + 1).value = val
            for c in ws[r]:
                if isinstance(c.value, str):
                    c.value = c.value.replace("Ramadan expected around 8 Feb 2027, moon-dependent", "December plan").replace("iftar", "New Year's Eve dinner") if key == "Kyshmysh" and "iftar" in c.value else c.value
        ws.title = key + " Dec posts"
    elif name.endswith("Jan stories"):
        key = name[:-len(" Jan stories")]; m = weekday_map(ws, h)
        for r in range(2, ws.max_row + 1):
            d = dt.date(2026, 12, 2) + dt.timedelta(days=r - 2)
            ws.cell(r, h.index("Date") + 1).value = d.isoformat(); ws.cell(r, h.index("Day") + 1).value = d.strftime("%a")
            t = m[d.weekday()]
            ws.cell(r, h.index("Type") + 1).value, ws.cell(r, h.index("What it is") + 1).value, ws.cell(r, h.index("Design template") + 1).value = t
        ws.title = key + " Dec stories"
    elif name.endswith("findings"):
        ws.cell(1, 3).value = (ws.cell(1, 3).value or "").replace("January", "December")
        if name in FINDINGS:
            old, new = FINDINGS[name]
            for r in range(2, ws.max_row + 1):
                if ws.cell(r, 1).value == old:
                    for i, v in enumerate(new, 1): ws.cell(r, i).value = v
        for row in ws.iter_rows(min_row=2):
            for c in row:
                if isinstance(c.value, str):
                    c.value = (c.value.replace("Goal for January is", "Goal for December is").replace("January is a launch build-up month", "December is a launch build-up month")
                               .replace("Collabs with fashion/jewellery brands are already Floarea's best format - repeat monthly.", "Collabs with fashion/jewellery brands are already Floarea's best format - repeat monthly."))

wf = wb["Monthly workflow"]
for r in range(wf.max_row, 1, -1): wf.delete_rows(r)
wf.cell(1, 1).value = "When (December 2026 calendar - the month starts the day after planning)"
for row in [
 ["30 Nov - 2 Dec", "Lead walks each client through the December calendar and grid; approve at least week 1 on the call", "Lead + clients", "Week 1 approved per brand"],
 ["1-4 Dec", "Week 1 posts go out from existing footage and design-only posts (most week-1 posts need no new shoot)", "Team of 4", "Posts for 1-7 Dec published"],
 ["3-10 Dec", "Shoot days for everything marked 'Needs shoot', grouped by brand and location", "Lead + team", "Footage for weeks 2-4"],
 ["Every Thursday", "Finish the following week's batch; client sign-off Friday", "Team", "One-week buffer from week 2"],
 ["By 15 Dec", "Festive and New Year's Eve posts designed and approved (they cannot slip)", "Team", "Seasonal posts locked"],
 ["8-20 Dec", "Research and draft the January calendar (Ramadan build-up, Valentine's pre-orders)", "Lead", "January calendars to clients by 20 Dec"],
 ["21-31 Dec", "January shoots and production alongside December publishing", "Team", "January week 1 ready before 1 Jan"],
]:
    wf.append(row)
    for c in wf[wf.max_row]: c.alignment = Alignment(wrap_text=True, vertical="top")

for ws in wb.worksheets:
    if ws.title == "Calendar template":
        for row in ws.iter_rows(min_row=2):
            for c in row:
                if c.value == "2027-01-02": c.value = "2026-12-02"; row[3].value = "Wed"
wb.save("Content_Planning_Dec_2026.xlsx")
print([s for s in wb.sheetnames if "Dec" in s])
