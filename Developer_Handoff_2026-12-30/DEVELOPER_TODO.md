# Developer to-do: searchsarkarinaukri.com

**Date:** 30 Dec 2026 · **Scope:** SEO, AI search (GEO) and UI only · **Total:** 18 tasks

Tick each box when it is live on production **and** its test passes.
Full details, evidence and sample code for every task: `README.md` (section 6) and `tasks.json`.

---

## Before you start

- [ ] Read `README.md` sections 1 (stack) and 4 (rules)
- [ ] If you use an AI coding assistant: give it `AI_AGENT_BRIEF.md` + `tasks.json` first
- [ ] Run `bash verify_fixes.sh` once and save the output (today: 2 PASS, 21 FAIL)
- [ ] Remember: every head/schema fix must show in the **prerendered HTML** (Express `/__prerender`), not only in the browser. Check with `curl -A Googlebot <url>`

---

## Week 1: P0 Critical + first P1

### SSN-01: Job schema missing (Critical)
- [ ] Find the JobPosting JSON-LD code (React component + prerender)
- [ ] Find why jobs ~11024–11116 have no JobPosting (newest 11146+ do)
- [ ] Always output JobPosting when title + organisation + last date exist; skip only the empty optional fields
- [ ] Fields: title, description, datePosted, validThrough, hiringOrganization (name + official site), jobLocation, employmentType, totalJobOpenings, url, inLanguage
- [ ] Re-render all jobs from ID 11000 to the newest
- **Test:** `curl -s -A Googlebot https://www.searchsarkarinaukri.com/jobs/nalco-nalco-2026--11115 | grep -c '"JobPosting"'` → 1 or more

### SSN-02: Old job URL redirects to a different job
- [ ] Find why ID 4268 changed from Bombay High Court to DFCCIL (ID reuse or import overwrite) and stop it
- [ ] Slug redirect only when the ID **and** organisation match; otherwise 410
- [ ] Deleted job = 410 (or 301 to its department page). Never to another job or the homepage
- [ ] One-off: check all redirecting `/jobs/*--<id>` URLs for a wrong organisation and fix them
- **Test:** the old URL `…bombay-high-court-bhc-2026-recruitment-drive-2-gardener-helper-vacancies-announced--4268` → 410 or a Bombay High Court page

### SSN-03: Police and MPSC pages are noindex
- [ ] Rule: department page = `index, follow` when ≥3 active jobs OR intro + FAQ
- [ ] Add the indexable department pages to `sitemap-departments.xml`
- [ ] Add a "Latest official notifications" table with official PDF links (mahapolice.gov.in, mpsc.gov.in)
- [ ] Link the department pages from the homepage and from each job of that department
- **Test:** `/department/maharashtra-police` and `/department/mpsc` show `index` and are in the sitemap

### SSN-05: Marathi pages say English
- [ ] Set `<html lang>` from the page language: Marathi = `mr-IN`, English = `en-IN` (prerender + React)
- [ ] `og:locale` to match (`mr_IN` / `en_IN`); add `inLanguage` in JSON-LD
- [ ] Add hreflang **only if** Marathi and English have different URLs
- **Test:** the NALCO job page shows `lang="mr-IN"`

### SSN-07: GA4 conversion events
- [ ] Push events: `apply_click`, `notification_download`, `whatsapp_join`, `job_alert_signup`
- [ ] Params: `job_id`, `department`, `language`, `page_type`
- [ ] Tell the site owner when they're live (they mark them as Key events in GA4)
- **Test:** all 4 events show in GA4 DebugView

---

## Week 2: duplicates, URLs, quality

### SSN-04: Duplicate jobs
- [ ] 301 each newer copy to the older one: 11111→10828, 11029→10742, 10993→10841, 10839→9117, 10586→8756, 10574→9270, 10411→10410, 10376/10368→10358; results 125→119 (check they are truly the same first)
- [ ] Block duplicates at publish time (same org + post + advert number or last date)
- [ ] Unique titles: organisation + post + number of posts + year
- **Test:** `verify_fixes.sh` SSN-04 all PASS

### SSN-09: Bad job URLs
- [ ] New slug pattern: `org-post-year--id` (no repeated words, max 80 chars, year from the notification)
- [ ] Block the slugs `job`, `government-job` and repeated phrases
- [ ] Existing jobs: new slug, same ID, 301 old → new; update sitemap + internal links
- **Test:** 0 repeated-word or generic slugs in `sitemap-jobs.xml`

