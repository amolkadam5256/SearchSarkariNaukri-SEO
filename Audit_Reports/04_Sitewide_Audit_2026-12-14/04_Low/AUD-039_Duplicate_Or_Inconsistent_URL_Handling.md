# AUD-039 — Duplicate or inconsistent URL handling

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Low** |
| Category | Technical SEO |
| Owner | Developer |
| Dependency | Developer |
| Plan phase | Ongoing |

## 1. Problem (plain words)

/index.html answers 200 with the raw un-rendered app shell (canonical tag without href); /ABOUT answers 404 (no case normalisation); http://searchsarkarinaukri.com takes 2 redirects; /exams is listed in two sitemaps.

## 2. Where / how many

/index.html, uppercase paths, http apex, sitemaps.

## 3. Evidence from the audit

Crawl probes 14 Dec (reproduced).

## 4. Root cause

nginx serves the static index.html directly; redirect rules chained.

## 5. How to fix — step by step

1. nginx: `location = /index.html { return 301 https://www.searchsarkarinaukri.com/; }`.
2. One-hop redirect: http://searchsarkarinaukri.com/* → https://www.searchsarkarinaukri.com/* directly (not via https apex).
3. Optional: 301 paths with uppercase letters to lowercase (only for static routes; job slugs are already lowercase).
4. List /exams in only one sitemap (keep it in sitemap-exams.xml, remove from sitemap-static.xml or vice versa).
5. Make sure the empty `<link rel="canonical">` in the static shell is removed.

## 6. Example (adapt to the real code — not tested against the live source)

```nginx
server { listen 80; server_name searchsarkarinaukri.com www.searchsarkarinaukri.com;
  return 301 https://www.searchsarkarinaukri.com$request_uri; }
server { listen 443 ssl; server_name searchsarkarinaukri.com;
  return 301 https://www.searchsarkarinaukri.com$request_uri; }
location = /index.html { return 301 https://www.searchsarkarinaukri.com/; }
```

## 7. Acceptance tests (Pass 2 recheck)

- [ ] `curl -I http://searchsarkarinaukri.com/` → one 301 to https://www. .
- [ ] /index.html → 301 to /.
- [ ] /exams in one sitemap only.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/13_probes/probe_results.csv`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
