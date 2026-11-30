from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
wb = load_workbook("Content_Planning_Jan_2027.xlsx")
ws = wb["Competitors"]
for r in range(ws.max_row, 1, -1):
    if ws.cell(r,1).value == "Aurique": ws.delete_rows(r)
U="https://www.instagram.com/"
rows = [
 ("Izil Beauty","Moroccan-inspired, founder-led, regional","izilbeauty","415k","~5.9k","Polished brand films, Arabic-first, national-day/cultural moments","p/DdZEu0TNyck (197k), p/De6yVK2NQUX (50.8k)"),
 ("Shiffa / Dr Lamees Hamdan","Dubai doctor-founder; account is the founder, not the product","shiffabeauty","66.4k","~2.8k","Founder talking-head health tips with a strong hook ('one mistake...')","p/DNVz9h-OL4G (440k), p/DeteClyNlvz (161k)"),
 ("MAAKE Beauty","Born in Dubai, premium, retail-listed","beautybymaake","27.1k","~1.25k","Pinned brand films; creator/UGC collab reels do the day-to-day reach","p/C7ZVegpvqXu (3.4m), p/C_DYyHES9l3 (2.1m), p/Dfh2ianon5E (82.4k collab)"),
 ("Passion Labs","100% natural skincare, Arabic + English","passionlabs.shop","21.9k","~5k","Product demos with a claim/comparison, bilingual captions; most consistent views","p/DaIPe11MPsx (112k), p/Dd9LUvqM5kT (107k), p/Dc8g75BMTve (99.7k)"),
 ("Kamira Cosmetics","Korean-made for Arab skin","kamiracosmetics","16k","hidden on most","Influencer routine reels posted as collabs (Gulf creators)","p/Da5isDpoHi- (232k), p/DfaBxG8vgu0 (53.5k)"),
 ("KJ Serums","Dubai, founder-led serums","kjserums","14.7k","~1.3k","Before & after results, skin education ('damaged barrier looks like...')","p/DSma_uCAs6n (111k), p/Ddg0u6GpNHL (23k)"),
 ("The Camel Soap Factory","Handmade in Dubai, gifting","camelsoapfactory","12k","~2k","Satisfying process/ASMR (soap cutting), founder story via partner","p/DTsWTEWEjME (75.3k), p/DTcF45ckr-D (41.6k), p/DWjMR8VjJdT (695k, RAKBANK collab)"),
 ("Herbal Essentials","Dubai-founded natural skincare","herbal_essentials","12k","~270","Low reel reach; no reels listed since early 2024 - use for grid/static style only","p/C3AHki7oL6V (1,062)"),
 ("Clean Rebel","Made in UAE conscious-luxury, closest in size/positioning","clean.rebel","8,073","~450","Creator collab is the only breakout; own reels sit under 2k","p/DKg0-DpRNhS (231k collab), p/DJzG_RiIkn5 (8k)"),
 ("Skin Story","Dubai vegan brand from press list","NOT FOUND (skinstory.uae is a Korean-skincare retailer)","","","Could not confirm the brand's account - needs a 10th pick","")]
for n,why,h,f,med,fmt,refs in rows:
    ver = "No" if h.startswith("NOT") else "Yes, 30 Nov 2026"
    links = "; ".join((U+x.split(" ")[0]+"/ "+" ".join(x.split(" ")[1:])) for x in refs.split(", ")) if refs else ""
    ws.append(["Aurique", n, why, "Instagram check", ("@"+h) if ver!="No" else h, ver, f, fmt+(f" | typical reel views {med}" if med else ""), links])
    for c in ws[ws.max_row]: c.alignment = Alignment(wrap_text=True, vertical="top")
ws.auto_filter.ref = ws.dimensions

if "Aurique findings" in wb.sheetnames: del wb["Aurique findings"]
s = wb.create_sheet("Aurique findings", 2)
s.append(["Finding","Evidence (Instagram, 30 Nov 2026)","What it means for Aurique's January calendar"])
for c in s[1]: c.fill = PatternFill("solid", fgColor="1F2A37"); c.font = Font(bold=True, color="FFFFFF")
F = [
 ("Aurique baseline","@the_aurique: 61 posts, 157 followers; reels typically ~200 views, one at 219k (Hydra Glow texture reel, p/DeY2qXcuATN - likely boosted, not confirmed)","Goal for January is reach and followers, not conversion. Reuse the texture-reel format."),
 ("Creator collabs produce the breakouts","Clean Rebel 231k, Kamira 232k and 53.5k, MAAKE 82.4k - all posted by a creator as a collab; the brands' own reels sit at 0.5-2k","Plan 3-4 collab reels with Dubai creators (Collab post so views land on Aurique's grid). Needs client budget/gifting approval."),
 ("Founder or expert on camera","Shiffa (Dr Lamees) 440k and 161k with tip-style hooks; KJ Serums founder-led","2-3 founder/expert talking reels: one tip, one myth, one 'why two steps'."),
 ("Proof beats product beauty","KJ Serums before & after 111k vs ~1.3k typical","1-2 before/after or 14-day diary reels - only with real users and real results."),
 ("Demonstrate a claim","Passion Labs aloe comparison 112k; serum demo 107k; steadiest views of the set (~5k)","2-3 demo reels: texture, absorption in Dubai heat, day vs night cream."),
 ("Satisfying process content","Camel Soap Factory soap-cutting 75.3k","1-2 ASMR/texture reels (scoop, swirl, application close-ups)."),
 ("Bilingual wins locally","Izil, Passion Labs, Kamira lead with Arabic or Arabic+English","Arabic captions/on-screen text on at least a third of posts; Aurique already has Arabic and Russian reels to build on."),
 ("Caveat","View counts are public numbers and can include paid boosts; Instagram does not show which. Typical-views figures are my estimate of the median of the 24 most recent reels.","Treat outliers as format ideas, not as guaranteed organic results."),
]
for r in F: s.append(list(r))
for i,w in enumerate([30,70,70],1): s.column_dimensions[get_column_letter(i)].width = w
for row in s.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
s.freeze_panes="A2"
wb.save("Content_Planning_Jan_2027.xlsx")
