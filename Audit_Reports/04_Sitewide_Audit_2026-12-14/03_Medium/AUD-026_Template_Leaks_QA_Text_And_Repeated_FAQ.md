# AUD-026 — Template text leaks internal QA wording and repeats the same FAQ on hundreds of pages

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | Content / template |
| Owner | Developer |
| Dependency | Developer |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

All 432 district × category pages print an internal QA sentence and an identical 3-question FAQ (with FAQPage schema). Category, department and location FAQs are identical apart from the name. Typo 'Latest Central Government government jobs'.

## 2. Where / how many

/districts/*/* (432 pages), category, department and location templates.

## 3. Evidence from the audit

'Public content is checked for unsafe source references, blocked competitor terms and file exposure before publishing' printed on /districts/pune/central (reproduced).

## 4. Root cause

QA/internal note placed in the public template; generic FAQ template.

## 5. How to fix — step by step

1. Remove the QA sentence from the district × category template (search the frontend + prerender for 'unsafe source references').
2. Fix the typo 'Latest Central Government government jobs' in description and intro.
3. Fix the meta pluralisation bug ('1 active government job vacancies' → '1 active government job').
4. Fix the 'Ahmednagar' label (district renamed Ahilyanagar) where it still appears.
5. Drop FAQPage schema from template pages, or write page-type-specific FAQs with real, distinct answers.
6. Do not output FAQPage or ItemList schema on empty pages.
7. Use the Nandurbar empty state (fallback links to /jobs, /job-updates, /districts) on every empty page instead of 'No active jobs right now — check back soon.'

## 7. Acceptance tests (Pass 2 recheck)

- [ ] 0 pages contain 'unsafe source references'.
- [ ] 0 pages contain 'government government'.
- [ ] No FAQPage on empty pages.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/07_content_review/result_R5.json`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
