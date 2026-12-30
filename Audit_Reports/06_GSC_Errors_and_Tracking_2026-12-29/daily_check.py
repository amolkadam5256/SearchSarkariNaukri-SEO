#!/usr/bin/env python3
"""Daily live-site SEO check for searchsarkarinaukri.com. Read-only; standard library only.

  python3 daily_check.py            check every sitemap URL + watchlist, write agents/02_Reports_GSC_GA4/daily/YYYY-MM-DD.md
  python3 daily_check.py --sample 50   check only 50 URLs per sitemap (quick test)

Writes:  agents/02_Reports_GSC_GA4/daily/<date>.md and appends one row to agents/02_Reports_GSC_GA4/DAILY_REPORT_LOG.csv
It does not change the website. Search Console / GA4 columns stay blank until those are connected.
"""
import csv, datetime, os, re, sys, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

B = "https://www.searchsarkarinaukri.com"
UA = "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
HERE = os.path.dirname(os.path.abspath(__file__))
# Reports are filed in agents/02_Reports_GSC_GA4 (project rule: agents/README.md)
REPORTS = os.path.join(HERE, "..", "..", "agents", "02_Reports_GSC_GA4")

# URL -> what it should do. Update when a fix ships.
WATCH = {
    "/": "index",
    "/department/maharashtra-police": "index",          # GSC-01
    "/districts/nashik": "index",
    "/jobs/bombay-high-court-bhc-2026-recruitment-drive-2-gardener-helper-vacancies-announced--4268": "not-redirect-to-other-job",  # GSC-02
    "/jobs/4615": "gone",
    "/admit-cards/8": "gone",
}

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): return None
OPENER = urllib.request.build_opener(NoRedirect)

def get(url):
    if url.startswith("/"): url = B + url
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        r = OPENER.open(req, timeout=30)
    except urllib.error.HTTPError as e:
        r = e
    except Exception as e:
        return 0, {}, str(e)
    return r.getcode(), {k.lower(): v for k, v in r.headers.items()}, r.read().decode("utf8", "replace")

def page_facts(url):
    code, h, body = get(url)
    m = lambda rx: (re.search(rx, body, re.I | re.S) or [None, ""])[1]
    robots = m(r'<meta[^>]+name="robots"[^>]+content="([^"]*)"')
    canon = m(r'<link[^>]+rel="canonical"[^>]+href="([^"]*)"')
    title = re.sub(r"\s+", " ", m(r"<title[^>]*>(.*?)</title>")).strip()
    text = re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", "", body, flags=re.S | re.I))
    return {"url": url, "code": code, "location": h.get("location", ""), "noindex": "noindex" in robots.lower(),
            "canonical": canon, "title": title, "words": len(text.split()),
            "jobposting": '"JobPosting"' in body}

def sitemap_urls(sample):
    _, _, idx = get("/sitemap.xml")
    out = {}
    for sm in re.findall(r"<loc>([^<]+)</loc>", idx):
        code, _, body = get(sm)
        locs = re.findall(r"<loc>([^<]+)</loc>", body)
        out[sm.rsplit("/", 1)[-1]] = (code, locs[:sample] if sample else locs)
    return out

