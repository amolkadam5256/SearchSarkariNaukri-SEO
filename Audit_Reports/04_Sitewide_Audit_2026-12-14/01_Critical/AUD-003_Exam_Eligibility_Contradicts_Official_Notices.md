# AUD-003 — Exam pages state eligibility rules that contradict the official notices

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Critical** |
| Category | Content accuracy / eligibility |
| Owner | SEO / content team |
| Dependency | Content owner with access to the official notices (MPSC site needs a browser) |
| Plan phase | Now / Week 1–2 |

## 1. Problem (plain words)

Some exam pages tell candidates they are eligible when the official notice says they are not.

## 2. Where / how many

/exams/ibps-po-clerk (single 20–30 age band for PO and Clerk); /exams/upsc-nda-na (qualification '12th with Physics & Math'); /exams/mpsc-group-c (12th pass, 18–33 — secondary sources say degree and 19–38; official MPSC site not readable by tools).

## 3. Evidence from the audit

IBPS CSA-XVI notice: Clerk 'Minimum: 20 years Maximum: 28 years'. UPSC NDA & NA (I) 2027 notice: '12th Class pass with Physics, Chemistry and Mathematics'.

## 4. Root cause

Eligibility blocks written once and never checked against the current notice; no source or 'last verified' line.

## 5. How to fix — step by step

1. Fix /exams/ibps-po-clerk now: show separate age limits — PO 20–30, Clerk 20–28 (as per the current IBPS notice; re-read the notice before publishing). Update the FAQ and FAQPage schema too.
2. Fix /exams/upsc-nda-na now: Army wing = 12th pass (any stream); Air Force & Naval wings and Naval Academy = 12th pass with Physics, Chemistry and Mathematics. Copy the exact wording from the current UPSC notice. Update FAQ/FAQPage.
3. Open MPSC advertisement 124/2025 in a normal browser (mpsc.gov.in) and correct /exams/mpsc-group-c qualification and age (open/reserved categories) exactly as in the advertisement.
4. Add under every eligibility block: `Source: <body>, <notice no.> dated <date> — last verified <date>` with a link to the official notice PDF.
5. Review the eligibility blocks of all 53 exam pages against the latest notices. Use a sheet: exam | field | page value | notice value | notice link | verified by | date.
6. Have a second person check every change before publishing.
7. Set a review rule: when a new notice for an exam is released, its exam page is re-verified within 48 hours.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] /exams/ibps-po-clerk shows Clerk max age 28 and PO max age 30 (visible text and FAQPage).
- [ ] /exams/upsc-nda-na mentions Physics, Chemistry and Mathematics for AF/Navy.
- [ ] Every exam page shows a source + last-verified line.
- [ ] Review sheet completed for all 53 exam pages.

## 8. Do not

- Do not use aggregator sites as the source — only the issuing body's notice.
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
