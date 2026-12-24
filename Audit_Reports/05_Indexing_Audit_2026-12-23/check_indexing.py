#!/usr/bin/env python3
"""Acceptance check for the 23 Dec 2026 indexing audit. Read-only; standard library only.

  python3 check_indexing.py                      test the live site
  python3 check_indexing.py --robots robots.txt  test the live pages against a local robots.txt
"""
import re, sys, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

B = "https://www.searchsarkarinaukri.com"
UA = "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): return None
POST = "/blogs/mpsc-group-c-recruitment-2026-16-717-vacancies-eligibility-age-limit-exam-date-apply-online"  # a post whose tags link to ?search=
OPENER = urllib.request.build_opener(NoRedirect)

def get(path):
    req = urllib.request.Request(B + path, headers={"User-Agent": UA})
    try: r = OPENER.open(req, timeout=30)
    except urllib.error.HTTPError as e: r = e
    return r.getcode(), {k.lower(): v for k, v in r.headers.items()}, r.read().decode("utf8", "replace")

def allowed(robots, path):
    """Google's rule: the longest matching pattern wins; Allow wins a tie. Reads the '*' group."""
    best, active, in_rules = (-1, True), False, False
    for line in robots.splitlines():
        key, _, val = line.split("#")[0].partition(":")
        key, val = key.strip().lower(), val.strip()
        if key == "user-agent":
            active = (active and not in_rules) or val == "*"
            in_rules = False
        elif key in ("allow", "disallow"):
            in_rules = True
            if active and val:
                rx = re.escape(val).replace(r"\*", ".*")
                if rx.endswith(r"\$"): rx = rx[:-2] + "$"
                if re.match(rx, path): best = max(best, (len(val), key == "allow"))
    return best[1]

def signals(path):
    code, head, body = get(path)
    tags = re.findall(r"<(?:meta|link)\b[^>]*>", body, re.I)
    robots = " ".join(t for t in tags if re.search(r'name=["\']robots', t, re.I)) + head.get("x-robots-tag", "")
    canon = next((m[1] for t in tags if re.search(r'rel=["\']canonical', t, re.I)
                  and (m := re.search(r'href=["\']([^"\']*)', t))), "")
    return code, head, body, "noindex" in robots.lower(), canon

def main():
    robots = open(sys.argv[2]).read() if sys.argv[1:2] == ["--robots"] else get("/robots.txt")[2]
    paths = ["/jobs?search=Forest", "/blogs?search=UPSC", "/login", "/register", "/dashboard", "/saved-jobs",
             "/my-saved-jobs", "/profile-setup", "/preferences", "/reminders", "/jobs?category=ssc", "/jobs?category=upsc",
             "/jobs?category=mpsc", "/index.html", "/blogs", "/blogs?page=2", "/", "/jobs?utm_source=x", "/not-a-page-xyz", POST]
    with ThreadPoolExecutor(6) as ex: S = dict(zip(paths, ex.map(signals, paths)))
    res = []
    def ok(i, name, cond): res.append(bool(cond)); print("PASS" if cond else "FAIL", i, name)

    for p in paths[:1] + paths[2:10]:
        ok("IDX-01", f"{p}: noindex and crawlable, so Google can read it", S[p][3] and allowed(robots, p))
    for p in ("/jobs?utm_source=x", "/jobs?category=police", "/jobs", "/api/v1/og/x.png"):
        ok("IDX-01", f"{p}: crawlable", allowed(robots, p))
    for p in ("/admin/users", "/api/v1/jobs"):
        ok("IDX-01", f"{p}: still blocked", not allowed(robots, p))
    ok("IDX-02", "/blogs?search=: noindex and crawlable", S["/blogs?search=UPSC"][3] and allowed(robots, "/blogs?search=UPSC"))
    ok("IDX-02", "blog post: loads, and has no internal ?search= links", S[POST][0] == 200 and not re.search(r'href="[^"]*\?search=', S[POST][2]))
    for p in ("/jobs?category=ssc", "/jobs?category=upsc", "/jobs?category=mpsc"):
        target = S[p][4].replace(B, "") or "/"
        ok("IDX-03", f"{p}: canonical {target} is indexable", not signals(target)[3])
    links = lambda b: set(re.findall(r'href="(?:%s)?(/blogs/[^"?#]+)' % re.escape(B), b))
    ok("IDX-05", "/blogs?page=2: lists different posts from page 1", links(S["/blogs?page=2"][2]) - links(S["/blogs"][2]))
    ok("IDX-05", "/blogs?page=2: canonical is itself", S["/blogs?page=2"][4] == B + "/blogs?page=2")
    c, h = S["/index.html"][:2]
    ok("IDX-06", "/index.html: 301 to /", c == 301 and h.get("location") in ("/", B + "/"))
    ok("IDX-11", "home: old SearchAction schema removed", "SearchAction" not in S["/"][2])
    ok("KEEP", "/jobs?utm_source=x: 200, canonical /jobs", S["/jobs?utm_source=x"][0] == 200 and S["/jobs?utm_source=x"][4] == B + "/jobs")
    ok("KEEP", "/not-a-page-xyz: real 404", S["/not-a-page-xyz"][0] == 404)
    print(f"\n{sum(res)}/{len(res)} passed")
    return 0 if all(res) else 1

if __name__ == "__main__": sys.exit(main())
