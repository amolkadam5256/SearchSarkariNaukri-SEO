import { launch } from './cdp.mjs'; import fs from 'node:fs';
const [,,IN,OUT]=process.argv; const c=await launch(9338); const {send}=c; await send('Page.enable');
await send('Page.navigate',{url:'file://'+IN}); await new Promise(r=>setTimeout(r,2500));
const r=await send('Page.printToPDF',{printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:8px;color:#888;width:100%;text-align:center">SearchSarkariNaukri · New UI review · page <span class="pageNumber"></span> of <span class="totalPages"></span></div>'});
fs.writeFileSync(OUT,Buffer.from(r.data,'base64')); c.close(); process.exit(0);
