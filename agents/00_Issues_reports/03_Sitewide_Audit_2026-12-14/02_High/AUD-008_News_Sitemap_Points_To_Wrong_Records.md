# AUD-008 — News sitemap points at the wrong records

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **High** |
| Category | Technical SEO / sitemaps |
| Owner | Developer |
| Dependency | Developer |
| Plan phase | Week 1–2 |

## 1. Problem (plain words)

sitemap-news.xml builds /news/{id} from the `news` table, but the page /news/{id} renders the `job_news` row with the same id. So every sitemap entry points to a different article, with lastmod dates from the wrong table.

## 2. Where / how many

sitemap-news.xml (23 URLs).

## 3. Evidence from the audit

Sitemap entry /news/24 = 'UPSC Civil Services (Preliminary) Examination 2026 e-Admit Card…' (news table) but the page shows '2 June Current Affairs: ZEE Network to telecast FIFA…' (job_news). lastmod Apr–May 2026 belong to the other table.

## 4. Root cause

Two tables (`news` and `job_news`) share the same /news/{id} URL pattern; sitemap and page read different tables.

## 5. How to fix — step by step

1. Decide which content owns /news/{id}. Because /news/{id} currently renders job_news, and AUD-009 recommends noindexing job_news pages, the clean option is:
2. Give the editorial `news` table its own URL pattern (e.g. /news/<slug>--<id> or /updates/<slug>) rendered from the `news` table, with a prerender handler.
3. Build sitemap-news.xml ONLY from that same table and URL pattern, with lastmod = that row's updated_at.
4. Do NOT list job_news /news/{id} pages in any sitemap (see AUD-009).
5. Keep existing /news/{id} URLs working as they are now (do not break inbound links).
6. Re-validate: for every sitemap entry, fetch the URL and check the page title equals the table row title.

## 6. Example (adapt to the real code — not tested against the live source)

```bash
# validation: every sitemap URL's <title> must match the news-table title
curl -s https://www.searchsarkarinaukri.com/sitemap-news.xml | grep -o '<loc>[^<]*' | sed 's/<loc>//' | while read u; do
  echo "$u | $(curl -s "$u" | grep -o '<title>[^<]*' | head -1)"; done
```

## 7. Acceptance tests (Pass 2 recheck)

- [ ] All sitemap-news.xml URLs render the record the sitemap was built from (title matches).
- [ ] lastmod comes from the same record.

## 8. Do not

- Do not change the URLs of existing job_news pages.
- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/04_sitemaps/raw/sitemap-news.xml; evidence/13_probes/news_tables_compare.txt`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
