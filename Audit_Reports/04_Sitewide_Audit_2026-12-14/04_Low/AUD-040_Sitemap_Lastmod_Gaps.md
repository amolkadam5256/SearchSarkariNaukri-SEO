# AUD-040 — Sitemap metadata gaps

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Low** |
| Category | Sitemaps |
| Owner | Developer |
| Dependency | Developer |
| Plan phase | Ongoing |

## 1. Problem (plain words)

7 of 13 child sitemaps have no lastmod; the sitemap index has none; sitemap-districts has 1 of 22.

## 2. Where / how many

sitemap.xml (index), sitemap-cross-filter, -departments, -exams, -images, -locations, -qualifications; -districts 1/22; -static 20/44.

## 3. Evidence from the audit

Sitemap validation 14 Dec (all files parse, correct namespace).

## 4. Root cause

lastmod not emitted for hub pages.

## 5. How to fix — step by step

1. Emit lastmod from REAL content changes: for hubs use the latest `updated_at` of the listings they show (or of their evergreen copy); for exams the page's verified_at.
2. Add lastmod to each <sitemap> entry in the index = max lastmod of that child.
3. Never set lastmod to 'now' on every request.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] All 13 child sitemaps and the index have lastmod.
- [ ] lastmod values change only when content changes.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/04_sitemaps/sitemap_validation.txt`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
