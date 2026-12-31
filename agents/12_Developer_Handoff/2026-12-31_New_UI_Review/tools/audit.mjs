import { launch } from './cdp.mjs';
import fs from 'node:fs';
const OUT=process.argv[2]; fs.mkdirSync(OUT+'/shots',{recursive:true});
const BASE='https://lyfprojects.com/ss-new-ui';
const PAGES=JSON.parse(process.argv[3]);
const VPS=[{n:'desktop',w:1440,h:900,m:false},{n:'tablet',w:768,h:1024,m:true},{n:'mobile',w:390,h:844,m:true}];
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const c=await launch();
const {send}=c; const logs=[]; let cur='';
c.on(m=>{ if(m.method==='Runtime.exceptionThrown') logs.push({page:cur,type:'js-exception',text:m.params.exceptionDetails?.exception?.description?.slice(0,200)||m.params.exceptionDetails.text});
 if(m.method==='Log.entryAdded'&&m.params.entry.level==='error') logs.push({page:cur,type:'console',text:(m.params.entry.text||'').slice(0,200),url:m.params.entry.url});
 if(m.method==='Network.responseReceived'&&m.params.response.status>=400) logs.push({page:cur,type:'http '+m.params.response.status,text:m.params.response.url.slice(0,200)}); });
await send('Page.enable'); await send('Runtime.enable'); await send('Log.enable'); await send('Network.enable');
const probe=fs.readFileSync(new URL('./probe.js',import.meta.url),'utf8');
const results=[];
for(const [slug,path] of PAGES){
  for(const vp of VPS){
    cur=slug+'@'+vp.n;
    await send('Emulation.setDeviceMetricsOverride',{width:vp.w,height:vp.h,deviceScaleFactor:1,mobile:vp.m});
    await send('Emulation.setUserAgentOverride',{userAgent: vp.m?'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'});
    await send('Page.navigate',{url:BASE+path}); await sleep(6000);
    // first-view screenshot (with banners, as a real visitor sees it)
    let s=await send('Page.captureScreenshot',{format:'jpeg',quality:70});
    fs.writeFileSync(`${OUT}/shots/${slug}_${vp.n}_fold.jpg`,Buffer.from(s.data,'base64'));
    const r=await send('Runtime.evaluate',{expression:probe,returnByValue:true,awaitPromise:true});
    const data=r.result.value||{err:JSON.stringify(r.exceptionDetails||r.result)};
    // full-page screenshot (cap 9000px)
    const H=Math.min(data.scrollH||vp.h,9000);
    s=await send('Page.captureScreenshot',{format:'jpeg',quality:55,captureBeyondViewport:true,clip:{x:0,y:0,width:vp.w,height:H,scale:vp.n==='desktop'?0.5:0.7}});
    fs.writeFileSync(`${OUT}/shots/${slug}_${vp.n}_full.jpg`,Buffer.from(s.data,'base64'));
    results.push({slug,path,vp:vp.n,...data});
    console.log(slug,vp.n,data.status||'',data.scrollH, data.err||'');
  }
}
fs.writeFileSync(OUT+'/results.json',JSON.stringify({results,logs},null,1));
c.close(); process.exit(0);
