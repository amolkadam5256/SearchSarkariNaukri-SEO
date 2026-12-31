import re, json, urllib.request, urllib.error, ssl
B="https://www.searchsarkarinaukri.com"
UA="Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**k): return None
op=urllib.request.build_opener(NR)
def get(p):
    r=urllib.request.Request(B+p,headers={"User-Agent":UA})
    try:
        x=op.open(r,timeout=30); return x.status, x.headers.get("Location"), x.read().decode("utf-8","ignore")
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Location"), e.read().decode("utf-8","ignore") if e.code<500 else ""
def info(h):
    lang=re.search(r'<html[^>]*lang="([^"]+)"',h); rob=re.search(r'<meta[^>]+name="robots"[^>]+content="([^"]+)"',h)
    can=re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"',h)
    t=re.search(r'<title[^>]*>(.*?)</title>',h,re.S); h1=len(re.findall(r'<h1[\s>]',h))
    words=len(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style)[\s\S]*?</\1>','',h)).split())
    hl=re.findall(r'hreflang="([^"]+)"',h)
    return dict(lang=lang and lang.group(1), robots=rob and rob.group(1), canon=can and can.group(1).replace(B,''), h1=h1, words=words, hreflang=hl, title=(t.group(1).strip()[:90] if t else None))
def ld(h):
    out=[]
    for m in re.findall(r'<script[^>]+application/ld\+json[^>]*>([\s\S]*?)</script>',h):
        try: d=json.loads(m)
        except Exception: out.append("BROKEN"); continue
        items=d.get("@graph",[d]) if isinstance(d,dict) else d
        for i in items if isinstance(items,list) else [items]:
            if isinstance(i,dict): out.append(i)
    return out
print("== new/extended pages")
for p in ["/maharashtra-sarkari-nokari","/why-searchsarkarinaukri","/exams/talathi","/department/zilla-parishad","/department/maharashtra-police","/department/mpsc","/12th-pass-government-jobs","/eligibility-checker","/jobs-in-maharashtra"]:
    s,l,h=get(p); print(p,s,l or "",info(h) if s==200 else "")
print("== sitemaps contain")
s,_,sx=get("/sitemap.xml"); maps=re.findall(r'<loc>([^<]+)</loc>',sx); allurls=[]
for m in maps:
    s,_,x=get(m.replace(B,'')); allurls+=re.findall(r'<loc>([^<]+)</loc>',x)
print("total sitemap urls",len(allurls))
for p in ["/department/mpsc","/department/zilla-parishad","/exams/talathi","/maharashtra-sarkari-nokari","/why-searchsarkarinaukri","/department/maharashtra-police"]:
    print(p, any(u.rstrip('/')==B+p for u in allurls))
print("== redirects")
for p in ["/index.html","/blog?page=2","/blog/page/2","/blog/page/99"]:
    s,l,h=get(p); print(p,s,l or "", info(h)['canon'] if s==200 else "")
jobs=[u for u in allurls if re.search(r'--\d+$',u)]
print("job urls in sitemap",len(jobs))
def job(idn):
    for u in jobs:
        if u.endswith("--%s"%idn): return u.replace(B,'')
print("== job pages")
for idn in [11115,11116,11105,9748,10754]:
    p=job(idn); 
    if not p: print(idn,"not in sitemap"); continue
    s,l,h=get(p); i=info(h); jp=[x for x in ld(h) if x!="BROKEN" and x.get("@type")=="JobPosting"]
    miss=[]
    if jp:
        j=jp[0]; miss=[k for k in ["title","description","datePosted","validThrough","hiringOrganization","jobLocation"] if not j.get(k)]
        print(idn,s,i['lang'],i['robots'],"JP title:",str(j.get('title'))[:60],"missing:",miss,"broken:", "BROKEN" in ld(h))
    else: print(idn,s,i['lang'],"NO JobPosting", "| title:",i['title'])
print("== SearchAction / dept entity / home")
s,l,h=get("/"); i=info(h); print("home",s,i)
print("SearchAction on home:", "SearchAction" in h)
print("1,539 still on home:", "1,539" in h or "1539" in h, "| 1,840:", "1,840" in h or "1840" in h)
s,l,h=get("/department/maharashtra-police")
for x in ld(h):
    if x!="BROKEN" and "department" in str(x.get("@id","")): print("dept entity",x.get("@type"),x.get("@id"),x.get("sameAs"))
print("broken LD on police hub:", "BROKEN" in ld(h))
s,l,h=get("/llms.txt"); print("llms.txt",s,len(h.splitlines()),"lines")
