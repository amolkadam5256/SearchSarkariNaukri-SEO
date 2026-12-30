# GSC page errors, team audit review and tracking setup (29 Dec 2026)

Site: https://www.searchsarkarinaukri.com/
Inputs:
- Search Console "Why pages aren't indexed" screenshots (crawled 12 Nov to 27 Dec 2026).
- Team audit "SSN full audit verdict: PARTIALLY READY" (28 Dec).
- *SEO Gap Analysis & Roadmap* PDF (29 Dec).
- Live checks run on 29 Dec 2026 as Googlebot.

**Status: nothing on the live site has been changed.** The developer must apply the fixes. This folder continues [audit 05](../05_Indexing_Audit_2026-12-23/00_MASTER_INDEX.md). Its robots.txt, canonical and pagination fixes still stand and are not repeated here.

**Live GSC + GA4 numbers (30 Dec): [05_GSC_GA4_Live_Data_2026-12-30.md](05_GSC_GA4_Live_Data_2026-12-30.md)**: 331 indexed, 4,290 not indexed; the 18 Dec spike was branded search; GA4 has 0 key events.

## 1. Search Console example URLs: live result today

| URL (from GSC) | GSC said | Live 29 Dec | Verdict |
| --- | --- | --- | --- |
| `/department/maharashtra-police` | noindex | 200, **noindex**, not in any sitemap | **Bug.** This is the "Police Bharti" hub the roadmap names as a priority. It has a FAQ, an ItemList and 251 words. See GSC-01 |
| `/jobs/bombay-high-court-bhc-2026-recruitment-drive-2-gardener-helper-vacancies-announced--4268` | 404 (Nov) | **301 → `/jobs/dfccil-dfccil-2026--4268`**, a different job (DFCCIL, 4 posts) | **Bug.** Job ID 4268 was reused, or its record was overwritten. The old Bombay HC URL now redirects to unrelated content. See GSC-02 |
| `/districts/nashik` | noindex (26–27 Dec) | 200, **index** | Changed since the crawl. Click *Validate fix* in GSC |
| `/jobs/nhm-sindhudurg-nhm-sindhudurg-2026--10840` | noindex | 200, **index** | Same as Nashik: validate. The slug repeats words; see GSC-04 |
| `/jobs/508-army-base-workshop-…--10693` | noindex | 200, noindex, page says "closed" | Expected: closed jobs are noindexed. See GSC-03 |
| `/jobs-in-rajasthan` | noindex | 200, noindex | Expected if non-Maharashtra state hubs are deliberately thin. Confirm with the client |
| `/jobs/4615`, `/admit-cards/8`, `/jobs/job--3477` | 404 | **410 Gone** + noindex | Correct. Old ID-only and broken-slug URLs. No action, they will drop out |
| `/blogs/title-why-does-preparing-…` | 404 | 404 | Correct: a bad slug ("title-" prefix). Check that no page still links to it |

Active job pages sampled from `sitemap-jobs.xml` (5 of 5): `index`, `JobPosting` schema present. **Good.**

## 2. Fixes (SEO and UI only)

**Work through them one by one: [04_Fix_Plan_One_By_One/00_INDEX.md](04_Fix_Plan_One_By_One/00_INDEX.md)** (12 files, in fix order, rechecked live 30 Dec). New on 30 Dec: **GSC-07** (200 new job pages have no JobPosting schema, Critical) and **GSC-08** (9 duplicate job groups).

