"""Ad creatives tab (12 Dec 2026): mea Beauty Lounge and Empress Balinese Massage (EBM) are ads-only clients,
so they get their own 'Ad creatives' view instead of a monthly grid. Latest round of each campaign only (user's pick).

Run:  uv run -q --with pillow python ads.py      -> grids/ads/<folder>/NN.jpg|mp4 (web copies) + ads.json
build_grid.py reads ads.json into the page as ADS. Approval/comments are stored under keys 'ads_<handle>_<id>'.
"""
import glob, json, os, re, subprocess
from PIL import Image

RM = "/Users/mac/Documents/Projects/round media/"
MEA = RM + "Mea beauty/Edited/"
EBM = RM + "Empress Balinese Massage/"
FF = "/opt/homebrew/opt/ffmpeg-full/bin/"

def st(path, title): return ("Static", path, title)
def vd(path, title): return ("Video", path, title)

FEST = MEA + "Festive Collection/Set D - paid ads/mea festive D "
BLONDE = MEA + "Signature California Blonde/"
ED = BLONDE + "Static ads round 2 editorial/mea signature blonde "
XM = MEA + "Christmas videos/mea christmas "
DN = EBM + "Edited Ads/Ads/Set 4 - Photo-led/Empress_DateNight_"

# EBM sets approved 28 Dec 2026: art and copy come from each set folder ("Ad copy - *.txt"), numbered by the _N_ in the file name.
SETS = [(14, "Campaign of five", "Five angles, all from the client's own footage."),
        (15, "Second five", "One service or moment per ad, real footage."),
        (16, "Third five", "Bold headlines on real footage."),
        (17, "Idea-led five", "The picture carries the idea."),
        (18, "AI idea five", "Pictures made with AI, using the real uniform and logo as reference."),
        (19, "AI idea five, part 2", "Pictures made with AI, using the real uniform and logo as reference."),
        (20, "Handmade five", "Pictures made with AI in handmade styles: embroidery, paper, towels, clay and sand."),
        (21, "Real photos five", "The client's own footage, cleaned and upscaled.")]
def ebm_set(no, name, note):
    d = f"{EBM}Edited Ads/Ads/Set {no} - {name}/"; txt = open(glob.glob(d + "Ad copy*.txt")[0]).read(); items = []
    for f in sorted(glob.glob(d + "Empress_*_1080x1350.jpg"), key=lambda p: int(re.search(r"_(\d)_[A-Za-z]+_1080", p)[1])):
        n = re.search(r"_(\d)_[A-Za-z]+_1080", f)[1]
        if no == 14:
            b = re.search(rf"^AD {n} - .*?(?=^AD \d - |\Z)", txt, re.S | re.M)[0]
            head = re.search(r"On the ad:\s*(.+)", b)[1]
            post = "\n".join(l.strip() for l in re.search(r"Post text:(.*?)Ad headline:", b, re.S)[1].strip().split("\n"))
        else:
            b = re.search(rf"^{n}\. .*?(?=^\d\. [A-Z]|\Z)", txt, re.S | re.M)[0]
            head = re.search(r"Headline: (.+)", b)[1].replace(" (all crossed out)", ""); post = re.search(r"Post text: (.+)", b)[1]
        items.append(("Static", f, head.strip(), post.strip()))
    return (f"Set {no}: {name}", "Approved. " + note, items)

IB = EBM + "Videos/Inside the body/Empress - Inside the body - "

