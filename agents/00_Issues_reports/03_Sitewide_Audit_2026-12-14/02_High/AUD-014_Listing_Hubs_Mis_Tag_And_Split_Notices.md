# AUD-014 — Listing hubs promise recruiters they do not show, split one notice into many cards and mis-tag jobs

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **High** |
| Category | Listings / relevance |
| Owner | Developer |
| Dependency | Developer + content team |
| Plan phase | Week 1–2 |

## 1. Problem (plain words)

Category, qualification, location and district hubs promise recruiters that are not listed, show one notice as many cards (one recruiter dominates the 30-card cap), mis-tag jobs, count listings as 'vacancies' and have no pagination.

## 2. Where / how many

Category (11), qualification (10), location (24 indexable), district and district × category pages.

## 3. Evidence from the audit

ECHS takes 18 of 30 cards on /category/central-government-jobs; ESIC medical faculty under Banking; 10th-pass hub lists ITI-only apprenticeships; 12th-pass hub lists UPSC CDS (needs a degree); /engineer-government-jobs and /engineering-government-jobs are the same list.

## 4. Root cause

Keyword-based tagging on raw text; qualification filter matches any qualification mentioned instead of the minimum; no grouping by notice; static titles/intros.

## 5. How to fix — step by step

1. Tag every job by MINIMUM qualification (a structured field), not by any qualification word in the notice.
2. Tag category by organisation type/role (structured), not keywords in free text.
3. Group cards by notice (organisation + advt no.): one card per notice showing 'N posts across M roles'.
4. Add pagination or a 'View all N' link when there are more than 30 notices.
5. Wording: 'N notices / N posts' computed from the same list shown — not 'N active vacancies'.
6. Generate title, meta description and intro from the recruiters actually listed (e.g. top 3 organisations), not a fixed list of SSC/RRB/SBI/MPSC.
7. Merge /engineering-government-jobs into /engineer-government-jobs with a 301 (pick the one with more links/traffic as the keeper; update internal links and sitemap).
8. Label apprenticeships as 'Apprenticeship' on cards.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] /category/central-government-jobs: no single notice takes more than 1 card.
- [ ] 10th-pass hub has no ITI-only jobs; 12th-pass hub has no degree-only exams.
- [ ] /engineering-government-jobs → 301.
- [ ] Titles mention only recruiters that are listed.

## 8. Do not

- Do not change hub URLs except the agreed 301 merge.
- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/07_content_review/result_R3.json; result_R4.json; result_R5.json`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
