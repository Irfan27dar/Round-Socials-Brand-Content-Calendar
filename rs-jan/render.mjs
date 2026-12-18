import {createRequire} from 'module';import fs from 'fs';
const r=createRequire('/Users/mac/Documents/Uplux Properties/Claude Code/rs-store-reel/package.json');
let pw;try{pw=r('puppeteer')}catch{try{pw=r('puppeteer-core')}catch{pw=null}}
const only=process.argv[2];const url='file://'+encodeURI(process.cwd()+'/posts.html');
const exe='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
let b,pg;if(pw){b=await pw.launch({executablePath:exe,headless:true,args:['--allow-file-access-from-files']});pg=await b.newPage();await pg.setViewport({width:1080,height:1440})}
else{const {chromium}=r('playwright');b=await chromium.launch({executablePath:exe});pg=await b.newPage({viewport:{width:1080,height:1440}})}
await pg.goto(url,{waitUntil:'load'});await pg.evaluate(()=>document.fonts.ready);await new Promise(x=>setTimeout(x,1500));
const over=await pg.evaluate(()=>[...document.querySelectorAll('.t')].filter(t=>{const a=t.getBoundingClientRect(),s=t.closest('.s').getBoundingClientRect();return a.top<s.top+40||a.bottom>s.bottom-40||t.scrollWidth>t.clientWidth+2}).map(t=>t.closest('.s').id));console.log('overflow',over);
fs.mkdirSync('slides',{recursive:true});
for(const e of await pg.$$('.s')){const id=await e.evaluate(x=>x.id);if(only&&!id.startsWith(only))continue;await e.screenshot({path:`slides/${id}.png`})}
await b.close();
