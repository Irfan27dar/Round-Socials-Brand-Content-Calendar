from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
wb = Workbook()
HEAD = PatternFill("solid", fgColor="1F2A37"); HF = Font(bold=True, color="FFFFFF")
def sheet(name, cols, rows, widths):
    ws = wb.create_sheet(name); ws.append(cols)
    for c in ws[1]: c.fill = HEAD; c.font = HF; c.alignment = Alignment(vertical="center", wrap_text=True)
    for r in rows: ws.append(r)
    for i, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"; ws.auto_filter.ref = ws.dimensions
    return ws
wb.remove(wb.active)

sheet("Brands", ["Brand","Niche","Instagram","Posts / month","Stories / month","Open questions"], [
 ["Aurique","Skincare (day + night cream), UAE","@the_aurique",20,"30 (confirm)",""],
 ["Élan by Nickelloh","NOT CONFIRMED - founder-led luxury brand","",20,"30 (confirm)","What does Élan sell? Instagram handle?"],
 ["Floarea","Luxury flowers and proposal/event decor, Dubai","",20,"30 (confirm)","Instagram handle?"],
 ["mea Beauty Lounge","Boutique full-service salon, Jumeirah Golf Estates","@mea.beauty.lounge",20,"30 (confirm)",""],
 ["Kyshmysh","Printed-cotton womenswear (kaftans, co-ords), Dubai","@kyshmyshdubai",20,"30 (confirm)",""],
 ["Empress Balinese Massage","Home massage service, Dubai","@empress.balinese.massage",20,"30 (confirm)","Prices change 1 Jan 2027 - recheck before writing copy"],
 ["Clean Freak","NOT CONFIRMED","",20,"30 (confirm)","What is Clean Freak (cleaning service / product)? Instagram handle? Client folder is empty"],
], [26,46,28,14,16,60])

P="Press list"; M="Suggested from memory"
comp = []
def add(brand, src, names):
    for n, note in names: comp.append([brand, n, note, src, "", "No", "", "", ""])
add("Aurique", P, [("Herbal Essentials","Dubai-founded 2006, natural skincare"),("Skin Story","Dubai, vegan fragrance-free"),("Maake Beauty","Dubai, firming lotions"),("Clean Rebel","Dubai eco-luxury skincare"),("Shiffa","Dubai dermatologist-founded premium line"),("The Camel Soap Factory","UAE camel-milk skincare"),("KJ Serums","Dubai serum brand since 2017"),("GLIST","Asian formulas adapted to Gulf climate"),("Passion Labs","Named in GlowTerra 2025 clean-beauty report"),("Kamira","Named in GlowTerra 2025 report"),("Izil","Homegrown, Moroccan-inspired"),("Glossic","Homegrown, named in GlowTerra report")])
add("Floarea", P, [("Floward","Largest delivery florist, AED 150-1,500"),("Darcey Flowers","Al Quoz, unconventional designs"),("Maison des Fleurs","Luxury, Bazaar Arabia pick"),("The Flower Society","Homegrown luxury, seasonal"),("GO Flower","Award-winning premium bouquets"),("Upscale and Posh","Luxury bouquets from ~AED 200"),("Bliss Flower Boutique","Multi-branch UAE florist"),("GiftyGram Flowers","Homegrown, 101-rose and forever-rose gifts"),("The Bunch Box","Grazia pick"),("The Flower Guys","Grazia pick"),("Fleur Du Desert","Newer luxury boutique"),("Flower House Dubai","Subscriptions, wildflower style")])
add("Empress Balinese Massage", P, [("Vita Home Spa","Grazia pick, thoughtful finishing touches"),("Solace Home Spa","Grazia + Insurance Market pick"),("Blended Wellness","Grazia pick"),("Mai Tai Home Massage","Emaar One service partner"),("Skylight Beauty Home Spa","Business Bay, Thai/aromatherapy"),("Healing Home Spa","Frequently listed home spa"),("Isla Vera","Positions as luxury home massage"),("Homebody","Top-rated mobile massage on Fresha"),("Stellar Touch Home Spa","Luxury in-home, small review base"),("Urban Company","Marketplace benchmark, very high volume"),("Ruuby","At-home beauty/wellness app"),("Noi Spa","Grazia mention"),("Shukran Home Spa","Property Finder list")])
add("mea Beauty Lounge", P, [("Snob (Kempinski Palm)","Grazia: go-to for blondes/balayage"),("Willow Lane (JLT)","Grazia: beachy balayage colourists"),("Pastels","Three locations, hair + nails"),("Belle Femme","Arabian Ranches, 4.9 on Fresha, community salon like mea"),("Reign Beauty Bar","Al Barsha, blonde specialist per reviews"),("NStyle Beauty Lounge","Well-known nail salon chain")])
add("mea Beauty Lounge", M, [("Sisters Beauty Lounge","Large Dubai salon group"),("Tips & Toes","Large nail/beauty chain"),("The Nail Spa","Chain, strong social presence"),("Marquee Beauty Salon","Hair/blonde focus")])
add("Kyshmysh", P, [("That's My Gal","Homegrown, bold prints, resort silhouettes, Indian flair - closest match found"),("Reemami","Dubai label, bold prints"),("Chic Le Frique","Linen two-piece sets"),("Mawkini","Resort/swim"),("FMM by Fatma Al Mulla","Kaftans as everyday wear"),("Taroob","UAE kaftans and co-ords"),("Cord Studio","Printed cotton co-ords sold into UAE (base not confirmed)")])
add("Kyshmysh", M, [("Bambah","Dubai womenswear, kaftans"),("Kaftan-focused Ramadan labels","Pick 2-3 during Instagram check")])
add("Élan by Nickelloh", "-", [("Pending","Need to know what Élan sells before shortlisting")])
add("Clean Freak", "-", [("Pending","Need to know what Clean Freak is before shortlisting")])
sheet("Competitors", ["Our brand","Candidate account","Why it is on the list","Where it came from","Instagram handle","Verified on Instagram?","Followers","Best-performing formats","Reference post links"], comp, [24,30,48,22,24,14,12,34,50])

