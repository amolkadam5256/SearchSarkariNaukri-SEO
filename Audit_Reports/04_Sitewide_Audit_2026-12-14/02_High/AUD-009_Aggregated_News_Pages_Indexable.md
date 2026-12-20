# AUD-009 — About 3,900 aggregated news pages are open to indexing

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **High** |
| Category | Content quality / index bloat |
| Owner | Developer + SEO team |
| Dependency | SEO team decision |
| Plan phase | Week 1–2 |

## 1. Problem (plain words)

Every active `job_news` row has an indexable /news/<id> page (3,904 on 14 Dec; ids up to 695,507). They are 80–100-word copies of Google News / third-party headlines, falsely labelled 'curated by the SearchSarkariNaukri editorial team', with duplicates and off-topic items. This is index bloat and a sitewide quality and copyright risk.

## 2. Where / how many

/news/<id> for every active job_news row (e.g. /news/633712, /news/441526, /news/37).

## 3. Evidence from the audit

20-page random sample all 200 + index; pages 80–100 words; 4 exact duplicates; attribution link is a Google News RSS redirect with '?oc=5'.

## 4. Root cause

Detail pages auto-generated for every feed item, with indexable robots and template text claiming editorial curation.

## 5. How to fix — step by step

1. SEO team approves the decision (recommended: noindex all job_news detail pages).
2. Developer: output `<meta name="robots" content="noindex, follow">` (server HTML AND after hydration) on all job_news /news/<id> pages.
3. Remove the false provenance text 'news summary curated by the SearchSarkariNaukri editorial team' and 'For the full official notification…' from feed items.
4. Link to the original publisher article directly (resolve the Google News redirect) and credit the publisher visibly, not only inside the H1.
5. Remove NewsArticle schema from these pages (or keep only if an original summary is written).
6. Keep /news as a list page that links out to publishers. Refocus it on recruitment news (filter out general/partisan items).
7. Optional later: stop generating detail pages for feed items at all; keep only list entries linking out.
8. If any items are kept indexable, require an original summary (≥150 words), exam relevance and a direct official link — editor-approved.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] /news/633712, /news/441526, /news/37: robots noindex in server HTML and after JS.
- [ ] No job_news URLs in any sitemap.
- [ ] No 'curated by the SearchSarkariNaukri editorial team' text on feed items.

## 8. Do not

- Do not delete the pages (noindex is enough; deletion needs owner approval).
- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/13_probes/job_news_sample_ids.txt; evidence/07_content_review/result_R2.json (news detail)`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
