# AUD-005 — Any URL with a tracking parameter answers HTTP 404 'Page Not Found' (noindex)

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **High** |
| Category | Technical SEO / URL handling |
| Owner | Developer |
| Dependency | Developer (prerender route matching) |
| Plan phase | Week 1–2 |

## 1. Problem (plain words)

Any URL with utm_*, fbclid, gclid or ref returns HTTP 404 with a noindex 'Page Not Found' page. Visitors from ChatGPT citations, Facebook shares, Google Ads and every UTM campaign hit a 404 first. 14 internal blog links also carry ?utm_source=chatgpt.com.

## 2. Where / how many

All routes tested: /?utm_source=chatgpt.com, /exams?utm_source=chatgpt.com, /jobs?utm_source=google, /exams?fbclid=…, /exams?gclid=…, /exams?ref=…, blog URLs with ?utm_source.

## 3. Evidence from the audit

curl 14 Dec: status 404, title 'Page Not Found | SearchSarkariNaukri', robots 'noindex, follow'. Reproduced in the second check (/?utm_source=chatgpt.com, /exams?gclid=audit2, /jobs?fbclid=audit2).

## 4. Root cause

The Express prerender (`/__prerender`) treats unknown query parameters as an unknown route and falls into the 404 branch.

## 5. How to fix — step by step

1. In the prerender, before route matching, strip a known list of tracking parameters: `utm_*`, `fbclid`, `gclid`, `gbraid`, `wbraid`, `msclkid`, `ref`, `ref_src`, `mc_cid`, `mc_eid`, `_ga`, `igshid`, `srsltid`.
2. Match the route on the cleaned URL. If the path exists → 200 with the normal page.
3. Canonical tag must always be the clean URL without tracking parameters.
4. Keep 404 only for unknown PATHS (and genuinely invalid ids), not for unknown query parameters. For other unknown non-tracking params, also render 200 with the clean canonical (do not 404).
5. Do not redirect tracking URLs (analytics needs the parameters on the landing page) — just render 200.
6. Remove `?utm_source=chatgpt.com` from the 14 internal links in the blog post (and run a DB search for `utm_` in blog/news content: `SELECT id FROM blogs WHERE content LIKE '%utm_%'`).
7. Also make sure the React app does not show the 404 component first for these URLs.

## 6. Example (adapt to the real code — not tested against the live source)

```js
const TRACKING = /^(utm_[a-z_]+|fbclid|gclid|gbraid|wbraid|msclkid|ref|ref_src|mc_cid|mc_eid|_ga|igshid|srsltid)$/i;
function cleanUrl(originalUrl) {
  const u = new URL(originalUrl, 'https://www.searchsarkarinaukri.com');
  [...u.searchParams.keys()].forEach(k => { if (TRACKING.test(k)) u.searchParams.delete(k); });
  return u.pathname + (u.searchParams.toString() ? '?' + u.searchParams : '');
}
// in /__prerender: const routeUrl = cleanUrl(req.query.url || req.originalUrl);
// match routes with routeUrl; canonical = 'https://www.searchsarkarinaukri.com' + new URL(routeUrl,'http://x').pathname
```

## 7. Acceptance tests (Pass 2 recheck)

- [ ] `curl -s -o /dev/null -w '%{http_code}' 'https://www.searchsarkarinaukri.com/?utm_source=chatgpt.com'` → 200.
- [ ] Same for /exams?gclid=test, /jobs?fbclid=test, a blog URL with ?utm_source=x → 200, real title, canonical = clean URL, robots index.
- [ ] /this-page-does-not-exist?utm_source=x → still 404.
- [ ] 0 internal links containing `utm_` in the crawl.

## 8. Do not

- Do not 301 tracking URLs to the clean URL (breaks campaign attribution).
- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/13_probes/utm-exams-desktop.png; evidence/13_probes/fbclid-home-desktop.png; evidence/13_probes/tracking_param_check.txt; evidence/05_rules/rules.json LINK-INTERNAL-BROKEN`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
