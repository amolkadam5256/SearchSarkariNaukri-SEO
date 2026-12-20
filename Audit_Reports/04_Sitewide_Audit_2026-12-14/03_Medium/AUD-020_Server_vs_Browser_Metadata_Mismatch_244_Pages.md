# AUD-020 — Search engines and users see different titles, descriptions or headings on 244 pages

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | Technical SEO / rendering parity |
| Owner | Developer |
| Dependency | Developer |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

On 244 pages the server HTML and the page after JavaScript have different titles, descriptions, H1s, schema or robots. Google renders JavaScript, so it may index either version.

## 2. Where / how many

All 39 exam hubs (title + H1 + description), 12 exam guides (title), 111 qualification × location pages (description), 14 district + 8 location pages, /blogs, /study-material, /quiz (H1 turns Marathi), 16 department pages (Organization schema twice), 14 news pages (headline shows '&amp;'), 6 account pages switch robots from 'noindex, nofollow' to 'index, follow' after JS.

## 3. Evidence from the audit

/exams/mpsc-rajyaseva server title 'MPSC Rajyaseva (State Services) 2026 — Syllabus, Pattern' vs rendered 'MPSC Rajyaseva (State Services) - Syllabus, Pattern'.

## 4. Root cause

Prerender (Express) and React (react-helmet-async) build metadata separately.

## 5. How to fix — step by step

1. Create ONE shared metadata builder per page type (e.g. `shared/seo/buildMeta.js`) used by BOTH the prerender and React Helmet: title, description, canonical, robots, H1 text, JSON-LD.
2. Exam hubs/guides, qualification × location, district, location: switch both sides to the shared builder.
3. Account/auth pages: React must keep `noindex, nofollow` after hydration (do not fall back to the default index robots).
4. Department pages: output Organization schema once (remove the duplicate added by React or by the prerender).
5. News pages: fix double HTML escaping in the H1 ('&amp;' shown) — escape once.
6. /quiz: keep the H1 language consistent with the server (or render the Marathi H1 on the server too).
7. Add an automated parity test: for a list of 30 URLs, compare server HTML title/description/H1/robots/canonical with Puppeteer-rendered values; fail the build on mismatch.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] Parity test passes for all templates.
- [ ] Account pages stay noindex after JS.
- [ ] One Organization schema on department pages.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/08_browser/browser_results.jsonl; data/browser_results.csv`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
