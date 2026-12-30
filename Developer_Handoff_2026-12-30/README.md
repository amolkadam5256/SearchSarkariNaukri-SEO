# Search Sarkari Naukri: SEO, GEO and UI fix handoff

Site: https://www.searchsarkarinaukri.com/ · Prepared: 30 December 2026 · Scope: SEO, GEO (AI search) and UI only. Server, security and infrastructure work is out of scope for this document.

**Who this is for:** the developer of the site, and any AI coding assistant helping them. Every task has the evidence, the reason, the exact fix and a test that proves it is done. AI assistants: read `AI_AGENT_BRIEF.md` first.

## Files in this pack

| File | Use |
|---|---|
| `README.md` | This guide: context, current numbers, all 18 tasks in priority order |
| `AI_AGENT_BRIEF.md` | Short instructions for an AI coding assistant (rules, order, how to verify) |
| `tasks.json` | Same 18 tasks, machine-readable (for AI tools / issue trackers) |
| `tasks.csv` | Tracker: fill status, done date, verified by |
| `DEVELOPER_TODO.md` | Week-by-week checklist with tick boxes |
| `verify_fixes.sh` | Run after each deploy. Prints PASS / FAIL per task that can be tested from outside |

## 1. Site and stack (as known)

- React 19 + Vite single-page app, react-router 7, react-helmet-async for head tags, i18next (Marathi default, English available).
- nginx sends page requests to an Express prerender (`/__prerender`), so search bots get server-rendered HTML. **Every head/schema fix must work in the prerendered HTML, not only in the browser.**
- MySQL: jobs, blogs, news, admit cards/results, current affairs, departments/qualifications/locations.
- 13 sitemaps under `/sitemap.xml` (static, exams, jobs, locations, qualifications, departments, cross-filter, current-affairs, blogs, images, results, admit-cards, districts). 1,252 URLs on 30 Dec, all returning 200.
- robots.txt: allows everything except `/admin/` and `/api/` (correct). All AI crawlers (GPTBot, OAI-SearchBot, ChatGPT-User, PerplexityBot, ClaudeBot, Google-Extended, Bingbot) get 200. `/llms.txt` exists.

## 2. Current numbers (baseline to beat)

**Google Search Console, 1–28 Dec 2026**
- 6,130 clicks · 67,200 impressions · CTR 9.1% · average position 8.4
- Homepage = 97.5% of clicks. Next: /job-updates 102, /jobs 49, /districts 11
- 18 Dec spike: 2,373 clicks in one day, almost all from people searching the site name ("search sarkari naukri"). Traffic stays at 170–400 clicks a day since.
- Generic searches with almost no clicks: "sarkari naukri" 16,051 impressions / 100 clicks; "sarkari job" 13,135 / 136

**Page indexing (Search Console):** 331 indexed · 4,290 not indexed

| Reason | Pages | Task |
|---|---:|---|
| Excluded by noindex tag | 2,696 | SSN-03, SSN-11 |
| Crawled – currently not indexed | 226 | SSN-10, SSN-01 |
| Blocked by robots.txt | 212 | Already fixed in robots.txt; will clear as Google recrawls |
| Duplicate, Google chose different canonical | 148 | SSN-04 |
| Duplicate without user-selected canonical | 140 | SSN-04, SSN-14 |
| Not found (404) | 131 | Mostly correct (deleted pages return 404/410); see note below |
| Page with redirect | 45 | SSN-15 |
| Alternate page with proper canonical | 26 | No action |
| Redirect error | 2 | SSN-15 |

Note on 404s: `/jobs/4615`, `/admit-cards/8`, `/jobs/job--3477` now return 410 Gone and `/blogs/title-why-does-preparing-…` returns 404. That is correct. Only make sure no page still links to them.

**Google Analytics 4, 2–29 Dec 2026:** 4,807 sessions · 79.8% engaged · Organic Search 3,113 · Direct 1,248 · Social 236 · AI assistants 171 · Referral 38 · **key events: 0** (SSN-07)

