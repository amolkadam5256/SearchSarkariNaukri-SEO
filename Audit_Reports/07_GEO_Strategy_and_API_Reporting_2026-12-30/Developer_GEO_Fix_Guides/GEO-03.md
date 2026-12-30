# GEO-03. No page answers 7 of the 16 target queries

**Priority:** High · **Module:** Content optimization · **Owner:** Developer + Content · **Status:** Open · **Retest:** after deploy

## Evidence (30 Dec 2026)
Talathi (`/exams/talathi` 404), ZP (`/department/zilla-parishad` 404), no Marathi Maharashtra hub, no "why SSN / alternatives" page, and the Police and MPSC department hubs are noindex. See [01_GEO_Query_Strategy_SSN.md](../01_GEO_Query_Strategy_SSN.md).

## Why it matters
AI engines and Google can only cite a page that exists, is indexable and answers the question. Competitors (majhinaukri.in, mahasarkar.co.in, testbook.com) have these pages.

## Exact fix (code level)
Create (content team writes, developer builds template + routes + sitemap):
1. `/exams/talathi`: Talathi Bharti hub. The answer in the first 100 words (posts, eligibility, last notification date, official link), a dates table, a syllabus summary, latest Talathi jobs list (ItemList), FAQ.
2. `/department/zilla-parishad`: ZP Bharti hub, the same structure, with a district list linking to `/districts/<name>`.
3. Marathi Maharashtra hub (the Marathi version of `/jobs-in-maharashtra`, `lang=mr-IN`), with the title "महाराष्ट्र सरकारी नोकरी २०२७ — नवीन भरती".
4. `/why-searchsarkarinaukri` (or extend `/about`): a factual comparison of what SSN offers (official PDF link on every job, Marathi, district filters, update time) in a table. No claims about competitors you can't prove, and no "#1".
5. `/12th-pass-government-jobs`: add a Maharashtra filter section and an answer paragraph.
Each page: one H1 with the query words, a self canonical, a sitemap entry, a link from the homepage and the header menu.

## Acceptance test
All 5 URLs return 200 + `index`, are in a sitemap and are linked from the homepage. Re-run the 16-query baseline monthly; target ≥6 of 16 by month 3.

## Rollback
Revert the template/route change; no data is deleted.
