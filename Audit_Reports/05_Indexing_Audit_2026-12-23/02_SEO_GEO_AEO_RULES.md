# SEO, AEO and GEO rules

Apply to every new page and release. "Google" marks rules taken from Google's documentation; "Team" marks our own standard.

## 1. Pick one job for each tool

| You want to… | Use | Never |
| --- | --- | --- |
| Keep a page out of Google | `noindex`, page crawlable | `noindex` + robots.txt block |
| Merge duplicate URLs | 301, or canonical if both must stay | robots.txt |
| Stop crawling of endpoints with no search value | robots.txt | Use it to hide private data |
| Protect private data | Login | robots.txt or `noindex` |
| Remove a page for good | 404 or 410 | Redirect to homepage |

## 2. Technical SEO

1. (Google) A canonical points to a 200, indexable page. Indexable pages have a self-canonical.
2. (Team) Sitemaps contain only 200, indexable, self-canonical URLs, with a true `lastmod`.
3. (Google) Each pagination page has its own URL, content and canonical. Page 2 never uses page 1 as canonical.
4. (Team) Internal links go to the final URL: no redirects, searches, filters or tracking parameters.
5. (Team) Every indexable page has at least one normal `<a href>` link from a relevant page.
6. (Team) Server HTML and browser content show the same title, H1, canonical, robots tag and main text.
7. (Team) One notice = one job page; one document = one file URL.

## 3. Content and on-page SEO

1. One main search intent per page, with a unique title, description and H1.
2. Job pages show: organisation, posts, eligibility, age, fee, key dates, how to apply, official source and last-checked date.
3. Facts come from the official notice, never from another job site.
4. A location or qualification page is indexable only when it has relevant jobs and useful text of its own.
5. Mark closed jobs clearly. JobPosting schema must match the visible page and must not show a closed job as open.

## 4. AEO — answer engines

1. Answer the main question in the first 40–60 words. (Team)
2. Use question headings where people really ask them, with a direct answer below.
3. Put dates, fees and eligibility in HTML tables, not only in images or PDFs.
4. Use FAQ schema only for real, visible questions and answers.

## 5. GEO — AI search

1. (Google) AI Overviews and AI Mode need no special schema or AI file. Normal SEO applies.
2. (Google) Google Search does not use `llms.txt`. The current file is harmless; do not spend more time on it for Google.
3. (Team) Make facts easy to quote: clear sentence, number, date, official source.
4. (Team) Show who runs the site, who checks the facts, and how to report an error.
5. (Team) Do not block search crawlers by accident. Review robots.txt at every release.

## 6. Release checklist

- [ ] `python3 check_indexing.py` passes
- [ ] No sitemap URL is noindexed, redirected, blocked or 404
- [ ] No canonical points to a noindexed page
- [ ] robots.txt change approved by the SEO lead
- [ ] Search Console Page indexing checked weekly for 4 weeks

## Sources

- [Block indexing with noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
- [robots.txt specification](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt)
- [Consolidate duplicate URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- [Redirects and Google Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects)
- [Pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading)
- [AI features and your website](https://developers.google.com/search/docs/appearance/ai-features)