**Search visibility (16 fixed searches, India, 30 Dec):** the site is in the top 10 for only **2 of 16**. Sites seen most often: testbook.com (11), freejobalert.com (6), majhinaukri.in (6), reddit.com (6), mahasarkar.co.in (5), quora.com (5). Official sites (mahapolice.gov.in, mpsc.gov.in) win "notification PDF" searches.

## 3. Target searches (the page that must answer each)

| # | Search | Page that should rank | Ready? |
|---|---|---|---|
| 1 | best website for sarkari naukri updates in Maharashtra | / | Yes (position 2) |
| 2 | latest government jobs in Maharashtra 2027 | /jobs-in-maharashtra | Yes, fix the year (SSN-12) |
| 3 | sarkari naukri Maharashtra | /jobs-in-maharashtra | Yes (position 9) |
| 4 | सरकारी नोकरी महाराष्ट्र 2027 | Marathi Maharashtra hub | No (SSN-06, SSN-05) |
| 5 | Maharashtra government job vacancy list today | /job-updates | Yes |
| 6 | best website for government job alerts in India | / + why-this-site page | Partly (SSN-06) |
| 7 | Maharashtra Police Bharti 2026 notification | /department/maharashtra-police | noindex (SSN-03) |
| 8 | MPSC recruitment 2027 | /department/mpsc + /exams/mpsc-rajyaseva | noindex (SSN-03) |
| 9 | Talathi Bharti 2026 | /exams/talathi | 404 (SSN-06) |
| 10 | ZP Bharti 2026 Maharashtra | /department/zilla-parishad | 404 (SSN-06) |
| 11 | government jobs after 12th in Maharashtra | /12th-pass-government-jobs | Partly (SSN-06) |
| 12 | how to check eligibility for Maharashtra government jobs | /eligibility-checker | Yes, add answer text |
| 13 | Maharashtra Police Bharti official notification PDF download | /department/maharashtra-police | noindex, no PDF table (SSN-03) |
| 14 | best alternatives to SarkariResult for Maharashtra jobs | why-this-site page | No (SSN-06) |
| 15 | websites like MajhiNaukri | why-this-site page | No (SSN-06) |
| 16 | FreeJobAlert alternative for Maharashtra government jobs | why-this-site page | No (SSN-06) |

## 4. Rules for every change

1. Check the **prerendered** HTML as Googlebot (`curl -A Googlebot <url>`), not only the browser.
2. Each page: one `<title>`, one meta description, one self `<link rel="canonical">`, correct `<meta name="robots">`, one H1, `<html lang>` = language of the text, valid JSON-LD for the page type, Open Graph tags, and the URL listed in the right sitemap (only if indexable).
3. Use only real data from the database or the official notification. Never invent dates, numbers, ratings, reviews, addresses or social profiles.
4. Never redirect a job to a different job or to the homepage. Removed = 410 (or 301 to its department hub).
5. Don't put noindex pages in sitemaps. Don't link internally to redirects.
6. Keep existing working URLs, canonicals and Search Console verification tags.
7. Test one template first, then roll out site-wide. Run `verify_fixes.sh` after every deploy.

## 5. Order of work

| Week | Tasks |
|---|---|
| 1 | SSN-01, SSN-02, SSN-03, SSN-05, SSN-07 |
| 2 | SSN-04, SSN-09, SSN-10, SSN-12, SSN-14 |
| 3 | SSN-06, SSN-08, SSN-11 |
| 4 | SSN-13, SSN-15, SSN-16, SSN-17, SSN-18, then a full re-check |

After deploy: the Search Console owner clicks **Validate fix** for each fixed reason and re-submits `sitemap.xml`.

## 6. All tasks

### SSN-01 · P0 Critical · Schema: Add JobPosting JSON-LD to every active job page

**Evidence (30 Dec 2026):** 200 of 814 job URLs in sitemap-jobs.xml have no JobPosting (live check 30 Dec 2026). Affected: jobs published around 24–29 Dec (IDs about 11024–11116), e.g. /jobs/nalco-nalco-2026--11115 and --11116 output only Organization, WebSite, BreadcrumbList. Older jobs AND the newest jobs (IDs 11146–11148, checked 30 Dec afternoon) do have JobPosting, so the code may already be fixed and the affected range was never re-rendered.

