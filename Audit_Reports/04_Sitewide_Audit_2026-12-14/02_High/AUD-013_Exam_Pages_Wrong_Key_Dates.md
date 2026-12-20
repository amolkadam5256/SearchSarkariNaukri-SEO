# AUD-013 — Exam pages show other exams' past dates and miss their own current cycle

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **High** |
| Category | Content freshness / exams |
| Owner | Content team + developer |
| Dependency | Content team |
| Plan phase | Week 1–2 |

## 1. Problem (plain words)

Exam pages' Key Dates list other exams' past dates and do not show the exam's own current cycle. No exam page shows a last-updated date.

## 2. Where / how many

/exams/ssc-cpo, /exams/upsc-nda-na, /exams/ibps-po-clerk, /exams/mpsc-group-c, /exams/mpsc-rajyaseva (5 of 5 sampled).

## 3. Evidence from the audit

SSC CPO page never shows the CPO 2026 cycle (notice 10 Sep, exam 23–28 Nov, 1,871 vacancies) — Key Dates are 8 other SSC exams, all past. NDA page title says 2026 while the open cycle is 2027; its vacancy list repeats the same notification 3 times.

## 4. Root cause

Key Dates pulled from a body-level calendar (all SSC exams) instead of the page's own exam; no freshness process.

## 5. How to fix — step by step

1. Developer: filter Key Dates by the page's own exam id (not by conducting body). Show current cycle + next cycle only.
2. Each Key Date row needs: event, date, source link (official notice).
3. De-duplicate the vacancy/notification list on exam pages (one row per notification).
4. Show 'Last verified: <date>' on each exam page (see AUD-029).
5. Content team: fill current cycles — SSC CPO 2026 (notice 10.09.2026, exam 23–28 Nov 2026, 1,871 vacancies), NDA & NA (I) 2027, IBPS, MPSC Group C, MPSC Rajyaseva — from official notices.
6. Set a review cadence: update the exam page within 48 h of each new notice / date change.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] Each sampled exam page shows its own current cycle with sources.
- [ ] No other exam's dates in Key Dates.
- [ ] Last-verified date visible.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/06_fact_checks/batch6/result.json`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
