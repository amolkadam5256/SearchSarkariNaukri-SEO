# Blog Push Status Check — 2026-11-21

## Scope and method

Compared the 15 article packages now stored directly under `00_NewBlog` with the public SearchSarkariNaukri blog archive and selected live article pages on 2026-11-21. This verifies public visibility in the archive/search results where stated. It does not verify CMS deployment history, source-to-live content parity, canonical after hydration, sitemap inclusion, HTTP status for every page, or Google indexing in Search Console.

“Listed live” means the public blog archive lists the same article/topic and matching route. “Topic live at another route” means the archive/search shows a related existing article under a different slug, so the draft package route/update is not confirmed as pushed. “Not found” means the article was not found in the current public archive or the exact-title search; treat it as likely unpublished and confirm in CMS before finalizing.

## Detailed package status

| # | Package | Public-site evidence | Status |
|---:|---|---|---|
| 01 | How to Apply for Government Jobs in India | Listed in the public archive; exact article URL opens. | **Listed live; package parity not checked.** |
| 02 | District-Wise Government Jobs in Maharashtra Guide | Listed in the public archive under the same title and route; direct fetch was inconclusive in this check. | **Listed live; direct route/CMS parity still needs confirmation.** |
| 03 | How to Check Government Exam Results and Merit List | Listed in archive; exact article URL opens. | **Listed live; package parity not checked.** |
| 04 | Download Admit Card and Exam Day Checklist | Listed in archive; exact article URL opens. | **Listed live; package parity not checked.** |
| 05 | Government Jobs After 10th Pass Guide | The live archive instead lists “10th Pass Government Jobs 2026” at `/blogs/10th-pass-government-jobs-2026`; package proposes `/blogs/government-jobs-after-10th-pass-guide`. | **Same topic live at another URL; package route/update not confirmed.** |
| 06 | Government Jobs After 12th Pass Guide | The live archive instead lists “12th Pass Sarkari Naukri 2026” at `/blogs/12th-pass-sarkari-naukri-2026`; package proposes `/blogs/government-jobs-after-12th-pass-guide`. | **Same topic live at another URL; package route/update not confirmed.** |
| 07 | ITI Government Jobs, Trade and Apprenticeship Guide | The archive lists “ITI Government Jobs and Apprenticeships” under the package route. | **Listed live; direct fetch and package parity not confirmed.** |
| 08 | Diploma Government Jobs and Junior Engineer Guide | The archive lists “Diploma Government Jobs and Junior Engineer Routes” under the package route. | **Listed live; direct fetch and package parity not confirmed.** |
| 09 | How to Choose a Government Exam After Graduation | Listed in archive; exact article URL opens. | **Listed live; package parity not checked.** |
| 10 | Check Government Job Eligibility, Age Limit and Qualification | Listed as “How to Check Government Job Eligibility” under the package route; exact article URL opens. | **Listed live; package parity not checked.** |
| 11 | MPSC PSI Group B Notification Checklist | Listed as “MPSC PSI and Group B Recruitment Verification Guide” under the package route; exact article URL opens. | **Listed live; package parity not checked.** |
| 12 | Railway Jobs: RRB, RRC and Apprenticeship Differences | Listed as “Railway Jobs and Apprenticeships Compared” under the package route. | **Listed live; direct fetch and package parity not confirmed.** |
| 13 | How to Build a Resume When You Have Absolutely No Experience | Exact article title and URL appear in public search results. | **Listed live; package parity not checked.** |
| 14 | MBBS Government Medical Jobs Application Checklist | Public archive lists “How MBBS Candidates Can Find Government Medical Jobs” under the package route. | **Listed live; direct fetch and package parity not confirmed.** |
| 15 | Government Job Medical Test in India | Not found in the public blog archive or exact-title search. A broader selection-process article is live and has a medical-examination section. | **Likely not published as a standalone post; confirm CMS before treating as definitive. Review overlap before publishing.** |

## What appears not pushed as this package

- **Package 15 (medical test guide):** likely not live as a standalone article. A related live selection-process post already covers medical examinations: [Government Job Selection Process in India](https://www.searchsarkarinaukri.com/blogs/government-job-selection-process-india). Decide whether a standalone guide adds distinct reader value before publishing.
- **Packages 05 and 06:** the package target routes are not the routes shown for the live 10th/12th-pass articles. Treat these as update drafts for existing topics, not new routes. Do not publish the proposed alternate slugs without checking canonical strategy and CMS records.
- **Packages 01–04 and 07–14:** public archive evidence shows matching subjects/routes, so these are not “not pushed” at topic level. The revised package copy may still differ from live copy; compare before deciding whether an update remains to be deployed.

## Required next checks for a definitive deployment answer

1. In the CMS, compare each package `01_BLOG.md` with its live post revision and record whether that specific draft was deployed.
2. For #05 and #06, confirm the canonical live URLs and whether the package is an unpublished revision or superseded draft.
3. For #15, search the CMS by title and slug; if absent, keep it as a draft until the medical-source and cannibalization review is complete.
4. Check rendered canonical, robots, sitemap inclusion and HTTP status for any intended URL.
5. Use Search Console URL Inspection to check Google's indexed state. Public visibility does not prove Google indexing.

## Public evidence links

- [Public blog archive](https://www.searchsarkarinaukri.com/blogs)
- [How to Apply for Government Jobs in India](https://www.searchsarkarinaukri.com/blogs/how-to-apply-government-jobs-india)
- [How to Check Government Exam Results and Merit List](https://www.searchsarkarinaukri.com/blogs/check-government-exam-results-merit-list)
- [How to Download an Admit Card and Prepare for Exam Day](https://www.searchsarkarinaukri.com/blogs/download-admit-card-exam-day-checklist)
- [10th Pass Government Jobs 2026](https://www.searchsarkarinaukri.com/blogs/10th-pass-government-jobs-2026)
- [12th Pass Sarkari Naukri 2026](https://www.searchsarkarinaukri.com/blogs/12th-pass-sarkari-naukri-2026)
- [How to Build a Resume When You Have Absolutely No Experience](https://www.searchsarkarinaukri.com/blogs/how-to-build-a-resume-when-you-have-absolutely-no-experience)
- [Government Job Selection Process in India](https://www.searchsarkarinaukri.com/blogs/government-job-selection-process-india)

## Verification record

Checked 2026-11-21. Public archive indexed/crawled by web search during this review. Several direct article fetches returned cache/access errors, so those rows are marked as archive-listed but not directly fetched. CMS and Search Console access were not available for this check.
