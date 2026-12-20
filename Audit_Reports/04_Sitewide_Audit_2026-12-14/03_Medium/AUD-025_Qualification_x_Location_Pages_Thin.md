# AUD-025 — Qualification × location pages are thin, orphaned and mis-tagged

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | Programmatic pages |
| Owner | SEO team + developer |
| Dependency | SEO team decision |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

The 111 qualification × location pages are mostly thin (3–12 cards, 38–70% template text), orphaned, show the same multi-site BHEL/HURL cards on every city, and promise 'eligibility, age, salary' that cards don't show.

## 2. Where / how many

111 pages in sitemap-cross-filter.xml.

## 3. Evidence from the audit

Content review (10 of 111): 7 of 10 have 3–12 cards and 38–70% template text.

## 4. Root cause

Pages generated for every combination regardless of inventory.

## 5. How to fix — step by step

1. SEO team approves a threshold rule (e.g. index only if ≥ 8 genuinely local, correctly tagged notices AND linked from parent hubs).
2. Developer: apply the rule automatically with hysteresis (e.g. index at ≥ 8, noindex below 5) so pages don't flip daily.
3. Pages below threshold: `noindex, follow` and remove from sitemap-cross-filter.xml (or 301 to the city/state hub — SEO team choice).
4. Fix location matching for multi-site jobs (BHEL/HURL): show them on a city page only if the notice names that city as a posting place.
5. Meta description: describe what is actually on the page.
6. Candidates worth keeping after tagging fixes: /mbbs-medical-jobs-in-maharashtra, /post-graduate-jobs-in-delhi.
7. Link kept pages from parent hubs (AUD-024).

## 7. Acceptance tests (Pass 2 recheck)

- [ ] Only pages meeting the threshold are indexable and in the sitemap.
- [ ] Kept pages have inbound links from parent hubs.

## 8. Do not

- Do not delete URLs; noindex or 301.
- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/07_content_review/result_R3.json`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