sheet("Calendar template", ["Brand","Post #","Publish date","Day","Format (Reel / Static / Carousel / Story)","Content pillar","Concept / hook","On-screen text","Caption draft","Reference link 1","Reference link 2","Needs shoot?","Shoot date","Assets needed","Assigned to","Due date","Client status","Production status","Notes"],
 [["Aurique",1,"2027-01-02","Sat","Reel","Education","(example row - replace)","","","","","Yes","","Product, model","","","Pending","Not started",""]],
 [18,8,13,8,20,16,40,26,40,34,34,10,12,24,14,12,14,16,30])

sheet("Monthly workflow", ["When (for a January calendar)","Step","Owner","Output"], [
 ["1-5 Dec","Competitor check on Instagram + Pinterest: confirm 10 accounts per brand, save 15-20 reference posts each","Lead","Competitors sheet completed with links"],
 ["6-10 Dec","Draft calendars: 20 posts + stories per brand, each with reference links","Lead","One calendar tab per brand"],
 ["11-15 Dec","Client walkthroughs and approval","Lead + clients","Approved calendars"],
 ["16-18 Dec","Shoot planning: group posts by location/product/model, book shoot days","Lead","Shot lists, shoot dates"],
 ["19-31 Dec","Shoots, then design/editing in weekly batches; assign in calendar","Team of 4","Week 1-2 content finished before 1 Jan"],
 ["Every week in Jan","Finish next week's batch by Thursday; client sign-off Friday","Team","Rolling one-week buffer"],
 ["From 1 Jan","Start February research (same cycle, one month ahead)","Lead",""],
], [26,70,18,40])

sheet("Workload", ["Item","Number","Note"], [
 ["Brands",7,""],["Feed posts per month",140,"7 x 20"],["Stories per month (minimum)",210,"7 x 30"],["Stories per month (maximum)",420,"if every brand were 60"],
 ["Working days in a month",22,"approx."],["Feed posts to finish per working day",6.4,"140 / 22, across 4 people = ~1.6 each"],
 ["Stories to finish per working day","9.5 - 19","use 5-6 reusable story templates per brand to keep this light"],
 ["Suggested mix per brand","8 reels / 7 statics / 5 carousels","adjust per brand after competitor check"],
], [38,30,60])
wb.save("Content_Planning_Jan_2027.xlsx")
