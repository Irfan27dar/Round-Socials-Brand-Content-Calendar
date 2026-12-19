import os,glob,shutil
from PIL import Image
P=[("01","01 Jan Fri","Hello January","Single","New year, same orange. 🧡\n\nWe start 2027 with fresh ideas, a full shot list and far too much karak. What's the one thing you want your brand to do better this year? Tell us below.","marketing agency Dubai, social media agency Dubai, new year marketing 2027"),
("02","28 Dec Mon","Q1 dates","Carousel","UAE marketing calendar for Q1 2027: save the dates before they sneak up on you. 👀\n\nRamadan is expected around 8 February, and Valentine's Day lands inside it. Eid is expected around 9 or 10 March. If you start four weeks before each date, you won't be rushing the night before.\n\nRamadan and Eid dates depend on the moon sighting. Which one are you planning for first?","UAE marketing calendar 2027, Ramadan 2027 marketing, Dubai events 2027, content calendar UAE"),
("03","06 Jan Wed","Agency bingo","Single","Agency life in Dubai, week one of January. 😅\n\nWe love our clients. We also have a full card already. How many did you get? Tag the person who always says \"just one small change\".","agency life Dubai, marketing memes, creative agency Dubai"),
("04","31 Dec Thu","Resolutions","Carousel","Five marketing resolutions for your small business that you'll still be keeping in March. ✨\n\nNo big promises. Just five small habits that make your content easier and better. Save it, then pick one to start on Monday.\n\nWhich one do you need the most? We'd say number three.","marketing tips for small business UAE, content planning Dubai, Instagram for business"),
("05","11 Jan Mon","Ramadan in four weeks","Carousel","Ramadan marketing in the UAE starts now, not on day one. 🌙\n\nIt's expected around 8 February, so you've got about four weeks. One job a week: decide your offer, shoot it all together, write it in Arabic too, then schedule it and be there to reply.\n\nNeed a hand? DM us RAMADAN.","Ramadan marketing UAE, Ramadan content ideas, Ramadan campaign Dubai, restaurant marketing Dubai"),
("06","19 Dec Sat","Post more","Single","Your content strategy can't just be \"post more\". 👀\n\nIf three posts a week aren't working, ten won't fix it. Know who you're talking to, what you want them to do, and why they should care. Then post.\n\nAgree or disagree?","content strategy Dubai, social media strategy UAE, social media agency Dubai"),
("07","21 Dec Mon","One table, five posts","Carousel","Restaurant content in Dubai: how we got five posts from one table. 🍽️\n\nThe person, the movement, the close-up, the quiet one and the extra. Same table, same shoot, five different reasons to stop scrolling.\n\nShot for Biryaniwalla & Co. Which one would you post first?","restaurant photography Dubai, food content creator Dubai, restaurant marketing UAE"),
("08","18 Jan Mon","Blue Monday","Single","They call today Blue Monday. We had to fix the colour. 🧡\n\nSame drink, better mood. What's your brand colour, and could people spot it without your logo?","brand colours, branding agency Dubai, Blue Monday 2027"),
("09","21 Dec Mon","The receipt","Single","What goes into one Instagram post? Here's the receipt. 🧾\n\nOkay, we made the numbers up. The karak count is close, though. Send this to someone who thinks it only takes five minutes.","behind the scenes marketing agency, content creation Dubai, social media management UAE"),
("10","26 Dec Sat","Screenshot","Single","Beauty brand content that people save, send and screenshot. 📸\n\nA like takes a second. A screenshot means they're coming back for it. That's the one we plan for.\n\nShot for Aurique. What's the last thing you screenshotted?","beauty brand marketing Dubai, skincare photography UAE, product photography Dubai"),
("11","27 Dec Sun","Interview your agency","Carousel","How to choose a marketing agency in Dubai: ask these five questions first. 👀\n\nGood agencies like these questions. If the answers are fuzzy, that's your answer too. Save this for your next meeting.\n\nAsk us all five. DM us ROUND.","how to choose a marketing agency Dubai, social media agency UAE, marketing agency questions"),
("12","27 Dec Sun","The details issue","Single","Product photography in Dubai is all about the small things. 🌸\n\nThe light on one petal. The fold in the paper. The bit nobody asks for but everybody notices. We'd happily give it a magazine cover, so we did.\n\nFlowers by Floarea.","product photography Dubai, florist marketing Dubai, luxury brand content UAE"),
("13","29 Jan Fri","Valentine's in Ramadan","Carousel","Valentine's Day falls in Ramadan this year, so your usual plan needs a rethink. 🌹\n\nIt's still a lovely time for gifts. Just think warmer words, family as well as couples, and posts after sunset.\n\nFlowers by Floarea. Are you changing your plan this year?","Valentine's marketing UAE 2027, Ramadan gifting Dubai, flower shop marketing Dubai")]
P+=[
('14', '20 Dec Sun', 'What you see, what we see', 'Carousel', 'Behind the scenes of a content shoot in Dubai. You see flowers. We see the one leaf in the wrong place. 🌸\n\nThe best shoots look easy from the outside. Swipe to see the cables, the lights and the person holding still behind the camera.\n\nFlowers by Floarea. Food by Biryaniwalla & Co.', 'behind the scenes content shoot Dubai, content production UAE, product shoot Dubai'),
('15', '26 Dec Sat', 'Pretty, not selling', 'Carousel', "Why isn't your Instagram content bringing in sales? It might be too busy being pretty. 👀\n\nThree things to check today: do people know what you sell, do they know what to do next, and are they the people who can buy from you?\n\nDM us PRETTY and we'll tell you what your page is missing.", 'Instagram content that sells, social media strategy Dubai, small business marketing UAE'),
('16', '22 Dec Tue', "Things you'll hear on our shoots", 'Carousel', 'Content shoot days in Dubai sound a bit like this. 🎬\n\nOkay, we may have tidied up the quotes. The four minutes of sun are very real. What does your team always say on a shoot day?', 'content shoot Dubai, videographer Dubai, social media agency behind the scenes'),
('17', '30 Dec Wed', 'Asking AI', 'Carousel', 'SEO, GEO and AEO in plain English. Your customers are asking AI where to go, so does it know your brand? 🔎\n\nTry it now. Ask your favourite AI for the best business like yours in Dubai. Did you come up?\n\nSave this, and fix the three things on the last slide first.', 'SEO agency Dubai, GEO and AEO explained, how to show up in AI search'),
('18', '24 Dec Thu', 'You asked, we answered', 'Carousel', 'How long do ads take to work? Can you get me in the news? When will I be on page one? You asked, so here are straight answers. 💬\n\nGot another marketing question? Drop it in the comments. The best ones go in the next round.', 'marketing questions answered, Meta ads Dubai, PR agency Dubai, SEO UAE'),
('19', '29 Dec Tue', 'Real numbers', 'Carousel', "Instagram results for a Dubai wellness brand, with the honest bit left in. 📊\n\n308,613 views in a month, and most of them came from ads. But most of the likes, comments, saves and shares didn't. They came from one good reel.\n\nAds get you seen. Good content gets you liked. Which one does your page need more of?", 'Instagram results Dubai, Meta ads results UAE, social media case study Dubai'),
('20', '28 Dec Mon', 'Get featured', 'Single', "How do you get your brand in the news in Dubai? Start with a real story. 🗞️\n\nA first showroom. A new launch. Something that's actually news. These are our clients Honeypot Furniture and Two Guys Home Furnishings.\n\nWhat's your brand's news this year? Tell us, we might know who'd want it.", 'PR agency Dubai, get featured in UAE press, brand awareness Dubai'),
('21', '23 Dec Wed', 'Your problem, our job', 'Single', "Three things small business owners in Dubai tell us every week. 💬\n\nNobody calls. People leave the website. There's no time for content. Which one is you?\n\nTell us below or send us a DM. We'll take it from there.", 'social media agency Dubai, small business marketing help UAE, content creation Dubai')]
P+=[
('23','25 Dec Fri','If Santa was our client','Carousel',"If Santa was a client at our Dubai marketing agency, this is the feedback we'd get. 🎅\n\nMore red. Some snow. One more take of the chimney, just to be safe.\n\nWe'd still do it, and we'd still love every minute. Merry Christmas from all of us at Round Social.\n\nWhich one have you heard this year? Or said? 👀","Christmas marketing Dubai, marketing agency Dubai, agency life, Christmas content ideas UAE"),
('24','31 Dec Thu','Another round','Carousel',"Another round? Happy New Year from your social media agency in Dubai. 🥂\n\nA round of coffee for the early call times. Flowers for the clients who trusted us. Dinner for the shoots that ran late.\n\nThank you for a lovely 2026. Who are you buying a round for? Tag them.","New Year 2027 Dubai, social media agency Dubai, creative agency UAE")]
P.sort(key=lambda p:p[1][:2])
P.sort(key=lambda p:(p[1][3:6]=='Jan',p[1][:2]))
shutil.rmtree('Final',ignore_errors=True);os.makedirs('Final')
md=['# Round Social: 19 December 2026 to January 2027 posts and captions\n','23 posts, 83 images, all 1080 x 1440. The 23 December reel lives in rs-bts-reel, the six newer ones in rs-grid-reels.\n']
for i,d,t,f,c,k in P:
    fs=sorted(glob.glob(f'slides/{i}.png')+glob.glob(f'slides/{i}-*.png'));o=f"Final/{d} - {t.replace(chr(39),'')}";os.makedirs(o)
    for n,x in enumerate(fs,1): Image.open(x).convert('RGB').save(f'{o}/{n:02}.jpg',quality=95,subsampling=0)
    open(o+'/caption.txt','w').write(c+'\n\n'+k+'\n')
    md.append(f"\n## {d} - {t} ({f}{', '+str(len(fs))+' slides' if len(fs)>1 else ''})\n\n{c}\n\n{k}\n")
