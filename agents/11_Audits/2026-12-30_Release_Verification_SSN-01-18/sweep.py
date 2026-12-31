import re, json, urllib.request, urllib.error, concurrent.futures as cf, collections
B="https://www.searchsarkarinaukri.com"; UA="Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**k): return None
op=urllib.request.build_opener(NR)
def get(u):
    if u.startswith("/"): u=B+u
    try:
        x=op.open(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=40); return x.status,x.headers.get("Location"),x.read().decode("utf-8","ignore")
    except urllib.error.HTTPError as e: return e.code,e.headers.get("Location"),""
    except Exception as e: return "ERR",None,str(e)
_,_,sx=get("/sitemap.xml"); urls=[]
for m in re.findall(r'<loc>([^<]+)</loc>',sx): urls+=re.findall(r'<loc>([^<]+)</loc>',get(m)[2])
jobs=[u for u in urls if re.search(r'--\d+$',u)]
def chk(u):
    s,l,h=get(u)
    lds=re.findall(r'<script[^>]+application/ld\+json[^>]*>([\s\S]*?)</script>',h); broken=0; jp=False
    for m in lds:
        try: d=json.loads(m)
        except Exception: broken+=1; continue
        if '"JobPosting"' in json.dumps(d): jp=True
    lang=(re.search(r'<html[^>]*lang="([^"]+)"',h) or [None,None])[1]
    rob=(re.search(r'name="robots"[^>]+content="([^"]+)"',h) or [None,""])[1]
    can=(re.search(r'rel="canonical"[^>]+href="([^"]+)"',h) or [None,""])[1]
    return u,s,jp,broken,lang,rob,can
with cf.ThreadPoolExecutor(6) as ex: R=list(ex.map(chk,jobs))
print("jobs",len(R),"status",collections.Counter(r[1] for r in R))
nojp=[r[0].rsplit('--',1)[1] for r in R if r[1]==200 and not r[2]]
print("without JobPosting",len(nojp),sorted(nojp,key=int))
print("broken LD",sum(1 for r in R if r[3]),"noindex",sum(1 for r in R if 'noindex' in r[5]),"canon!=self",sum(1 for r in R if r[6].rstrip('/')!=r[0].rstrip('/')))
print("lang",collections.Counter(r[4] for r in R))
print("== duplicates")
for n,o in [(10383,10077),(10411,10410),(10570,10502),(10574,8751),(10586,8756),(10618,10443),(10678,9883),(10839,9117),(10937,10833),(10993,10841),(10997,10617),(11029,10742),(11111,10828)]:
    s,l,_=get("/jobs/x--%d"%n); print(n,s,l, "OK" if l and l.endswith("--%d"%o) else "CHECK")
print("== blogs")
for p in ["/blogs","/blogs?page=2","/blogs?page=10","/blogs?page=99"]:
    s,l,h=get(p); c=(re.search(r'rel="canonical"[^>]+href="([^"]+)"',h) or [None,""])[1]; t=(re.search(r'<title[^>]*>(.*?)</title>',h) or [None,""])[1]
    print(p,s,c,t[:70])
