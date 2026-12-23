// EP=<episode> node render.js        all frames -> build/<episode>/frames/
// EP=<episode> node render.js 1.5 7  stills at these seconds
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const F=+process.argv[2]?process.argv.slice(2).map(Number):null;
const N=Math.floor(JSON.parse(fs.readFileSync(__dirname+`/build/${process.env.EP}/times.js`,'utf8').slice(10)).T*30),W=F?1:4;await Promise.all([...Array(W).keys()].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`file://${__dirname}/page.html?ep=${process.env.EP}`);await p.evaluate(()=>{render(.1);return Promise.all([...document.fonts].map(f=>f.load()))});
const L=F||[...Array(N).keys()].filter(i=>i%W==w&&i>=(+process.env.FROM||0)).map(i=>i/30);
for(const t of L){await p.evaluate(t=>render(t),t);await p.screenshot({path:F?`${__dirname}/build/${process.env.EP}/still-${t}.png`:`${__dirname}/build/${process.env.EP}/frames/${String(Math.round(t*30)).padStart(4,'0')}.jpg`,...(F?{}:{type:'jpeg',quality:95})})}}));await b.close()})()
