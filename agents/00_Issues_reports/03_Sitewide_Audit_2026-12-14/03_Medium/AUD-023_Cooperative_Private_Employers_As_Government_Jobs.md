# AUD-023 — Co-operative and private-sector employers are shown as government jobs

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | Content / scope |
| Owner | SEO team |
| Dependency | SEO team decision |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

Co-operative banks and private employers are listed as 'Latest Government Jobs' on home, /jobs, district and category hubs.

## 2. Where / how many

At least 11 open records (e.g. Jalgaon Peoples Co-Op Bank, Pune Merchants Co-operative Bank, Akola Janata Commercial Co-op Bank, Jalna People's Co-Operative Bank).

## 3. Evidence from the audit

Content review + database scan of open records.

## 4. Root cause

No employer-type field; scope not defined.

## 5. How to fix — step by step

1. SEO team decides the editorial scope (recommended: government = central/state/PSU/local body/statutory; co-operative and private = separate label or excluded).
2. Developer: add `employer_type` (central, state, psu, local_body, statutory, cooperative, private) to jobs; back-fill open records.
3. Either exclude cooperative/private from 'government jobs' hubs and counts, or show a visible label 'Co-operative bank (not government)'.
4. Exclude them from district index-threshold counts (see AUD-026 / district notes).

## 7. Acceptance tests (Pass 2 recheck)

- [ ] No co-operative/private employer appears unlabelled under 'Government Jobs'.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/07_content_review/result_R1.json (home); result_R5.json`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