| ID | Priority | Issue | Fix | How to verify |
| --- | --- | --- | --- | --- |
| GSC-01 | **High** | Department hubs with real content are `noindex` and missing from `sitemap-departments.xml` (8 URLs; no police URL) | Change the hub rule: index a department page when it has ≥3 active jobs or a written intro and FAQ. Start with Maharashtra Police, MPSC, ZP and Talathi. Add the indexed hubs to `sitemap-departments.xml`. Then *Request indexing* in GSC | `curl -A Googlebot …/department/maharashtra-police` shows `index`; the URL is in the sitemap |
| GSC-02 | **High** | Job IDs are reused, or titles are overwritten, so old URLs 301 to a different job | Never reuse a job ID. When a job is removed, return **410** for its URLs, or 301 to the closest department hub, never to another job. On a slug change, 301 only when the ID **and** organisation are the same. Run a one-off check: for every redirecting `/jobs/*--ID` URL in the GSC 404 / redirect exports, compare the old slug's organisation with the target title | Old Bombay HC URL returns 410 or redirects to `/department/bombay-high-court` |
| GSC-03 | Medium | Closed jobs flip to `noindex`, so GSC counts thousands of noindex pages | Keep the policy, but: (a) remove closed jobs from `sitemap-jobs.xml` the same day; (b) after 90 days closed, return 410, or keep the page indexed only if it has result or admit-card follow-ups; (c) link the closed job to the department hub | No noindex URL in any sitemap (`check_indexing.py` in audit 05) |
| GSC-04 | Medium | Generic or repeated slugs: `government-job--10620` (in the sitemap), `nhm-sindhudurg-nhm-sindhudurg-2026`, `dfccil-dfccil-2026`, `job--3477` | Slug = organisation + post + year, de-duplicated words, Latin script, max 80 characters. Block publishing when the slug would be `job`, `government-job` or a repeated word. Old slug → 301 to the new one (same ID) | Grep the sitemap for `--\d+$` slugs under 15 characters: 0 results |
| GSC-05 | Medium | Thin job pages: DFCCIL page has 176 words | Publication gate (matches the team audit's P1 item): official notification link, posts, qualification, age, fee, last date, how to apply, and ≥250 words. Otherwise keep it as a draft | Sample 20 new jobs/week |
| GSC-06 | Low | "Page with redirect" and "Redirect error" | Export both lists from GSC. Fix internal links that point to redirects. Fix chains (audit 05, IDX-10) | 0 internal links to 3xx |

## 3. Review of the team audit ("PARTIALLY READY")

Amol's answer to "@Amol Kadam please review … code level". Only SEO and UI items are listed here. Infrastructure items belong to the developer.

| Team item | Agree? | Code-level change (SEO/UI) |
| --- | --- | --- |
| No visible official notification/source link on job pages | **Yes, P1** | Add a required `official_notification_url` field in the job form and a visible "Official notification (PDF)" button above the fold. Add `JobPosting.hiringOrganization.sameAs` and a `url` pointing to the source. Block publishing without it (GSC-05) |
| 4 duplicate titles, 35 missing vacancies, 127 missing locations, 569 null statuses, 570 missing slugs | **Yes, P1** | Titles: append post + month to make them unique. Status: default `active` / `closed` from the last date (no nulls). Slugs: see GSC-04. Missing vacancy or location: show "Not stated in notification", never a blank. In `JobPosting`, leave out `totalJobOpenings` and `jobLocation` only when they are truly unknown |
| Homepage still says 2026 | **Yes, P2** | Year labels from `new Date().getFullYear()` (or the job's own year) in title, H1 and meta templates. Search the code for a hard-coded `2026` |
| "Maharashtra's #1" claim not proven | **Yes, P2** | Remove it from title, meta and hero, or replace it with a fact ("832 live government jobs, updated daily") |
| PWA manifest not linked | Yes, P2 | `<link rel="manifest" href="/manifest.webmanifest">` in `index.html` |
| Marathi mode declares `lang="en-IN"` | **Yes, P2** | Set `<html lang>` from i18next (`mr-IN` / `en-IN`) on the server prerender as well as the client. Add `hreflang` pairs if both languages have separate URLs |
| Cookie and community prompts compete on mobile | Yes, P2 | Show the cookie bar first. Show the community/WhatsApp prompt only after consent + 20 s or 50% scroll. Never cover the H1 or the Apply button (CLS and INP) |
| Server, monitoring and database items | Agree | Developer/infrastructure scope. Not an SEO code change; shared privately with the developer |

**Add to the team list** (found today, not in their audit): GSC-01 (police hub noindex) and GSC-02 (ID reuse → wrong redirect).

## 4. Roadmap PDF: what blocks it

The roadmap's first step is a "GSC forensic review" (queries, pages, dates for 1–25 Dec, the 18 Dec spike). It needs Search Console **Queries + Pages + Dates** data. Today that data is only available by manual export, because no Search Console connection exists. See [01_MCP_Connector_Status.csv](01_MCP_Connector_Status.csv) (also [02_GSC_Fix_Tracker.csv](02_GSC_Fix_Tracker.csv), [03_Daily_Report_Log.csv](../../agents/02_Reports_GSC_GA4/DAILY_REPORT_LOG.csv)) and section 5.

## 5. Tracking connections (MCP)

| Need | Status 29 Dec | How to connect |
| --- | --- | --- |
| Google Search Console | **Not connected.** No official Google connector in the registry | Option A (third party, paid, read-only): Supermetrics or Adspirer Analytics connector. Sign in with Google yourself; vet first. Option B (no third party): GSC → *Settings → Bulk data export* to BigQuery (free tier) |
| Google Analytics 4 | **Not connected** | Same options as GSC; Supermetrics and Adspirer both cover GA4 |
| Google Sheets / Drive / Docs | Connected | Used for the live tracker |
| Firecrawl | Connected | Live crawls and page checks (used for daily checks) |
| Scheduled tasks | Connected | Can run a daily check without GSC |
| Vercel | Connected | Not the SSN host (SSN runs on its own server) |
| VN | **Failed** (connection refused) | Local server not running. Not needed for SEO |

Full list with purposes: [01_MCP_Connector_Status.csv](01_MCP_Connector_Status.csv) (also [02_GSC_Fix_Tracker.csv](02_GSC_Fix_Tracker.csv), [03_Daily_Report_Log.csv](../../agents/02_Reports_GSC_GA4/DAILY_REPORT_LOG.csv)).

## 6. Daily live check (set up 29 Dec 2026)

[`daily_check.py`](daily_check.py) runs every day at 9 AM as the scheduled task `ssn-daily-seo-check`. It checks every sitemap URL as Googlebot plus a watchlist of known GSC issues (GSC-01, GSC-02). It writes `agents/02_Reports_GSC_GA4/daily/<date>.md` and adds a row to [03_Daily_Report_Log.csv](../../agents/02_Reports_GSC_GA4/DAILY_REPORT_LOG.csv). It is read-only. Manual run: `python3 daily_check.py` (or `--sample 15` for a quick test).

First test (29 Dec, 15 URLs per sitemap): both watchlist bugs are still live. The 6 newest jobs (IDs 11043–11048) have **no JobPosting schema** and 5 of them have repeated-word slugs, so new posts are still being published without schema (add to GSC-04 / GSC-05).
