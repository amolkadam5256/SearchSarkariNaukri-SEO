# Indexing Audit — 23 Dec 2026

Site: https://www.searchsarkarinaukri.com/
Data: Google Search Console Page indexing exports downloaded 24 Dec 2026 (data to 21 Dec), plus a live crawl on 24 Dec 2026 of all 1,107 sitemap URLs and the internal pages they link to.

**Status: nothing on the live site has been changed.** This repository holds SEO documents, not the website source code. The developer must apply the fixes.

## Summary

1. **"Indexed, though blocked by robots.txt" affects 1 URL:** `/jobs?search=Forest`. The page already sends `noindex`, but robots.txt stops Google from opening it, so Google never sees the tag. Fix: use the corrected [`robots.txt`](robots.txt).
2. **The same mistake affects more pages.** Search Console lists 210 URLs as blocked, and the site itself links to **663 blocked URLs**. 645 of them are blog tag and category links.
3. **The sitemap is healthy.** All 1,107 URLs return 200, are indexable and have a correct self-canonical.
4. **Indexed pages fell from 382 (5 Oct) to 254 (17 Nov), then recovered to 324 (19 Dec).** Not-indexed pages rose from 2,360 to 4,230. Most of that is `noindex` (2,564), which looks deliberate for news pages but needs confirming with a URL export.

## What Search Console reports

| Reason | Pages | Is it a problem? | Finding |
| --- | ---: | --- | --- |
| Excluded by 'noindex' tag | 2,564 | Probably intended (news, thin districts and states). Confirm with export | IDX-08 |
| Discovered – currently not indexed | 691 | Yes: weak internal links and low-value pages. Validation passed | IDX-07 |
| Blocked by robots.txt | 210 | Yes | IDX-01, IDX-02 |
| Crawled – currently not indexed | 206 | Yes: thin or duplicate content | IDX-07 |
| Not found (404) | 202 | Only if the page moved or is still linked | IDX-09 |
| Duplicate, Google chose different canonical | 148 | Yes: duplicate jobs, PDFs, pagination | IDX-04, IDX-05, IDX-07 |
| Duplicate without user-selected canonical | 126 | Yes: likely repeated PDFs and `/index.html` | IDX-04, IDX-06 |
| Page with redirect | 41 | Normal, unless linked internally or in a sitemap | IDX-10 |
| Alternative page with proper canonical | 30 | No action. This is correct | — |
| Soft 404 | 10 | Need URL export | IDX-09 |
| Redirect error | 2 | Need URL export | IDX-10 |
| Indexed, though blocked by robots.txt | 1 | Yes | IDX-01 |

The exports give only totals for every reason except the last. Links between a finding and a Search Console total are therefore **likely causes, not proven ones**, until the per-reason URL lists are exported.

## Findings

| ID | Priority | Finding | Evidence |
| --- | --- | --- | --- |
| IDX-01 | **High** | robots.txt hides `noindex` and canonical tags from Google | 9 of 9 noindexed pages tested are blocked: search, login, register, dashboard and others |
| IDX-02 | **High** | Blog tags and categories link to blocked URLs | 610 `/blogs?search=` and 35 `/blogs?category=` URLs. They return a copy of `/blogs`, marked indexable |
| IDX-03 | **High** | Job category URLs point their canonical at noindexed pages | `?category=ssc`, `upsc`, `mpsc` → `/department/…`, all `noindex` |
| IDX-04 | **High** | The same PDF is uploaded again for each job record | 408 of 415 linked files share a name with another copy (45 groups). 12 files from 4 groups compared: identical within each group |
| IDX-05 | Medium | Blog pagination does not work for Google | `/blogs?page=2` returns the same 50 posts as page 1, with canonical `/blogs`. 57 blog posts have no internal link |
| IDX-06 | Medium | `/index.html` is a second homepage | Returns 200 with an empty canonical tag |
| IDX-07 | Medium | Weak, thin and duplicate pages in the sitemap | 220 URLs have no internal link found; 133 job pages have under 250 words; 7 duplicate-title groups (15 URLs) |
| IDX-08 | Medium | Noindexed pages still get prominent links | 104 noindexed pages are linked, including `/department/ssc` and `/department/upsc` |
| IDX-09 | Medium | 404 and soft 404 URLs need sorting | 202 + 10 in Search Console. Unknown URLs correctly return a real 404 |
| IDX-10 | Low | Internal links to redirects, and redirect chains | 6 redirecting link targets; `http://` non-www takes 2 hops |
| IDX-11 | Low | Old search box schema | `SearchAction` exposes `/jobs?search=…`. Google retired this feature in Nov 2024 |
| IDX-12 | Low | Sitemap `lastmod` missing | static 21/43, cross-filter 0/86, districts 1/20 have it |

AUD-005 (tracking URLs returning 404) from the 14 Dec audit **is now fixed** on the 6 URLs retested: `utm_source`, `fbclid` and `gclid` URLs return 200 with a clean canonical.

## Files

| File | Use |
| --- | --- |
| [01_DEVELOPER_FIX_INSTRUCTIONS.md](01_DEVELOPER_FIX_INSTRUCTIONS.md) | Steps and code for each finding |
| [robots.txt](robots.txt) | Corrected file, ready to deploy |
| [check_indexing.py](check_indexing.py) | Read-only acceptance test. Run before and after release |
| [02_SEO_GEO_AEO_RULES.md](02_SEO_GEO_AEO_RULES.md) | Rules for every future page and release |
| [FIX_TRACKER.csv](FIX_TRACKER.csv) | Progress tracker |
| [SHARE_MESSAGE_FOR_DEVELOPER.md](SHARE_MESSAGE_FOR_DEVELOPER.md) | Email and WhatsApp messages |
| [evidence/](evidence/) | URL lists and test output |

## Limits of this audit

- No website source code, server or Search Console login was available. Code examples are untested against the real code.
- "No internal link" means none was found in the server HTML of the 1,107 sitemap pages. Links added by JavaScript or on other pages were not counted.
- Off-page SEO, Core Web Vitals and AI citations were not measured.
