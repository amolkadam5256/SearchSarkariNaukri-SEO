# AUD-006 — Published current-affairs articles answer 404 to search engines

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **High** |
| Category | Technical SEO / indexing |
| Owner | Developer + SEO team |
| Dependency | SEO team decision on indexing |
| Plan phase | Week 1–2 |

## 1. Problem (plain words)

All 28 published /current-affairs/<slug> articles return HTTP 404 'Page Not Found' (noindex) in the server HTML, although users see the article after JavaScript. They are also in no sitemap.

## 2. Where / how many

All 28 published /current-affairs/<slug> articles.

## 3. Evidence from the audit

Server HTML: HTTP 404, 'Page Not Found', noindex. Browser render shows the article. Example: /current-affairs/gondpipri-seva-sankalp-abhiyan-launched (reproduced).

## 4. Root cause

The prerender has no `/current-affairs/:slug` handler (React route exists).

## 5. How to fix — step by step

1. SEO team decides: should current-affairs articles be indexed? (Recommended: index only original, dated, sourced articles; otherwise 200 + noindex.)
2. Developer: add a `/current-affairs/:slug` handler to the prerender that loads the published article from `current_affairs_articles` and renders full HTML: title, meta description, canonical, H1, article body, date, author/source, BreadcrumbList and Article/NewsArticle JSON-LD.
3. Unknown or unpublished slugs → 404 (unpublished/removed → 410).
4. If indexed: add a `sitemap-current-affairs.xml` (or add to sitemap-news.xml after AUD-008 is fixed) with real lastmod, and list it in sitemap.xml.
5. If not indexed: return 200 with `noindex, follow`.
6. Link the articles from /current-affairs (see AUD-007 and AUD-016).
7. Make sure the article detail API is not counting views from the prerender (bots) — or filter bot views.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] `curl -I https://www.searchsarkarinaukri.com/current-affairs/gondpipri-seva-sankalp-abhiyan-launched` → 200.
- [ ] Server HTML shows the same title/H1 as the browser.
- [ ] Robots value matches the SEO team's decision; articles in a sitemap if indexed.
- [ ] Lighthouse can now measure the article template.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`data/url_inventory.csv (family 'current-affairs article')`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
