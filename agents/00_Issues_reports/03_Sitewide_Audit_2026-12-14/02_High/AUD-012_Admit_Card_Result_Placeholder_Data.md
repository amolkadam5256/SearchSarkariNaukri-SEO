# AUD-012 — Admit-card and result pages use placeholder dates, homepage links and stale or unnamed records

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **High** |
| Category | Content accuracy / exam updates |
| Owner | Content team + developer |
| Dependency | Content team; data model may need exam-stage fields |
| Plan phase | Week 1–2 |

## 1. Problem (plain words)

Admit-card and result pages show 'Exam date: Recently updated' instead of a date (also in FAQPage), link to official homepages instead of the actual notice, keep past admit cards 'out', duplicate one record four times and some results never name the exam.

## 2. Where / how many

14 admit-card and 38 result pages; e.g. /admit-cards/25, /32, /120, /136 (four pages for one MPSC Rajyaseva 2025 admit card, exam held 9 Nov 2025, still 'out'); /results/129 and /135 never name the exam; /results/13 date probably wrong; /admit-cards/130 wrong issuer (SSC instead of CAPF/CRPF for PET/PST).

## 3. Evidence from the audit

13 of 14 official admit-card links are bare homepages; ssc.nic.in links do not connect (SSC moved to ssc.gov.in). /results/11 (SSC CGL) is the model: exact official PDF, all facts confirmed.

## 4. Root cause

Data model has no required exam/stage/date/deep-link fields; template prints placeholders.

## 5. How to fix — step by step

1. Developer: add required fields to `admit_cards_results`: exam_name, exam_stage (Prelims/Mains/PET/Skill/Interview/Final), exam_year, exam_date (or date range), conducting_body, official_notice_url (deep link), status (upcoming/out/archived).
2. Block publishing when any required field is empty. Remove the 'Recently updated' placeholder from the template and FAQPage.
3. Auto-archive admit cards when exam_date has passed (status = archived, label 'Exam held on <date>').
4. Content team: fix /admit-cards/25, /32, /120, /136 — merge into one record (keep the most complete, mark others duplicate) and archive (exam held 9 Nov 2025).
5. Name the exam on /results/129 and /135; verify /results/13 date; fix /admit-cards/130 issuer (PET/PST by CAPFs, CRPF nodal).
6. Replace every ssc.nic.in link with the matching ssc.gov.in link (DB search-and-replace after checking each target).
7. Replace homepage links with the exact notice/PDF/login page; use /results/11 as the template.

## 6. Example (adapt to the real code — not tested against the live source)

```sql
SELECT id, title FROM admit_cards_results WHERE official_link LIKE '%ssc.nic.in%';
-- after checking each target page:
UPDATE admit_cards_results SET official_link = REPLACE(official_link,'ssc.nic.in','ssc.gov.in') WHERE official_link LIKE '%ssc.nic.in%';
```

## 7. Acceptance tests (Pass 2 recheck)

- [ ] 0 pages with 'Recently updated' as a date.
- [ ] 0 bare-homepage official links on admit-card/result pages.
- [ ] 0 ssc.nic.in links.
- [ ] MPSC Rajyaseva 2025 duplicates merged and archived.

## 8. Do not

- Do not change existing URLs; merge via the duplicate flow.
- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/06_fact_checks/batch4/result.json; evidence/06_fact_checks/batch5/result.json`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