**Why:** No Google for Jobs listing and no job rich result. AI search engines get fewer structured facts (dates, posts, location) to quote.

**Fix:**
1. Find where job-page JSON-LD is generated (React component using react-helmet-async AND the Express prerender output). Compare an old job ID that has it with ID 11115.
2. Most likely an optional field is empty on new records and the code skips the whole block. Change it: always output JobPosting when title + organisation + last date exist; omit only the optional fields that are empty.
3. Required fields: title, description, datePosted, validThrough, hiringOrganization.name, jobLocation (or applicantLocationRequirements + jobLocationType), employmentType. Recommended: totalJobOpenings, hiringOrganization.sameAs (official website), url, inLanguage.
4. Use only real values from the job record. Never invent numbers, dates or locations.
5. Closed jobs: do not output JobPosting (or output validThrough in the past) and remove them from the sitemap (see SSN-11).
6. Re-render / re-prerender every job from ID 11000 to the newest, then confirm with the test below.

```
{"@context":"https://schema.org","@type":"JobPosting",
 "title":"<post name> Recruitment <year>",
 "description":"<visible job summary as HTML>",
 "datePosted":"<YYYY-MM-DD>","validThrough":"<YYYY-MM-DD>T23:59:59+05:30",
 "employmentType":"FULL_TIME","totalJobOpenings":<number if known>,
 "hiringOrganization":{"@type":"Organization","name":"<recruiting organisation>","sameAs":"<official website>"},
 "jobLocation":{"@type":"Place","address":{"@type":"PostalAddress","addressLocality":"<city if known>","addressRegion":"<state>","addressCountry":"IN"}},
 "directApply":false,"inLanguage":"<mr-IN or en-IN>",
 "url":"https://www.searchsarkarinaukri.com/jobs/<slug>--<id>"}
```

**Done when:**
- `curl -s -A Googlebot https://www.searchsarkarinaukri.com/jobs/nalco-nalco-2026--11115 | grep -c '"JobPosting"'  → 1 or more`
- Google Rich Results Test on 5 new jobs → "Job posting" detected, no errors
- verify_fixes.sh section SSN-01 → PASS

---

### SSN-02 · P1 High · Redirects: Never reuse a job ID; old job URLs must not redirect to a different job

**Evidence (30 Dec 2026):** /jobs/bombay-high-court-bhc-2026-recruitment-drive-2-gardener-helper-vacancies-announced--4268 → 301 → /jobs/dfccil-dfccil-2026--4268 (a different organisation and job). Rechecked 30 Dec.

**Why:** Google and users see a Bombay High Court page turn into a DFCCIL page (soft-404, wrong content, lost trust).

