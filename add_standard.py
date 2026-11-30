from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
wb = load_workbook("Content_Planning_Jan_2027.xlsx")
if "Quality standard" in wb.sheetnames: del wb["Quality standard"]
s = wb.create_sheet("Quality standard", 1)
s.append(["Rule","How to check it before a post goes to the client"])
for c in s[1]: c.fill = PatternFill("solid", fgColor="1F2A37"); c.font = Font(bold=True, color="FFFFFF")
for r in [
 ("Every video and post must look professional, clean and cinematic (lead's rule, 30 Nov 2026)","Applies to all seven brands, feed and stories"),
 ("Professional","Brand fonts, colours and logo files only; no spelling errors; safe margins; consistent templates per brand"),
 ("Clean","One idea per post; short on-screen text; uncluttered frames; no stock-looking stickers or busy effects"),
 ("Cinematic","Stable or deliberately moving shots, shallow depth where possible, natural rich grade, music-led cuts, sound design on reels"),
 ("References","Only attach reference posts that meet this bar - a high view count alone is not enough"),
]: s.append(list(r))
s.column_dimensions["A"].width = 60; s.column_dimensions["B"].width = 90
for row in s.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
wb.save("Content_Planning_Jan_2027.xlsx")