open('Final/Captions.md','w').write('\n'.join(md))
W,H=405,540
import json
G=[(int(p[1][:2])+(100 if 'Jan' in p[1] else 0),int(p[0]),sorted(glob.glob(f'slides/{p[0]}.png')+glob.glob(f'slides/{p[0]}-1.png'))[0]) for p in P]+[(23,22,'../../rs-bts-reel/cover.jpg')]
G+=[(int(r['iso'][8:])+(100 if r['iso']>'2027' else 0),r['n'],f"../grids/roundsocial-2027-01/{r['n']}.jpg") for r in json.load(open('../../rs-grid-reels/reels.json'))]
G.sort(reverse=True);json.dump([x[1] for x in G],open('grid_order.json','w'));rows=-(-len(G)//3)
g=Image.new('RGB',(3*W+16,rows*(H+8)-8),'white')
from PIL import ImageDraw
for n,(d,k,x) in enumerate(G):  # newest first, like the profile
    im=Image.open(x).convert('RGB').resize((W,H))
    if k==22 or k>24:
        q=ImageDraw.Draw(im);q.rounded_rectangle([W-58,16,W-16,58],10,fill='white');q.polygon([(W-44,26),(W-44,48),(W-27,37)],fill='black')
    g.paste(im,(n%3*(W+8),n//3*(H+8)))
g.save('Final/Grid preview.jpg',quality=92)
cs=[p for p in P if p[3]=='Carousel'];W,H=324,432
g=Image.new('RGB',(6*(W+8),len(cs)*(H+8)),'white')
for r,p in enumerate(cs):
    for n,x in enumerate(sorted(glob.glob(f'slides/{p[0]}-*.png'))): g.paste(Image.open(x).convert('RGB').resize((W,H)),(n*(W+8),r*(H+8)))
g.save('Final/All carousels.jpg',quality=92)