def main():
    sample = int(sys.argv[sys.argv.index("--sample") + 1]) if "--sample" in sys.argv else 0
    today = datetime.date.today().isoformat()
    base = {p: get(p)[0] for p in ("/", "/robots.txt", "/sitemap.xml")}
    sms = sitemap_urls(sample)
    urls = [(name, u) for name, (_, locs) in sms.items() for u in locs if name != "sitemap-images.xml"]
    with ThreadPoolExecutor(8) as ex:
        facts = list(ex.map(lambda nu: (nu[0], page_facts(nu[1])), urls))

    problems = []
    for name, f in facts:
        u = f["url"].replace(B, "")
        if f["code"] != 200: problems.append(f"{name}: {u} returns {f['code']} {f['location']}")
        elif f["noindex"]: problems.append(f"{name}: {u} is noindex but listed in sitemap")
        elif f["canonical"] and f["canonical"].rstrip("/") != f["url"].rstrip("/"):
            problems.append(f"{name}: {u} canonical points to {f['canonical']}")
        elif not f["title"]: problems.append(f"{name}: {u} has no <title>")
        elif name == "sitemap-jobs.xml" and not f["jobposting"]: problems.append(f"{name}: {u} has no JobPosting schema")
    titles = {}
    for _, f in facts:
        if f["code"] == 200 and f["title"]:
            us = titles.setdefault(f["title"], [])
            if f["url"].replace(B, "") not in us: us.append(f["url"].replace(B, ""))
    dups = {t: us for t, us in titles.items() if len(us) > 1}
    generic = [f["url"].replace(B, "") for n, f in facts if n == "sitemap-jobs.xml"
               and re.search(r"/jobs/(job|government-job)?-*\d+$|/jobs/((?:[a-z0-9]+-){1,6}?)\2", f["url"])]
    thin = [f["url"].replace(B, "") for n, f in facts if n == "sitemap-jobs.xml" and f["code"] == 200 and f["words"] < 250]

    watch_rows = []
    for p, want in WATCH.items():
        f = page_facts(p)
        if want == "index": ok = f["code"] == 200 and not f["noindex"]
        elif want == "gone": ok = f["code"] in (404, 410)
        else:  # must not 301 to a job with a different slug
            ok = not (f["code"] in (301, 308) and "/jobs/" in f["location"])
        state = f"{f['code']}" + (" noindex" if f["noindex"] else "") + (f" -> {f['location'].replace(B, '')}" if f["location"] else "")
        watch_rows.append((p, want, state, "OK" if ok else "FAIL"))
    watch_fail = sum(r[3] == "FAIL" for r in watch_rows)

    ok_count = sum(1 for _, f in facts if f["code"] == 200 and not f["noindex"])
    lines = [f"# SSN daily live check — {today}", "",
             "Read-only check as Googlebot. Search Console / GA4 data is not included (not connected).", "",
             "## Summary", "",
             f"- Homepage {base['/']}, robots.txt {base['/robots.txt']}, sitemap index {base['/sitemap.xml']}",
             f"- Sitemap URLs checked: **{len(facts)}**, OK (200 + indexable): **{ok_count}**, problems: **{len(problems)}**",
             f"- Watchlist failures: **{watch_fail}** of {len(watch_rows)}",
             f"- Duplicate titles: **{len(dups)}** groups · generic/repeated job slugs: **{len(generic)}** · job pages under 250 words: **{len(thin)}**", "",
             "## Sitemaps", "", "| Sitemap | HTTP | URLs |", "| --- | --- | ---: |"]
    lines += [f"| {n} | {c} | {len(l)} |" for n, (c, l) in sms.items()]
    lines += ["", "## Watchlist (known GSC issues)", "", "| URL | Expected | Live | Result |", "| --- | --- | --- | --- |"]
    lines += [f"| `{p}` | {w} | {s} | {r} |" for p, w, s, r in watch_rows]
    lines += ["", f"## Problems in sitemap URLs ({len(problems)})", ""] + [f"- {p}" for p in problems[:200]]
    lines += ["", f"## Duplicate titles ({len(dups)})", ""] + [f"- {t}: {', '.join(us[:4])}" for t, us in list(dups.items())[:30]]
    lines += ["", f"## Generic / repeated job slugs ({len(generic)})", ""] + [f"- {u}" for u in generic[:30]]
    lines += ["", f"## Thin job pages under 250 words ({len(thin)})", ""] + [f"- {u}" for u in thin[:30]]
    os.makedirs(os.path.join(REPORTS, "daily"), exist_ok=True)
    rp = os.path.join(REPORTS, "daily", f"{today}{'-sample' if sample else ''}.md")
    open(rp, "w", encoding="utf-8").write("\n".join(lines) + "\n")

    if not sample:
        log = os.path.join(REPORTS, "DAILY_REPORT_LOG.csv")
        with open(log, "a", newline="", encoding="utf-8") as fh:
            csv.writer(fh).writerow([today, "", "", "", "", "", "", "", "", "", f"{ok_count}/{len(facts)}",
                                     f"{len(problems)} sitemap problems; {watch_fail} watchlist fails",
                                     f"dup titles {len(dups)}; generic slugs {len(generic)}; thin jobs {len(thin)}; report agents/02_Reports_GSC_GA4/daily/{today}.md"])
    print(f"report: {rp}\nsitemap URLs {len(facts)}, ok {ok_count}, problems {len(problems)}, watchlist fails {watch_fail}, "
          f"dup titles {len(dups)}, generic slugs {len(generic)}, thin {len(thin)}")

if __name__ == "__main__":
    main()
