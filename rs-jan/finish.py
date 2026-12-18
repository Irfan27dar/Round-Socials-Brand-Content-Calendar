import os,glob,shutil
from PIL import Image
P=[("01","01 Jan Fri","Hello January","Single","New year, same orange. 🧡\n\nWe start 2027 with fresh ideas, a full shot list and far too much karak. What's the one thing you want your brand to do better this year? Tell us below.","marketing agency Dubai, social media agency Dubai, new year marketing 2027"),
("02","04 Jan Mon","Q1 dates","Carousel","UAE marketing calendar for Q1 2027: save the dates before they sneak up on you. 👀\n\nRamadan is expected around 8 February, and Valentine's Day lands inside it. Eid is expected around 9 or 10 March. If you start four weeks before each date, you won't be rushing the night before.\n\nRamadan and Eid dates depend on the moon sighting. Which one are you planning for first?","UAE marketing calendar 2027, Ramadan 2027 marketing, Dubai events 2027, content calendar UAE"),
("03","06 Jan Wed","Agency bingo","Single","Agency life in Dubai, week one of January. 😅\n\nWe love our clients. We also have a full card already. How many did you get? Tag the person who always says \"just one small change\".","agency life Dubai, marketing memes, creative agency Dubai"),
("04","08 Jan Fri","Resolutions","Carousel","Five marketing resolutions for your small business that you'll still be keeping in March. ✨\n\nNo big promises. Just five small habits that make your content easier and better. Save it, then pick one to start on Monday.\n\nWhich one do you need the most? We'd say number three.","marketing tips for small business UAE, content planning Dubai, Instagram for business"),
("05","11 Jan Mon","Ramadan in four weeks","Carousel","Ramadan marketing in the UAE starts now, not on day one. 🌙\n\nIt's expected around 8 February, so you've got about four weeks. One job a week: decide your offer, shoot it all together, write it in Arabic too, then schedule it and be there to reply.\n\nNeed a hand? DM us RAMADAN.","Ramadan marketing UAE, Ramadan content ideas, Ramadan campaign Dubai, restaurant marketing Dubai"),
("06","13 Jan Wed","Post more","Single","Your content strategy can't just be \"post more\". 👀\n\nIf three posts a week aren't working, ten won't fix it. Know who you're talking to, what you want them to do, and why they should care. Then post.\n\nAgree or disagree?","content strategy Dubai, social media strategy UAE, social media agency Dubai"),
("07","15 Jan Fri","One table, five posts","Carousel","Restaurant content in Dubai: how we got five posts from one table. 🍽️\n\nThe person, the movement, the close-up, the quiet one and the extra. Same table, same shoot, five different reasons to stop scrolling.\n\nShot for Biryaniwalla & Co. Which one would you post first?","restaurant photography Dubai, food content creator Dubai, restaurant marketing UAE"),
("08","18 Jan Mon","Blue Monday","Single","They call today Blue Monday. We had to fix the colour. 🧡\n\nSame drink, better mood. What's your brand colour, and could people spot it without your logo?","brand colours, branding agency Dubai, Blue Monday 2027"),
("09","20 Jan Wed","The receipt","Single","What goes into one Instagram post? Here's the receipt. 🧾\n\nOkay, we made the numbers up. The karak count is close, though. Send this to someone who thinks it only takes five minutes.","behind the scenes marketing agency, content creation Dubai, social media management UAE"),
("10","22 Jan Fri","Screenshot","Single","Beauty brand content that people save, send and screenshot. 📸\n\nA like takes a second. A screenshot means they're coming back for it. That's the one we plan for.\n\nShot for Aurique. What's the last thing you screenshotted?","beauty brand marketing Dubai, skincare photography UAE, product photography Dubai"),
("11","25 Jan Mon","Interview your agency","Carousel","How to choose a marketing agency in Dubai: ask these five questions first. 👀\n\nGood agencies like these questions. If the answers are fuzzy, that's your answer too. Save this for your next meeting.\n\nAsk us all five. DM us ROUND.","how to choose a marketing agency Dubai, social media agency UAE, marketing agency questions"),
("12","27 Jan Wed","The details issue","Single","Product photography in Dubai is all about the small things. 🌸\n\nThe light on one petal. The fold in the paper. The bit nobody asks for but everybody notices. We'd happily give it a magazine cover, so we did.\n\nFlowers by Floarea.","product photography Dubai, florist marketing Dubai, luxury brand content UAE"),
("13","29 Jan Fri","Valentine's in Ramadan","Carousel","Valentine's Day falls in Ramadan this year, so your usual plan needs a rethink. 🌹\n\nIt's still a lovely time for gifts. Just think warmer words, family as well as couples, and posts after sunset.\n\nFlowers by Floarea. Are you changing your plan this year?","Valentine's marketing UAE 2027, Ramadan gifting Dubai, flower shop marketing Dubai")]
shutil.rmtree('Final',ignore_errors=True);os.makedirs('Final')
md=['# Round Social: January 2027 posts and captions\n','13 posts, 40 images, all 1080 x 1440. Monday, Wednesday, Friday.\n']
for i,d,t,f,c,k in P:
    fs=sorted(glob.glob(f'slides/{i}.png')+glob.glob(f'slides/{i}-*.png'));o=f"Final/{d} - {t.replace(chr(39),'')}";os.makedirs(o)
    for n,x in enumerate(fs,1): Image.open(x).convert('RGB').save(f'{o}/{n:02}.jpg',quality=95,subsampling=0)
    open(o+'/caption.txt','w').write(c+'\n\n'+k+'\n')
    md.append(f"\n## {d} - {t} ({f}{', '+str(len(fs))+' slides' if len(fs)>1 else ''})\n\n{c}\n\n{k}\n")
open('Final/Captions.md','w').write('\n'.join(md))
W,H=405,540
g=Image.new('RGB',(3*W+16,5*H+32),'white')
for n,p in enumerate(reversed(P)):  # newest first, like the profile
    x=sorted(glob.glob(f'slides/{p[0]}.png')+glob.glob(f'slides/{p[0]}-1.png'))[0]
    g.paste(Image.open(x).convert('RGB').resize((W,H)),(n%3*(W+8),n//3*(H+8)))
g.save('Final/Grid preview.jpg',quality=92)
cs=[p for p in P if p[3]=='Carousel'];W,H=324,432
g=Image.new('RGB',(6*(W+8),6*(H+8)),'white')
for r,p in enumerate(cs):
    for n,x in enumerate(sorted(glob.glob(f'slides/{p[0]}-*.png'))): g.paste(Image.open(x).convert('RGB').resize((W,H)),(n*(W+8),r*(H+8)))
g.save('Final/All carousels.jpg',quality=92)
