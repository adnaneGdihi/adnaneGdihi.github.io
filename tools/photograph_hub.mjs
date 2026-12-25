// Photograph sections of the demo dashboard (needs puppeteer-core and Chromium):
//   node tools/photograph_hub.mjs /absolute/path/of/demo_hub/OUT tools/hub     then convert the PNGs to WebP
import p from 'puppeteer-core';
const [,,R,OUT]=process.argv;const b=await p.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--allow-file-access-from-files','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const g=await b.newPage();await g.emulateMediaFeatures([{name:'prefers-color-scheme',value:'dark'}]);await g.setViewport({width:760,height:900,deviceScaleFactor:2});
const d='file://'+R+'/hub/';
for(const [u,list] of [['index.html',{glance:'Campaigns at a glance',board:'Test leaderboard'}],['campaign/acceleration_sweep.html',{space:'Search space',sweep:'Acceleration sweep'}],['run/acceleration_sweep_model_b_r4.html',{curves:'Training curves',slices:'Per-slice explorer',images:'Validation images'}]]){
 await g.goto(d+u);await new Promise(r=>setTimeout(r,2500));
 await g.addStyleTag({content:'.modebar{display:none!important}'});
 for(const [n,h] of Object.entries(list)){const e=await g.evaluateHandle(h=>[...document.querySelectorAll('h2')].find(x=>x.textContent.trim()==h)?.closest('section')||[...document.querySelectorAll('h2')].find(x=>x.textContent.trim()==h)?.parentElement,h);
  await e.evaluate(x=>x.scrollIntoView());await new Promise(r=>setTimeout(r,900));const bx=await e.boundingBox();console.log(n,JSON.stringify(bx));await e.screenshot({path:`${OUT}/${n}.png`});}}
await b.close();
