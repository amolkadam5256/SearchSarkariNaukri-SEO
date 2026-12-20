# AUD-011 — Manually entered job pages contain factual errors

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **High** |
| Category | Content accuracy / jobs |
| Owner | Content team |
| Dependency | Content team |
| Plan phase | Week 1–2 |

## 1. Problem (plain words)

Hand-entered job records also contain wrong facts: wrong post counts, wrong selection process and wrong posting place (also wrong in JobPosting schema).

## 2. Where / how many

RIMS Imphal (one 48-post notice split into 13 department pages each saying '48 Posts'); Punjab & Sind Bank (selection 'interview' only); BEL (posting 'Ghaziabad').

## 3. Evidence from the audit

RIMS notice: one '48' cell spans all 13 departments. P&SB notice: 'Written Test • Short-listing • Personal Interview'. BEL advertisement: posting 'Anywhere in India such as J&K, Shillong, Port Blair, Leh…' (also wrong in JobPosting jobLocation).

## 4. Root cause

No second-person check before publishing; one notice split into many pages with the total repeated.

## 5. How to fix — step by step

1. RIMS Imphal (e.g. –9988 PMR, –9985 Nephrology and the other 11 department pages): write '48 posts in total across 13 departments (no department-wise split in the notice)' and fix the application mode to the notice wording. Preferred: one record for the notice listing all 13 departments; the others marked duplicate (keep URLs, redirect via the existing duplicate flow).
2. Punjab & Sind Bank Chief Manager CA (–9653): selection = Written Test (100 Qs / 100 marks, 105 min), short-listing, personal interview — copy from the notice.
3. BEL Trainee Officer-I HR (–10149): posting = 'Anywhere in India' with the notice examples; fix JobPosting `jobLocation` (use multiple locations or country-level `applicantLocationRequirements` as appropriate).
4. Create a publish checklist (post count, selection, location, mode, last date, notice link) and require a second person to tick it.
5. Never split one notice into per-department pages that each repeat the total.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] The three records match their notices in visible text and JobPosting.
- [ ] Checklist in use (sample 5 new records).

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/06_fact_checks/batch1/result.json`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
