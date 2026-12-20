# AUD-022 — Job records without a last date stay 'open' indefinitely

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | Content / data |
| Owner | Content team |
| Dependency | Editor |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

66 public job records have no last date. 63 are indexable, 59 output JobPosting without validThrough, and some show as active on district hubs.

## 2. Where / how many

e.g. /jobs/government-job--1033 (index, follow); ids 4000–4003 Konkan Railway on district hubs.

## 3. Evidence from the audit

data/url_inventory.csv family 'job detail (no last date)'.

## 4. Root cause

last_date optional at import; open status never expires.

## 5. How to fix — step by step

1. Export the 66 records. For each: find the real last date from the notice and fill it, OR close the record (status closed → noindex, as other closed jobs).
2. Template rule: do not output JobPosting when validThrough is unknown.
3. Make last_date required for publishing (or allow an explicit 'Open until filled' type with an editor-set review date).
4. Exclude undated records from hub listings and counts.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] 0 indexable job pages without a last date.
- [ ] 0 JobPosting without validThrough.
- [ ] Konkan Railway 4000–4003 no longer on district hubs (unless dated).

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`data/url_inventory.csv (family 'job detail (no last date)')`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
