# AUD-024 — Important pages are orphaned or deep

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | Internal linking |
| Owner | Developer |
| Dependency | Developer |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

301 indexable pages have no internal link from any crawled page and 411 indexable pages are more than 4 clicks from home.

## 2. Where / how many

All 111 qualification × location pages, 57 blog articles, 57 undated + 36 open job pages, 23 news pages.

## 3. Evidence from the audit

Link graph from the crawl of 9,374 HTML pages (internal <a href> only).

## 4. Root cause

Parent hubs don't link to children; blog index paginates deep; listings cap at 30.

## 5. How to fix — step by step

1. Qualification hubs: add a 'By location' block linking to their qualification × location children (only those kept indexable after AUD-025).
2. Blogs: add category pages and 'Related posts' (3–5 contextual links) on every post; link blog posts from the matching hubs.
3. Listings: add pagination / 'view all' so open and closing-soon jobs stay reachable (AUD-014).
4. News pages: handled by AUD-009 (noindex) — no linking needed for job_news.
5. Re-crawl and confirm orphans < 20 and depth ≤ 4 for indexable pages.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] Orphan indexable pages < 20.
- [ ] No indexable page deeper than 4 clicks.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/05_rules/rules.json ORPHAN-INDEXABLE, DEPTH->4`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
