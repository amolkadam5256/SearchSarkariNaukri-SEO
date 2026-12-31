(async()=>{
 const q=s=>[...document.querySelectorAll(s)];
 const vw=innerWidth;
 const overflow=[]; for(const el of q('body *')){const r=el.getBoundingClientRect(); if(r.width>0&&(r.right>vw+2)&&getComputedStyle(el).position!=='fixed'){ let p=el.parentElement,clipped=false; while(p&&p!==document.body){const o=getComputedStyle(p).overflowX; if(o==='hidden'||o==='auto'||o==='scroll'||o==='clip'){clipped=true;break;} p=p.parentElement;} if(!clipped) overflow.push((el.tagName+'.'+(el.className&&el.className.baseVal===undefined?String(el.className).split(' ').slice(0,2).join('.'):'')+' →'+Math.round(r.right)).slice(0,90)); } }
 const small=[]; for(const a of q('a,button,input,select,[role=button]')){const r=a.getBoundingClientRect(); if(r.width>0&&r.height>0&&(r.width<24||r.height<24)) small.push(((a.innerText||a.getAttribute('aria-label')||a.tagName)+'').trim().slice(0,30)+` ${Math.round(r.width)}x${Math.round(r.height)}`);}
 const tiny=new Set(); for(const el of q('p,span,a,li,td,small,div')){ if(!el.childNodes.length) continue; const t=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().length>2); if(!t) continue; const fs=parseFloat(getComputedStyle(el).fontSize); const r=el.getBoundingClientRect(); if(fs<12&&r.width>0) tiny.add(fs+'px: '+el.textContent.trim().slice(0,40)); }
 const imgs=q('img'); const noalt=imgs.filter(i=>!i.hasAttribute('alt')).map(i=>i.src.slice(-60)); const broken=imgs.filter(i=>i.complete&&i.naturalWidth===0&&i.src).map(i=>i.src.slice(-70));
 const nolabel=q('input,select,textarea').filter(i=>i.type!=='hidden'&&!i.labels?.length&&!i.getAttribute('aria-label')&&!i.getAttribute('aria-labelledby')).map(i=>(i.name||i.type||i.tagName)+':'+(i.placeholder||'').slice(0,30));
 const iconBtn=q('a,button').filter(b=>!b.innerText.trim()&&!b.getAttribute('aria-label')&&!b.title&&!b.querySelector('img[alt]:not([alt=""])')).length;
 const ld=q('script[type="application/ld+json"]').map(s=>{try{const d=JSON.parse(s.textContent);const g=d['@graph']||[d];return g.map(x=>x['@type']).flat().join('+')}catch(e){return 'BROKEN'}});
 const fixed=q('body *').filter(e=>{const s=getComputedStyle(e);return (s.position==='fixed'||s.position==='sticky')&&e.getBoundingClientRect().height>0}).map(e=>{const r=e.getBoundingClientRect();return `${e.tagName}.${String(e.className).split(' ')[0]} ${Math.round(r.width)}x${Math.round(r.height)}@${Math.round(r.top)}`}).slice(0,10);
 const hs=q('h1,h2,h3').map(h=>h.tagName+': '+h.innerText.replace(/\s+/g,' ').trim().slice(0,70));
 const links=q('a[href]').map(a=>a.getAttribute('href'));
 const text=document.body.innerText;
 return {url:location.href,title:document.title,lang:document.documentElement.lang,
  desc:q('meta[name=description]').map(m=>m.content),canon:q('link[rel=canonical]').map(l=>l.href),robots:q('meta[name=robots]').map(m=>m.content),
  hreflang:q('link[hreflang]').map(l=>l.hreflang+'>'+l.href),ogurl:q('meta[property="og:url"]').map(m=>m.content),
  h1:q('h1').map(h=>h.innerText.replace(/\s+/g,' ').trim().slice(0,90)),heads:hs.slice(0,40),ld,scrollH:document.documentElement.scrollHeight,
  overflow:[...new Set(overflow)].slice(0,8),overflowCount:overflow.length,docW:document.documentElement.scrollWidth,vw,
  smallTargets:small.length,smallEx:small.slice(0,8),tinyText:[...tiny].slice(0,6),tinyCount:tiny.size,imgs:imgs.length,noalt,broken,nolabel,iconBtn,fixed,
  words:text.split(/\s+/).length,links:links.length,prodLinks:links.filter(h=>h.startsWith('https://www.searchsarkarinaukri.com')).length,
  emptyHref:links.filter(h=>h===''||h==='#').length,
  has404:/404|not found|सापडले नाही/i.test(document.title+' '+(q('h1')[0]?.innerText||'')),
  year2026:(text.match(/2026|२०२६/g)||[]).length,year2027:(text.match(/2027|२०२७/g)||[]).length,
  claims:(text.match(/#\s?1|#१|नंबर १|No\.? ?1|trusted/gi)||[]).slice(0,5),
  loremOrTodo:(text.match(/lorem|todo|coming soon|undefined|NaN|null\b/gi)||[]).slice(0,5)};
})()