### SSN-10: Quality check before a job is published
- [ ] Required before publishing: official notification URL (returns 200), posts, number of posts, qualification, age, fee, start date, last date, how to apply
- [ ] "Official notification (PDF)" + "Official website" buttons above the fold
- [ ] Content blocks: eligibility table, selection process, dates table, 3–5 FAQs (250+ useful words)
- [ ] Empty values show "Not stated in notification"; status is derived from the last date (never null)
- **Test:** 20 new jobs checked by hand, all pass

### SSN-12: Hard-coded year
- [ ] Search the code for `2026`; use the job's own year, or the current year for site labels
- [ ] Don't add unproven claims (e.g. "#1"); use real facts like the live job count
- **Test:** the homepage title shows the correct year after 1 Jan 2027

### SSN-14: Duplicate homepage + blog pagination
- [ ] `/index.html` → 301 to `/`
- [ ] `/blogs?page=2` shows page-2 posts, with a self canonical and crawlable next/prev links
- **Test:** `verify_fixes.sh` SSN-14 PASS

---

## Week 3: new pages, homepage, closed jobs

### SSN-06: Create missing pages
- [ ] `/exams/talathi`: Talathi Bharti hub (answer in the first 100 words, dates table, syllabus, current jobs list, FAQ)
- [ ] `/department/zilla-parishad`: ZP Bharti hub (same structure + district links)
- [ ] Marathi Maharashtra hub (`lang="mr-IN"`, e.g. "महाराष्ट्र सरकारी नोकरी २०२७ — नवीन भरती")
- [ ] `/why-searchsarkarinaukri` (or extend `/about`): factual comparison table, no unproven claims
- [ ] `/12th-pass-government-jobs`: add a Maharashtra section
- [ ] Each page: one H1, self canonical, `index,follow`, in the sitemap, linked from the homepage/menu, BreadcrumbList
- **Test:** all return 200 + `index` and are in a sitemap

### SSN-08: Homepage clicks for "sarkari naukri"
- [ ] Title leads with the generic term + correct year (e.g. "Sarkari Naukri 2027: Latest Government Jobs in Maharashtra & India")
- [ ] Meta description with the live job count + update time (from data)
- [ ] A short visible answer above the fold (new today, open jobs, Maharashtra link)
- [ ] Homepage links to the state/department/qualification pages, using the search words as link text
- **Test:** check the click rate in Search Console after 28 days

### SSN-11: Closed jobs
- [ ] Remove a job from `sitemap-jobs.xml` the day it closes
- [ ] "Recruitment closed" banner + links to the department page and result/admit card
- [ ] 410 after 90 days closed (unless it has result/admit-card content)
- **Test:** no `noindex` URL in any sitemap

---

## Week 4: low priority + final check

- [ ] **SSN-13:** department schema: own `@id` + official `sameAs`; keep the site `@id` `/#organization` unchanged
- [ ] **SSN-15:** point internal links to final URLs; every redirect is one hop
- [ ] **SSN-16:** remove `potentialAction` SearchAction from the homepage WebSite schema
- [ ] **SSN-17:** `<link rel="manifest" href="/manifest.webmanifest">`; cookie bar first, WhatsApp prompt after consent + 20 s / 50% scroll, never over the H1 or Apply button
- [ ] **SSN-18:** add a "Maharashtra recruitment hubs" section to `/llms.txt`
- [ ] Run `bash verify_fixes.sh`: all items PASS
- [ ] Tell the site owner, who will then: validate the fixes in Search Console, re-submit `sitemap.xml`, mark the GA4 key events

---

## Rules (every change)

1. Check the prerendered HTML as Googlebot, not only the browser
2. Only real data; never invent dates, numbers, reviews or locations
3. Never redirect a job to another job or to the homepage
4. Don't touch robots.txt (already correct), Search Console verification tags or server/security config
5. Never delete job records; use 301/410 and reversible migrations
6. One task per branch (`seo/SSN-01-jobposting`); test one page, then roll out site-wide
7. Run `bash verify_fixes.sh` after every deploy

## Report back after each deploy

```
Task IDs done: SSN-__, SSN-__
Deployed on: <date>
verify_fixes.sh output: <paste>
Not verified / problems: <text>
```
Also update `tasks.csv` (status, date done, verified by).
