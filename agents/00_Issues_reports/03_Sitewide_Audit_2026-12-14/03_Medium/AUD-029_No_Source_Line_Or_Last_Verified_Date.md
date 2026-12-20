# AUD-029 — Job and exam pages show no source line or last-verified date

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | GEO / E-E-A-T |
| Owner | Content team |
| Dependency | Developer + content team |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

Job, exam, admit-card and result pages show no visible source or verification date. Official links are mostly homepages or self-hosted copies with raw file-name labels.

## 2. Where / how many

Job detail pages (manual + scraped), exam pages, admit-card/result pages.

## 3. Evidence from the audit

Fact-check sample: 'page_shows_updated_date: none' on every job page.

## 4. Root cause

No source/verified fields in the data model or template.

## 5. How to fix — step by step

1. Add fields: source_body, notice_no, notice_date, official_notice_url, verified_at, verified_by.
2. Show near the facts: `Source: <issuing body>, <notice no./date> — verified <date>` with a link to the official notice URL.
3. Keep the self-hosted PDF copy as a backup link labelled clearly (e.g. 'Notice PDF (copy)'), not the raw file name.
4. Add `dateModified` to schema only when content actually changes.
5. Make verification part of the publish checklist (AUD-010, AUD-011).

## 7. Acceptance tests (Pass 2 recheck)

- [ ] Every open job, exam, admit-card, result page shows a source + verified date.
- [ ] Official link goes to the notice, not a homepage.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`data/fact_checks.csv`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
