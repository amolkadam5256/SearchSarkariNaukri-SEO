# AUD-043 — Year labels and calendar coverage need a rollover plan

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Low** |
| Category | Content / freshness |
| Owner | Content team |
| Dependency | Content team |
| Plan phase | Ongoing |

## 1. Problem (plain words)

Titles/H1s say '2026' across hubs; /exam-calendar is labelled 2026 in December with mostly 2027 events and no MPSC events after June 2026 (and no RRB/police events).

## 2. Where / how many

Hub titles/H1s/schema; /exam-calendar.

## 3. Evidence from the audit

Content review R1/R2.

## 4. Root cause

Year hard-coded; calendar not maintained.

## 5. How to fix — step by step

1. Make the year in templates a config value (or computed from the current exam cycle), not hard-coded.
2. Plan the 2027 rollover date (e.g. 15 Dec for job hubs, per-exam when the next cycle's notice is out) for titles, H1s and schema.
3. /exam-calendar: label '2026–27', fill MPSC events after June 2026, add RRB and police events, add an official link and last-updated date per event.
4. Don't change URLs that contain 2026; only visible text and metadata.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] Calendar shows sourced 2027 events incl. MPSC/RRB/police.
- [ ] Year labels updated on the agreed date.

## 8. Do not

- Do not change URLs containing the year.
- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/07_content_review/result_R1.json (exam calendar)`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
