# New UI review (staging) — 31 Dec 2026

**Send to the developer:** [`SSN_New_UI_Review_2026-12-31.pdf`](SSN_New_UI_Review_2026-12-31.pdf) (21 pages: screenshots, a before/after example for every issue, improvement ideas with phone mockups, and an order of work).

Staging: `https://lyfprojects.com/ss-new-ui/`. Compared with the live site after the 30 Dec release.

**Verdict:** not ready to replace the live site. The new UI was built from code older than the 30 Dec release: 9 of those fixes are missing (SSN-19). Duplicate head tags (SSN-20) and the bot prerender at launch (SSN-21) are also blockers.

| ID | Issue | Severity |
|---|---|---|
| SSN-19 | 30 Dec fixes missing: hubs noindex, /exams/talathi empty, 2 pages 404, lang en-IN, old Talathi facts, #1 claim, SearchAction, blog canonical, dept @id, llms.txt | Blocker |
| SSN-20 | 2× description / og:url / robots on every page | Blocker |
| SSN-21 | Googlebot gets the home shell for every URL; unknown URL = 200 | Blocker at launch |
| SSN-22 | Phone: bottom bar + floating buttons overlap | High |
| SSN-23 | Cookie bar 35% + "new jobs" modal 60% of phone screen | High |
| SSN-24 | Home: job list starts ~6,000 px down; advert first | High |
| SSN-25 | /jobs: first job on 3rd phone screen; 57,000 px, no pagination | High |
| SSN-26 | Job page: machine H1; last date + Apply not in first screen | High |
| SSN-27 | Mixed language and digits | Medium |
| SSN-28 | "2026" headings over 2027 content | Medium |
| SSN-29 | Schema gaps (exam, eligibility, calendar, library) | Medium |
| SSN-30 | Digital library: rights of the PDFs | Owner decision |
| SSN-31 | Labels, tap targets, 11.5 px text | Medium |
| SSN-32 | apple-touch-icon 404, API 403 on staging | Low |

Files: `report.html` (source of the PDF), `screenshots/`, `raw_checks.json` (rendered-DOM checks, 20 pages × 3 sizes), `tools/` (headless-Chrome scripts: `audit.mjs` checks + screenshots, `segs.mjs` scrolled screenshots, `pdf.mjs` HTML → PDF; needs Google Chrome and Node ≥ 22).

Not tested: logged-in pages, real devices, Lighthouse scores, Search Console (staging is noindex). Facts on page texts not checked against notices except Talathi.
