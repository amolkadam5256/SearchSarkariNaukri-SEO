# AUD-045 — Blog tables break words mid-word on phones

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Low** |
| Category | Mobile UI |
| Owner | Developer |
| Dependency | Developer |
| Plan phase | Ongoing |

## 1. Problem (plain words)

Blog tables are `display:block` with `overflow-x:hidden` and cells `overflow-wrap:anywhere`, squeezing the first column to about 62 px at 390 px, so words break mid-word.

## 2. Where / how many

Blog posts with tables (e.g. /blogs/download-admit-card-exam-day-checklist, 6 tables).

## 3. Evidence from the audit

Reported in the 14 Dec release (SSN-SEO-Report-2026-12-14).

## 4. Root cause

Table CSS forces wrapping instead of horizontal scrolling.

## 5. How to fix — step by step

1. Wrap each table in a scroll container: `<div class="table-scroll" style="overflow-x:auto">`.
2. Table: `display:table; min-width: 100%`; cells: `overflow-wrap: normal; word-break: normal`; give the first column `min-width: 8rem`.
3. Add a small 'scroll →' hint on phones if the table is wider than the screen.
4. Check the 6 tables at 390 px.

## 6. Example (adapt to the real code — not tested against the live source)

```css
.prose .table-scroll { overflow-x: auto; -webkit-overflow-scrolling: touch; }
.prose table { display: table; min-width: 100%; }
.prose td, .prose th { overflow-wrap: normal; word-break: normal; }
.prose td:first-child, .prose th:first-child { min-width: 8rem; }
```

## 7. Acceptance tests (Pass 2 recheck)

- [ ] At 390 px, table words are not split mid-word; table scrolls sideways inside its box; page itself does not scroll sideways.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence PDF of the 14 Dec admit-card guide release (SSN-SEO-Report-2026-12-14)`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
