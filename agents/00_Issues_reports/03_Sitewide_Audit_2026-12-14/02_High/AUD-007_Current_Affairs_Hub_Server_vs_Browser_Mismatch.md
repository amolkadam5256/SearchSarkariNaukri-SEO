# AUD-007 — /current-affairs shows crawlers a different page from what users see

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **High** |
| Category | Technical SEO / rendering parity |
| Owner | Developer |
| Dependency | Developer + SEO team (which page is wanted) |
| Plan phase | Week 1–2 |

## 1. Problem (plain words)

The server HTML of /current-affairs is 'Daily Current Affairs 2026 — GK for Sarkari Exams' but after JavaScript users see 'Community Feed — Latest Sarkari Naukri Videos & News' with H1 'Sarkari Naukri Feed'. Search engines and users see two different pages.

## 2. Where / how many

/current-affairs

## 3. Evidence from the audit

Server title 'Daily Current Affairs 2026 — GK for Sarkari Exams', H1 'Daily Current Affairs 2026'. After JS: title 'Community Feed — Latest Sarkari Naukri Videos & News', H1 'Sarkari Naukri Feed', different description.

## 4. Root cause

Prerender template and React route render different components for the same URL.

## 5. How to fix — step by step

1. SEO team decides the single purpose of /current-affairs. Recommended: a daily current-affairs hub listing the site's own dated, sourced current-affairs articles (AUD-006, AUD-016).
2. If the community feed is still wanted, move it to its own URL (e.g. /feed) — new URL only, noindex if it is third-party content.
3. Make the prerender and the React page use the same title, description, H1 and main content for /current-affairs (one metadata builder shared by both — see AUD-020).
4. List and link the published /current-affairs/<slug> articles on the hub.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] Server title/H1/description = browser title/H1/description on /current-affairs.
- [ ] Hub links to the current-affairs articles.

## 8. Do not

- Do not change the /current-affairs URL.
- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/08_browser/browser_results.jsonl (/current-affairs)`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