ADS = [
    ("mea.beauty.lounge", "mea Beauty Lounge", "Paid ads, boutique salon", "mea", [
        ("Festive Collection", "Set D, the paid-ad round: packages, prices and savings up front. Sage and ivory versions for A/B tests.", [
            st(FEST + "edit 1 4320x5400.jpg", "The Festive Edit, version 1"), st(FEST + "edit 2 4320x5400.jpg", "The Festive Edit, version 2"),
            st(FEST + "glow 1 4320x5400.jpg", "The Christmas Glow, version 1"), st(FEST + "glow 2 4320x5400.jpg", "The Christmas Glow, version 2"),
            st(FEST + "ultimate 1 4320x5400.jpg", "The Ultimate, version 1"), st(FEST + "ultimate 2 4320x5400.jpg", "The Ultimate, version 2"),
            st(FEST + "ultimate 3 4320x5400.jpg", "The Ultimate, version 3"),
            st(FEST + "facial 1 4320x5400.jpg", "Facial, version 1"), st(FEST + "facial 2 4320x5400.jpg", "Facial, version 2"),
            st(FEST + "lashes 1 4320x5400.jpg", "Lashes, version 1"), st(FEST + "lashes 2 4320x5400.jpg", "Lashes, version 2")]),
        ("Christmas videos", "Three festive 9:16 ads from the salon's own footage.", [
            vd(XM + "1 - festive service showcase.mp4", "Festive service showcase"),
            vd(XM + "2 - gift of mea 9x16.mp4", "The gift of mea"),
            vd(XM + "3 - split screens and service tree 9x16.mp4", "Split screens and the service tree")]),
        ("Signature California Blonde", "Round 2 editorial statics and the five funnel videos (MOFU and BOFU).", [
            st(ED + "1 before after.jpg", "Before and after"), st(ED + "2 root detail.jpg", "Root detail"),
            st(ED + "3 editorial.jpg", "Editorial"), st(ED + "4 meet mehrnaz.jpg", "Meet Mehrnaz"),
            st(ED + "5 complimentary.jpg", "Complimentary"), st(ED + "6 magazine.jpg", "Magazine"),
            vd(BLONDE + "mea signature blonde 1 MOFU expertise 44s FINAL 4K.mp4", "MOFU: Expertise (44s)"),
            vd(BLONDE + "mea signature blonde 2 MOFU expertise short 20s FINAL 4K.mp4", "MOFU: Expertise, short (20s)"),
            vd(BLONDE + "mea signature blonde 3 MOFU come with me 43s FINAL 4K.mp4", "MOFU: Come with me (43s)"),
            vd(BLONDE + "mea signature blonde 4 BOFU introducing 24s FINAL 4K.mp4", "BOFU: Introducing (24s)"),
            vd(BLONDE + "mea signature blonde 5 BOFU retargeting 16s FINAL 4K.mp4", "BOFU: Retargeting (16s)")]),
        ("Service ads", "Highlights and Healthy Hair Reset video ads.", [
            vd(MEA + "mea highlights ad  FINAL 4K.mp4", "Highlights"),
            vd(MEA + "mea healthy hair ad FINAL 4K.mp4", "Healthy Hair Reset")]),
    ]),
    ("empress.balinese.massage", "Empress Balinese Massage", "Paid ads, home massage", "empress", [
        ("Date Night", "Set 4, the photo-led round.", [
            st(DN + "23_Greeting.jpg", "Greeting"), st(DN + "24_Swans.jpg", "Swans"), st(DN + "25_SideBySide.jpg", "Side by side"),
            st(DN + "26_SwitchOff.jpg", "Switch off"), st(DN + "27_GalleryPrint.jpg", "Gallery print"), st(DN + "28_Mosaic.jpg", "Mosaic")]),
        ("All services videos", "Two 9:16 ads that walk through the treatments, with Google reviews and the booking card.", [
            vd(EBM + "Videos/Empress - Video 1 - What does your body need (26s) 9x16.mp4", "What does your body need? (26s)"),
            vd(EBM + "Videos/Empress - Video 2 - The spa that comes to you (36s) 9x16.mp4", "The spa that comes to you (36s)")]),
        ("Inside the body", "The skin turns see-through under the therapist's hands to show what each massage does.", [
            vd(IB + "Combined A - Hot stone, Deep tissue, Reflexology (28s) 9x16.mp4", "Combined A: hot stone, deep tissue, reflexology (28s)"),
            vd(IB + "Combined B - Madero, Lymphatic, Reflexology (28s) 9x16.mp4", "Combined B: madero, lymphatic, reflexology (28s)"),
            vd(IB + "Deep tissue (20s) 9x16.mp4", "Deep tissue (20s)"),
            vd(IB + "Foot reflexology (19s) 9x16.mp4", "Foot reflexology (19s)"),
            vd(IB + "Hot stone (18s) 9x16.mp4", "Hot stone (18s)")]),
        *[ebm_set(*x) for x in SETS],
    ]),
]

V2 = {("empress", n) for n in (27, *range(33, 44), 45, 46)}  # client comments on the Canva deck, 28 Dec 2026, + new logo on the other AI ads, 29 Dec: art saved as NN-v2.jpg
SKIP = {("empress", 48)}  # taken off by the user; the number stays used so other ids do not move (48 = dog ad, 28 Dec 2026)

def dur(p):
    return float(subprocess.run([FF + "ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)

def main():
    out = []  # brand palettes are added by build_grid.py from its BRANDS list
    for handle, name, niche, folder, camps in ADS:
        d = f"grids/ads/{folder}"; os.makedirs(d, exist_ok=True); n = 0; cs = []
        for cname, note, items in camps:
            its = []
            for kind, src, title, *cap in items:
                n += 1
                if (folder, n) in SKIP: continue
                base = f"{d}/{n:02d}" + ("-v2" if (folder, n) in V2 else ""); it = {"id": f"a{n:02d}", "t": kind, "title": title, "img": base[6:] + ".jpg"}
                if cap: it["cap"] = cap[0]
                if kind == "Static":
                    if not os.path.exists(base + ".jpg"):
                        Image.open(src).convert("RGB").resize((1080, 1350), Image.LANCZOS).save(base + ".jpg", quality=90)
                else:
                    L = dur(src); it["vid"] = base[6:] + ".mp4"; it["len"] = round(L)
                    if not os.path.exists(base + ".mp4"):
                        subprocess.run([FF + "ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "scale=720:1280,fps=30", "-c:v", "libx264", "-crf", "26",
                                        "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", base + ".mp4"], check=True)
                    if not os.path.exists(base + ".jpg"):
                        subprocess.run([FF + "ffmpeg", "-v", "error", "-y", "-ss", f"{min(2.0, L * .15):.2f}", "-i", src, "-frames:v", "1",
                                        "-vf", "scale=540:960", "-q:v", "3", base + ".jpg"], check=True)
                its.append(it)
            cs.append({"name": cname, "note": note, "items": its})
        if folder == "empress": cs = cs[3:][::-1] + [cs[2], cs[1], cs[0]]  # newest approved sets first; ids stay fixed
        out.append({"handle": handle, "name": name, "niche": niche, "campaigns": cs})
        print(handle, n)
    json.dump(out, open("ads.json", "w"), indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()
