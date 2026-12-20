# AUD-016 — The 'Daily Current Affairs' page shows nine-month-old, unsourced items, some doubtful

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **High** |
| Category | Content accuracy / current affairs |
| Owner | Content team |
| Dependency | Content team |
| Plan phase | Week 1–2 |

## 1. Problem (plain words)

/current-affairs shows 22 items under a 'Daily' heading, all dated March 2026, with no sources; some are factually doubtful (e.g. 'India Elected to UN Security Council for 2027-28', 'Repo Rate Unchanged at 6.25%').

## 2. Where / how many

/current-affairs (server HTML).

## 3. Evidence from the audit

22 items, all March 2026, no sources.

## 4. Root cause

Seed/sample items never replaced.

## 5. How to fix — step by step

1. Remove the 22 seed items now (or hide the block) — they are stale and unverified.
2. Replace with dated, sourced items. Each item: date, 2–4 line summary, exam relevance, source link (PIB, RBI, official ministry/press release).
3. Verify every fact against the official source before publishing; second-person check.
4. Link each item to its full /current-affairs/<slug> article (after AUD-006).
5. If daily updates cannot be maintained, rename the heading (no 'Daily') and show the real update date.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] No March 2026 seed items on /current-affairs.
- [ ] Every item has a date and an official source link.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/07_content_review/result_R1.json (page 038)`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
