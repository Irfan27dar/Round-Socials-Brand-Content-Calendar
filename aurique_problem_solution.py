"""Aurique client feedback (4 Dec 2026): content should show a problem, then its solution, and explain why the jars are airless.
Rewrites the Aurique December posts from 6 Dec on. Dates, formats and references stay. Run: uv run --with openpyxl python aurique_problem_solution.py
Facts: theaurique.com product pages and Brand Guidelines 2026 ("Airless jars"). Say the jar "limits contact with air", never "no air"."""
from openpyxl import load_workbook
F = "Content_Planning_Dec_2026.xlsx"
KW = "\n\n"
P = {  # post: (pillar, concept, headline, caption, shoot)
4: ("Airless jar", "PROBLEM: an open jar lets air in and fingers go into the cream every day. SOLUTION: Aurique's airless pump jar. 12-15s: cap off, one press, cream comes out clean, onto the face. On-screen text only, no founder needed.",
    "Still dipping your fingers in your cream?", "An airless jar keeps fingers out of your face cream and limits its contact with air. Press once, and the rest stays sealed inside." + KW + "airless jar skincare, face cream Dubai, day cream UAE",
    "No - existing clips 6433 (press), 6526 (night cream), 6455 (onto the face). Not 6522 (opened jar) or 3986 (old label)"),
5: ("Problem > solution", "PROBLEM: dark spots that stay after summer. SOLUTION: tranexamic acid and niacinamide in Hydra Glow, every morning, with SPF on top.",
    "Dark spots still here?", "Dark spots after a Dubai summer? Hydra Glow has tranexamic acid and niacinamide to help fade the look of them. One pump each morning, then SPF." + KW + "dark spot cream UAE, tranexamic acid, niacinamide day cream", "No - design on existing still"),
6: ("Creator collab 1", "PROBLEM: the creator opens with one real problem they have with their skin. SOLUTION: their two-step routine, shown with the pump in use. Collab post.",
    "One skin problem. Two steps.", "(creator's own words) - brief: start with your own real problem, show the pump, no script read", "Creator shoots"),
7: ("Problem > solution", "PROBLEM: AC all day leaves skin tight. Slides: 1 the problem, 2 what AC does to the air, 3 signs to look for, 4 what helps (hyaluronic acid, ceramide NP), 5 one pump of Hydra Glow each morning.",
    "AC drying your skin?", "Dry skin from AC is easy to miss until your face feels tight. Swipe for the signs and what helps." + KW + "dry skin Dubai, skin barrier cream, hyaluronic acid moisturiser", "No - design"),
8: ("Problem > solution", "PROBLEM: sunscreen and makeup pill over cream. SOLUTION: Hydra Glow sinks in without a film. Real-time test: cream, SPF, makeup, no cuts. Publish only if it passes on camera.",
    "Makeup pilling by noon?", "Makeup pilling over your moisturiser? We tested Hydra Glow under SPF and foundation, in one take." + KW + "moisturiser under makeup, day cream Dubai, no pilling", "Yes - model + macro"),
9: ("Proof", "PROBLEM > SOLUTION in a customer's own words: pick a real review that names the problem first. Name and wording with permission.",
    "\"(real customer quote)\"", "Thank you for this one. More of your words in Highlights." + KW + "Aurique reviews, skincare UAE", "No - design"),
10: ("Problem > solution", "PROBLEM: rough, uneven texture. SOLUTION: retinal at night with Rejuvenate+, two or three nights a week to start. Lamp light, robe, one pump, slow and calm.",
    "Uneven texture? Start at night.", "Uneven skin texture? Rejuvenate+ is a retinal night cream that helps smooth the look of it. Start with two or three nights a week, and wear SPF the next morning." + KW + "retinal night cream UAE, skin texture, night cream Dubai", "Yes - model, evening set"),
11: ("Airless jar", "PROBLEM > SOLUTION, jar against jar. Slides: 1 hook, 2 open jar: air gets in each time, 3 open jar: fingers go in, 4 airless jar: limits both, 5 one press gives one dose, 6 save this.",
    "Open jar or airless jar?", "Why airless packaging matters in skincare: some actives weaken when they meet air. Swipe to see what changes inside the jar." + KW + "airless pump jar, vitamin C cream, skincare packaging", "No - design"),
12: ("Creator collab 2", "PROBLEM: the creator names their own evening skin problem in Arabic. SOLUTION: the two-step evening, pump in use. Collab post, Arabic captions.",
    "روتيني المسائي بخطوتين", "(creator's own words, Arabic) - brief: start with your own real problem", "Creator shoots"),
13: ("Airless jar", "PROBLEM: retinal weakens with air and light. SOLUTION: Rejuvenate+ sits in an airless jar that limits contact with air. Dark hero still, one line.",
    "Retinal doesn't like air.", "Retinal is sensitive to air, so our night cream comes in an airless jar. Each press gives you one dose and the rest stays sealed." + KW + "retinal cream UAE, airless jar, night cream Dubai", "No - design on existing still"),
14: ("Proof", "PROBLEM on day 1, named by the person. SOLUTION: both creams, same light, day 1 / 7 / 14. Publish only if the result is real and visible.",
    "14 days. Two creams.", "Her words, her skin, no filter." + KW + "skincare results, 14 day skincare routine, Dubai", "Yes - start filming by 8 Dec"),
15: ("Problem > solution", "PROBLEM: a shelf of products nobody finishes. SOLUTION: one cream for the day, one for the night. Editorial still.",
    "Ten steps? Try two.", "A simple skincare routine is easier to keep. Hydra Glow in the morning, Rejuvenate+ at night." + KW + "simple skincare routine, two step skincare, UAE", "Existing garden footage 6500-6511 or reshoot"),
16: ("Problem > solution", "Slides: 1 hook, 2 dryness > hyaluronic acid and ceramide NP, 3 dark spots > tranexamic acid, 4 fine lines > retinal and peptides, 5 which one is yours?",
    "3 skin problems, 2 creams", "Dryness, dark spots or fine lines: which one bothers you most? Swipe for what helps each one." + KW + "dry skin, dark spots, fine lines, skincare Dubai", "No - design"),
17: ("Airless jar", "PROBLEM: scooping too much cream. SOLUTION: the pump measures it, one press for face and neck. Founder or hands on camera.",
    "You're using too much", "How much face cream should you use? One pump covers your face and neck." + KW + "how to apply face cream, airless pump, day cream UAE", "Founder interview, or hands with existing pump clips"),
19: ("Airless jar", "PROBLEM: messy lids and cream under the nails. SOLUTION: unbox, cap off, one clean press. 7-9s sound-led loop. No open jar, no scooping.",
    "One press. No mess.", "The sound of an airless pump jar. Sound on." + KW + "skincare unboxing, airless pump, skincare ASMR", "Yes - macro, same day as post 8"),
20: ("Seasonal", "PROBLEM: routines dropped by February. SOLUTION: two steps, four weeks, one slide per week. Rejuvenate+ starts at two or three nights a week.",
    "A routine you'll keep", "A new year skincare routine with only two steps. Save it and start on the 1st." + KW + "new year skincare routine, two step skincare, Dubai", "No - design"),
}
wb = load_workbook(F); s = wb["Aurique Dec posts"]; h = {c.value: c.column for c in s[1]}
for r in range(2, s.max_row + 1):
    n = s.cell(r, h["Post #"]).value
    if n in P:
        for k, v in zip(("Pillar", "Concept", "On-screen text / headline", "Caption draft", "Needs shoot?"), P[n]): s.cell(r, h[k]).value = v
f = wb["Aurique findings"]
if not any(r[0].value == "Client feedback, 4 Dec" for r in f.iter_rows(min_row=2)):
    f.append(["Client feedback, 4 Dec", "Wants content that shows a problem and then its solution, and more on why the jars are airless.", "Posts from 6 Dec are built as problem > solution; five explain the airless jar. Never show an opened jar or fingers in the cream."])
wb.save(F); print(len(P), "posts rewritten")