**Fix:**
1. Find why record 4268 changed organisation: an ID was reused, or an import overwrote an existing record. Stop that: an import must insert a new ID for a new notification.
2. The slug-correction redirect (old slug → current slug for the same ID) must redirect ONLY when the old slug's organisation matches the current record. Otherwise return 410 Gone.
3. When a job is deleted: return 410 for its URLs, or 301 to the matching department hub. Never 301 to another job or to the homepage.
4. One-off clean-up: for every /jobs/*--<id> URL that redirects, compare the organisation words in the old slug with the target title. Fix the mismatches (410 or restore the record).

**Done when:**
- `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' https://www.searchsarkarinaukri.com/jobs/bombay-high-court-bhc-2026-recruitment-drive-2-gardener-helper-vacancies-announced--4268  → 410, or 301 to a Bombay High Court page`

---

### SSN-03 · P1 High · Indexing: Make department hubs indexable (Police Bharti, MPSC, etc.) and add them to the sitemap

**Evidence (30 Dec 2026):** /department/maharashtra-police and /department/mpsc return 200 with <meta name="robots" content="noindex, follow"> (30 Dec). The police page has an intro, FAQ, ItemList and 251 words. sitemap-departments.xml has only 8 URLs and no police URL.

**Why:** "Maharashtra Police Bharti" and "MPSC recruitment" are core searches. A noindex page can never rank or be cited by AI search.

**Fix:**
1. Change the hub robots rule: output index,follow when the hub has 3 or more active jobs OR an intro text + FAQ.
2. Add every indexable hub to sitemap-departments.xml with a real lastmod.
3. On each hub add a table "Latest official notifications" with links to the official PDFs (mahapolice.gov.in, mpsc.gov.in). This is what wins "notification PDF" searches.
4. Link the hubs from the homepage ("Popular departments") and from every job of that department (breadcrumb + "More jobs from <department>").
5. After deploy, request indexing for each hub in Search Console.

**Done when:**
- `curl -s -A Googlebot https://www.searchsarkarinaukri.com/department/maharashtra-police | grep -o 'name="robots" content="[^"]*"' → index`
- `curl -s https://www.searchsarkarinaukri.com/sitemap-departments.xml | grep -c maharashtra-police → 1`

---

### SSN-04 · P1 High · Duplicates: Merge duplicate job pages and block duplicates at publish time

**Evidence (30 Dec 2026):** 9 duplicate-title groups on 30 Dec, e.g. District Hospital Bhandara --11111 and --10828; NLC India --11029 and --10742; NTPC --10993 and --10841; SFIO --10839 and --9117; BSF SI --10586 and --8756; BSF --10574 and --9270; RRC Eastern Railway --10411/--10410 and --10376/--10368/--10358; /results/125 and /results/119. Search Console: 140 'Duplicate without user-selected canonical' + 148 'Google chose different canonical'.

**Why:** Duplicates split ranking signals and Google drops one of them anyway.

**Fix:**
1. For each group keep the older URL. Move any better data into it, then 301 the newer duplicate to the older one (same job only).
2. Publish-time check: same organisation + same post name + same advertisement number (or same last date) → block and show the existing job to the editor.
3. Titles must be unique: organisation + post + number of posts + year.

**Done when:**
- verify_fixes.sh section SSN-04 → each newer duplicate returns 301 to the older one

**Depends on:** SSN-02

---

### SSN-05 · P1 High · Language: Set html lang from the page language (Marathi = mr-IN); hreflang only if separate URLs exist

**Evidence (30 Dec 2026):** /jobs/nalco-nalco-2026--11115 has <html lang="en-IN"> but the title and H1 are Marathi ("NALCO भरती २०२७ — ५१ रिक्त जागांकरिता अर्ज सुरु"). No hreflang on any page. i18next defaults to Marathi.

**Why:** Search and AI engines use lang/hreflang to serve pages for Marathi searches ("सरकारी नोकरी महाराष्ट्र"), the site's main audience.

**Fix:**
1. In the Express prerender AND the React app, set <html lang> to the language of the rendered text: mr-IN for Marathi, en-IN for English. Do not hard-code en-IN.
2. og:locale must match (mr_IN / en_IN). Add inLanguage to WebPage/JobPosting JSON-LD.
3. If Marathi and English versions have different URLs, add hreflang on both (mr-IN, en-IN, x-default), each pointing to the other and to itself. If the language switches on the same URL, do NOT add hreflang.

```
<html lang="mr-IN">
<!-- only if separate language URLs exist: -->
<link rel="alternate" hreflang="mr-IN" href="https://www.searchsarkarinaukri.com/jobs/<slug>">
<link rel="alternate" hreflang="en-IN" href="https://www.searchsarkarinaukri.com/en/jobs/<slug>">
<link rel="alternate" hreflang="x-default" href="https://www.searchsarkarinaukri.com/jobs/<slug>">
```

**Done when:**
- `curl -s -A Googlebot https://www.searchsarkarinaukri.com/jobs/nalco-nalco-2026--11115 | grep -o '<html[^>]*lang="[^"]*"' → lang="mr-IN"`

---

### SSN-06 · P1 High · Content: Create the missing pages for high-intent searches

**Evidence (30 Dec 2026):** /exams/talathi → 404. /department/zilla-parishad → 404. No Marathi Maharashtra hub. No 'why this site' page for comparison searches. /12th-pass-government-jobs has no Maharashtra section. See 'Target searches' in README.

**Why:** A search engine or AI assistant can only show a page that exists, is indexable and answers the question. Competitor sites have these pages.

**Fix:**
1. /exams/talathi: Talathi Bharti hub. First 100 words answer: posts, eligibility, latest notification date, official link. Then dates table, syllabus summary, list of current Talathi jobs (ItemList), FAQ.
2. /department/zilla-parishad: ZP Bharti hub, same structure, plus district links to /districts/<name>.
3. Marathi Maharashtra hub (Marathi version of /jobs-in-maharashtra) with lang=mr-IN and title like "महाराष्ट्र सरकारी नोकरी २०२७ — नवीन भरती".
4. /why-searchsarkarinaukri (or extend /about): factual table of what the site offers (official PDF link on every job, Marathi, district filters, update time). No unproven claims (no "#1").
5. /12th-pass-government-jobs: add a Maharashtra section with an answer paragraph.
6. Each new page: one H1 containing the search words, self canonical, index,follow, sitemap entry, link from homepage/menu, BreadcrumbList.

**Done when:**
- All new URLs return 200 + index and appear in a sitemap

---

### SSN-07 · P1 High · Analytics: Send conversion events to GA4 (apply, PDF download, WhatsApp join, alerts)

**Evidence (30 Dec 2026):** GA4 (2–29 Dec): 4,807 sessions, 171 from AI assistants (ChatGPT etc.), 0 key events. Search Console is not linked to GA4.

**Why:** Without events nobody can measure which pages, searches or AI tools bring real applicants.

**Fix:**
1. Push these events (gtag or GTM dataLayer): apply_click (official apply link clicked), notification_download (official PDF clicked), whatsapp_join, job_alert_signup.
2. Params on each: job_id, department, language (mr/en), page_type.
3. Site owner then marks the 4 events as Key events in GA4 Admin and links Search Console in GA4 Admin → Product links.

```
window.dataLayer = window.dataLayer || [];
dataLayer.push({event:'notification_download', job_id:'11115', department:'nalco', language:'mr', page_type:'job'});
```

**Done when:**
- GA4 DebugView shows all 4 events when clicking on a job page

---

### SSN-08 · P1 High · Homepage: Win generic searches: 'sarkari naukri' and 'sarkari job'

**Evidence (30 Dec 2026):** Search Console, 28 days: 6,130 clicks; homepage = 97.5% of clicks. Most clicks are brand searches ("search sarkari naukri" 1,698). Generic: "sarkari naukri" 16,051 impressions → 100 clicks (0.6% CTR); "sarkari job" 13,135 impressions → 136 clicks (1.0%).

**Why:** 29,000 impressions already exist for generic searches. Better titles, answers and inner pages turn them into clicks.

**Fix:**
1. Homepage title: lead with the generic term and the current year from the data (e.g. "Sarkari Naukri 2027: Latest Government Jobs in Maharashtra & India"). Meta description with today's job count and update time (from data, not hard-coded).
2. Give each top homepage query its own landing page (state hub, department hub, qualification hub) and link to it from the homepage with the query words as anchor text.
3. Above the fold on the homepage: a short visible answer (what's new today, number of open jobs, link to Maharashtra jobs).

**Done when:**
- Title/meta change visible in curl output; re-measure CTR in Search Console after 28 days

**Depends on:** SSN-10

---

### SSN-09 · P2 Medium · URLs: Fix generic and repeated-word job slugs

**Evidence (30 Dec 2026):** 224 job URLs, e.g. /jobs/nalco-nalco-2026--11115, /jobs/mha-mha-2026--11102, /jobs/government-job--11034, /jobs/icsil-bharti-2027-details-icsil-bharti-2027-details-2026--11047. Team audit: 570 records without an SEO slug.

**Why:** Repeated words look spammy; generic slugs say nothing about the job.

**Fix:**
1. Slug = organisation short name + post + year, repeated words removed, Latin script, max 80 characters. Example: nalco-non-executive-bharti-2027--11115. Year comes from the notification, not a constant.
2. Block publishing when the slug would be 'job', 'government-job' or has a repeated phrase.
3. Existing jobs: generate the new slug, keep the same ID, 301 old slug → new slug (same ID and same organisation only, see SSN-02). Update sitemap + internal links so nothing links to a redirect.

**Done when:**
- `curl -s https://www.searchsarkarinaukri.com/sitemap-jobs.xml | grep -oE '/jobs/[^<]+' | grep -cE '/jobs/([a-z0-9]+)-\1-|/jobs/(government-)?job--' → 0`

**Depends on:** SSN-02

---

### SSN-10 · P2 Medium · Content quality: Publication gate: official source link + required fields + minimum useful content

**Evidence (30 Dec 2026):** 145 job pages under 250 words (e.g. NALCO --11115 = 187 words). Team audit: job pages without a visible official notification link; 35 jobs missing vacancy count, 127 missing location, 569 with null status. Search Console: 226 'Crawled – currently not indexed'.

**Why:** Thin pages are crawled but not indexed. A visible official source is the main trust signal for a government-jobs site.

**Fix:**
1. A job cannot be published without: official notification URL (tested, returns 200), post names, number of posts, qualification, age limit, fee, start date, last date, how to apply.
2. Show 'Official notification (PDF)' and 'Official website' buttons above the fold.
3. Fixed content blocks per job: eligibility table, selection process, important-dates table, 3–5 FAQs. Target 250+ useful words, no filler.
4. Unknown values: show 'Not stated in notification', never blank. Status: derive active/closed from the last date; never null.

**Done when:**
- Sample 20 new jobs: all have the official link and 250+ words

---

### SSN-11 · P2 Medium · Indexing: Closed jobs: remove from sitemap the same day; 410 after 90 days

**Evidence (30 Dec 2026):** Search Console: 2,696 pages 'Excluded by noindex' (mostly closed jobs, e.g. /jobs/508-army-base-workshop-...--10693).

**Why:** Closed jobs in the sitemap waste crawl budget and inflate the noindex report.

**Fix:**
1. Remove a job from sitemap-jobs.xml on the day it closes.
2. Closed job page: banner 'This recruitment is closed' + links to the department hub and to its result/admit-card page if one exists.
3. 90 days after closing: return 410, unless it has result/admit-card follow-up content (then keep it indexed and updated).

**Done when:**
- No sitemap URL returns noindex (verify_fixes.sh SSN-11 samples it)

---

### SSN-12 · P2 Medium · Content: Replace hard-coded '2026' with the real year

**Evidence (30 Dec 2026):** Homepage title/H1: "Sarkari Naukri 2026 …" while 2027 jobs are published. Job slugs say 2026 for 2027 jobs (e.g. NLC --10742 title says २०२७). The earlier "#1" claim is no longer in the prerendered homepage HTML (30 Dec); check the browser-rendered page and other templates too.

**Why:** Wrong year lowers clicks for '2027' searches.

**Fix:**
1. Search the code for the literal 2026. Use the job's own year from its notification date; for site-wide labels use new Date().getFullYear() (or the year of the newest notification).
2. Never re-introduce unproven claims such as '#1'; use checkable facts, e.g. '<live count> live government jobs, updated daily' (count from the database).

**Done when:**
- `curl -s -A Googlebot https://www.searchsarkarinaukri.com/ | grep -o '<title[^>]*>[^<]*' → shows the current/next year, not a stale one`

---

### SSN-13 · P3 Low · Schema: Link the recruiting department entity properly

**Evidence (30 Dec 2026):** The site Organization is correct (@id https://www.searchsarkarinaukri.com/#organization, reused on pages). On /department/maharashtra-police a second Organization 'Maharashtra Police' is output without @id or official sameAs.

**Why:** Engines connect facts through stable ids. The department should be clearly the subject of the page, not a loose second organisation.

**Fix:**
1. Keep the site Organization @id exactly as it is (/#organization).
2. Give the department entity its own @id (e.g. https://www.searchsarkarinaukri.com/department/maharashtra-police#org), sameAs = official website (https://www.mahapolice.gov.in/), and link it from the page as WebPage.about / ItemList about.
3. On job pages use the same department @id inside hiringOrganization when the job belongs to that department.

```
{"@type":"GovernmentOrganization","@id":"https://www.searchsarkarinaukri.com/department/maharashtra-police#org","name":"Maharashtra Police","sameAs":"https://www.mahapolice.gov.in/"}
```

**Done when:**
- validator.schema.org on the hub: department entity has @id and sameAs

---

### SSN-14 · P2 Medium · Duplicates: /index.html duplicates the homepage; blog page 2 shows page 1

**Evidence (30 Dec 2026):** /index.html returns 200 (a second homepage). /blogs?page=2 shows the same posts as page 1 and canonicals to /blogs.

**Why:** Duplicate URLs and broken pagination hide older articles from search.

**Fix:**
1. /index.html → 301 to / (nginx).
2. Blog pagination: ?page=2 must render page-2 posts, with a self canonical (…/blogs?page=2) and crawlable <a href> links to next/previous pages.

**Done when:**
- `curl -s -o /dev/null -w '%{http_code}' https://www.searchsarkarinaukri.com/index.html → 301`
- `curl -s https://www.searchsarkarinaukri.com/blogs?page=2 | grep canonical → ?page=2`

---

### SSN-15 · P3 Low · Redirects: Fix internal links to redirects and redirect errors

**Evidence (30 Dec 2026):** Search Console: 45 'Page with redirect', 2 'Redirect error'.

**Why:** Each extra hop wastes crawl; redirect errors block the page.

**Fix:**
1. Export both lists from Search Console (site owner).
2. Point menus, related-job links and blog links directly to the final URL.
3. Make every redirect a single hop (http→https→www→final slug in one 301).

**Done when:**
- `curl -sIL <old URL> shows exactly one 301`

---

### SSN-16 · P3 Low · Schema: Remove the old SearchAction (sitelinks search box) markup

**Evidence (30 Dec 2026):** Homepage WebSite JSON-LD still has potentialAction SearchAction (urlTemplate /jobs?search=…).

**Why:** Google retired the sitelinks search box; the markup is dead weight.

**Fix:**
1. Remove potentialAction from the WebSite JSON-LD. Keep the on-site search itself.

**Done when:**
- `curl -s https://www.searchsarkarinaukri.com/ | grep -c SearchAction → 0`

---

### SSN-17 · P3 Low · UI / mobile: Manifest link and mobile pop-up order

**Evidence (30 Dec 2026):** No <link rel="manifest"> on any page. Cookie bar and community/WhatsApp prompt appear together on mobile.

**Why:** Overlapping pop-ups hurt layout stability (CLS/INP) and can cover the H1 or the Apply button.

**Fix:**
1. Add <link rel="manifest" href="/manifest.webmanifest"> in index.html.
2. Show the cookie bar first; show the WhatsApp/community prompt only after consent + 20 seconds or 50% scroll; never over the H1 or Apply button.

**Done when:**
- PageSpeed Insights mobile CLS < 0.1 on home and a job page

---

### SSN-18 · P3 Low · AI discovery: Add the Maharashtra hubs to /llms.txt

**Evidence (30 Dec 2026):** /llms.txt exists (36 lines: core pages + UPSC/MPSC/SSC/banking/railway guides) but no Maharashtra, Police, Talathi, ZP or district hubs.

**Why:** Optional file some AI tools read to find key pages.

**Fix:**
1. Add a section '## Maharashtra recruitment hubs' linking /jobs-in-maharashtra, /department/maharashtra-police, /department/mpsc, /exams/talathi, /department/zilla-parishad, /districts, /eligibility-checker. Update when hubs are added.

**Done when:**
- `curl -s https://www.searchsarkarinaukri.com/llms.txt | grep -ci maharashtra → 3 or more`

**Depends on:** SSN-06

---
