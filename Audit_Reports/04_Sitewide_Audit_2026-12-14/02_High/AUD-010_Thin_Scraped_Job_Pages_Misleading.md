# AUD-010 — A quarter of open job pages are thin aggregator records with misleading details

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **High** |
| Category | Content quality / data |
| Owner | Content team + developer |
| Dependency | Editorial capacity; owner decision on the import pipeline |
| Plan phase | Week 1–2 |

## 1. Problem (plain words)

227 of 878 open, indexable job pages (216 imported from mahabharti.in, 11 from the 'alpha' scraper) have no post name, a placeholder qualification, no notice link and an 'Apply Online' button to a homepage. Some merge separate notices into one post count or present apprenticeships/walk-ins as online jobs.

## 2. Where / how many

227 open job pages (source = mahabharti.in or alpha scraper).

## 3. Evidence from the audit

Fact-check: CICR '81 posts' merges two notices (current notice = 30, walk-in, no deadline); MOIL '8 posts' merges two notices (6 closed 21 Nov; other 2 for retired officers only); Mahatransco apprenticeship shown as a job with 'Apply Online' to mahatransco.in instead of apprenticeship.gov.in; walk-in/offline jobs shown with 'Apply Online'.

## 4. Root cause

Scraped records are published automatically without editing; separate notices merged.

## 5. How to fix — step by step

1. Owner decides the pipeline rule (recommended: scraped records go to a 'draft / needs review' state, not published).
2. Developer: add `review_status` (draft / reviewed / published) to jobs. Importers create `draft` only.
3. Until a record is reviewed: either keep it unpublished, or publish with `noindex, follow` and no 'Apply Online' button.
4. Editor checklist before publishing each record: exact post name(s) · post count from the CURRENT notice only · minimum qualification · age limit with cut-off date · application mode (online / offline / walk-in / apprenticeship portal) · official notice PDF link (deep link, not homepage) · last date.
5. Rule: one record per notice. Never add counts from two different notices together.
6. Application button label must match the mode: 'Apply Online' / 'Download Form (Offline)' / 'Walk-in Interview Details' / 'Apply on apprenticeship.gov.in'.
7. Correct the sampled records first: CICR Nagpur (–9900), MOIL (–9274), Mahatransco Chandrapur (–9887).
8. Then work through the remaining 224 records by last date (soonest first); noindex any that cannot be completed.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] 0 published open jobs with placeholder qualification or homepage-only apply link.
- [ ] CICR, MOIL, Mahatransco pages match their current official notices.
- [ ] New scraped records land as draft.

## 8. Do not

- Do not delete records without owner approval — unpublish/noindex instead.
- Do not change existing job URLs.
- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/06_fact_checks/batch2/result.json; evidence/06_fact_checks/batch3/result.json; evidence/05_rules/rules.json JOBPOSTING-MISSING-OPEN`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
