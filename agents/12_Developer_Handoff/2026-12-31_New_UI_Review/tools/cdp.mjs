// Minimal CDP driver using system Chrome + Node built-in WebSocket
import { spawn } from 'node:child_process';
import fs from 'node:fs';
const CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
export async function launch(port=9333){
  const ud=fs.mkdtempSync('' + (process.env.TMPDIR||'/tmp/') + 'ssn-chrome-');
  const p=spawn(CHROME,['--headless=new',`--remote-debugging-port=${port}`,`--user-data-dir=${ud}`,'--no-first-run','--hide-scrollbars','--disable-extensions','about:blank'],{stdio:'ignore'});
  for(let i=0;i<50;i++){ try{ const r=await fetch(`http://127.0.0.1:${port}/json/version`); if(r.ok) break;}catch{} await new Promise(r=>setTimeout(r,200)); }
  const tabs=await (await fetch(`http://127.0.0.1:${port}/json`)).json();
  const t=tabs.find(x=>x.type==='page');
  const ws=new WebSocket(t.webSocketDebuggerUrl); await new Promise(r=>ws.onopen=r);
  let id=0; const pend=new Map(); const listeners=[];
  ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&pend.has(m.id)){const {res,rej}=pend.get(m.id);pend.delete(m.id); m.error?rej(new Error(JSON.stringify(m.error))):res(m.result);} else listeners.forEach(f=>f(m));};
  const send=(method,params={})=>new Promise((res,rej)=>{const i=++id;pend.set(i,{res,rej});ws.send(JSON.stringify({id:i,method,params}));});
  return {send,on:f=>listeners.push(f),close:()=>{try{ws.close()}catch{};p.kill();}};
}
