import { launch } from './cdp.mjs';
import fs from 'node:fs';
const OUT=process.argv[2]; fs.mkdirSync(OUT,{recursive:true});
const BASE='https://lyfprojects.com/ss-new-ui'; const PAGES=JSON.parse(process.argv[3]); const MAX=+process.argv[4]||6;
const VPS=[{n:'mobile',w:390,h:844,m:true},{n:'desktop',w:1440,h:900,m:false}];
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const c=await launch(9334); const {send}=c; await send('Page.enable');
for(const vp of VPS){
 await send('Emulation.setDeviceMetricsOverride',{width:vp.w,height:vp.h,deviceScaleFactor:1,mobile:vp.m});
 await send('Emulation.setUserAgentOverride',{userAgent: vp.m?'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'});
 for(const [slug,path] of PAGES){
  await send('Page.navigate',{url:BASE+path}); await sleep(5500);
  await send('Runtime.evaluate',{expression:`[...document.querySelectorAll('button')].find(b=>/^\\s*Decline\\s*$/.test(b.innerText))?.click()`});
  await sleep(800);
  const H=(await send('Runtime.evaluate',{expression:'document.documentElement.scrollHeight',returnByValue:true})).result.value;
  const n=Math.min(MAX,Math.ceil(H/vp.h));
  for(let i=0;i<n;i++){
   await send('Runtime.evaluate',{expression:`window.scrollTo(0,${i*vp.h})`}); await sleep(900);
   const s=await send('Page.captureScreenshot',{format:'jpeg',quality:72});
   fs.writeFileSync(`${OUT}/${slug}_${vp.n}_${String(i).padStart(2,'0')}.jpg`,Buffer.from(s.data,'base64'));
  }
  console.log(vp.n,slug,H,n);
 }
}
c.close(); process.exit(0);
