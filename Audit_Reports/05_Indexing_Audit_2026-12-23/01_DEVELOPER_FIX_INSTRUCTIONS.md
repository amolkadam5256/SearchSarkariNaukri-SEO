# Developer fix instructions — Indexing Audit 23 Dec 2026

The code examples assume the Express prerender described in earlier audits. Adapt them; they have not been run against the live source. Test on a private copy, back up, release, then run `python3 check_indexing.py`.

## IDX-01 — Replace robots.txt (High)

robots.txt controls crawling, not indexing. If a page is blocked, Google cannot read its `noindex` and may still index the bare URL. [Google's guidance](https://developers.google.com/search/docs/crawling-indexing/block-indexing)

1. Deploy [`robots.txt`](robots.txt) from this folder.
2. Keep the existing `noindex` on `/jobs?search=…` and on all account pages. **Do not remove it.**
3. Keep `/api/` and `/admin/` blocked. robots.txt is not security; those routes must still require login.

| Removed rule | Why |
| --- | --- |
| `/*?search=`, `/*&search=` | Page has `noindex`; Google must be able to read it |
| `/*?q=`, `/*?category=`, `/*?utm_*` and `&` versions | Page has a canonical; Google must be able to read it |
| `/login`, `/register`, `/dashboard`, `/saved-jobs`, `/my-saved-jobs`, `/profile-setup`, `/preferences`, `/reminders` | All already send `noindex` in the page and the HTTP header |

It is safe to deploy this first. "Blocked by robots.txt" should fall while "noindex" and "Alternative page with proper canonical" rise. That is the expected result.

## IDX-02 — Stop blog tags creating search URLs (High)

1. Show blog tags as plain text, not links to `/blogs?search=…`.
2. For the few main categories, either build real pages such as `/blogs/category/career-guide` with their own title, intro and post list, or show them as plain text.
3. Send `noindex, follow` for any non-empty search:

```js
app.use((req, res, next) => {
  const s = req.query.search ?? req.query.q;
  if (typeof s === 'string' && s.trim()) res.set('X-Robots-Tag', 'noindex, follow');
  next();
});
```

Make the page's meta robots tag match the header. If nginx or the prerender serves the HTML, set it there.

4. On `/jobs` and `/state-government-jobs`, replace the 6 `/jobs?search=` links (University, Forest, Research, Revenue, Municipal, High Court) with real category pages where they exist.

URLs: [`evidence/internal_links_blocked_by_robots.csv`](evidence/internal_links_blocked_by_robots.csv)

## IDX-03 — Canonical must point to an indexable page (High)

`/jobs?category=ssc`, `upsc` and `mpsc` point to department pages that are `noindex`.

1. Correct the job matching on those department pages first (AUD-002 in the 14 Dec audit).
2. Then remove `noindex` from them.
3. Until then, set the canonical of these three URLs to `/jobs`.
4. Link menus and cards straight to the final page (for example `/category/police-jobs`), not to `/jobs?category=police`.

## IDX-04 — Store each PDF once (High)

Each job record uploads its own copy: one file has 27 copies.

1. On upload, calculate the file's SHA-256. If it already exists, reuse that URL.
2. For existing copies, keep one file, update the job records, and 301 the other copies to it. Do not delete files before the redirects work.
3. Send `X-Robots-Tag: noindex` on `/uploads/manual-jobs/*.pdf` so the job page ranks instead of the PDF. **Get SEO approval first**: check in Search Console whether any PDF gets clicks.

```nginx
location ~* ^/uploads/manual-jobs/.*\.pdf$ {
    add_header X-Robots-Tag "noindex" always;
    # repeat the existing security headers here: add_header replaces inherited ones
    # keep the existing root/proxy_pass settings for /uploads/
}
```

Files: [`evidence/pdf_files_uploaded_more_than_once.csv`](evidence/pdf_files_uploaded_more_than_once.csv)

## IDX-05 — Make blog pagination work in server HTML (Medium)

1. `/blogs?page=2` must return posts 51 onwards.
2. Its canonical must be itself (`/blogs?page=2`), with a unique title such as "… – Page 2". `/jobs?page=2` already does this correctly.
3. Add normal `<a href="/blogs?page=2">` links on `/blogs`.
4. Return 404 for pages past the end.
5. Check `/news?page=2` and `/results?page=2`: both also use the first page as canonical.

## IDX-06 — Redirect /index.html (Medium)

Match the visitor's original URL so the internal index file still works:

```nginx
if ($request_uri ~* "^/index\.html(\?.*)?$") { return 301 /$is_args$args; }
```

## IDX-07 — Improve weak pages (Medium, developer + content)

1. Add links to the 220 pages in [`evidence/sitemap_urls_without_internal_links.csv`](evidence/sitemap_urls_without_internal_links.csv) from related hubs, "similar jobs" and "related posts".
2. Merge the 15 job and result URLs in [`evidence/duplicate_titles_in_sitemap.csv`](evidence/duplicate_titles_in_sitemap.csv) if they are the same notice: keep the best page and 301 the others. Different posts need different titles.
3. For the 133 short job pages, add official facts: posts, eligibility, age, fee, dates, how to apply, source link. If the facts are not available, use `noindex` and remove the page from the sitemap.

## IDX-08 — Review noindexed pages (Medium, SEO)

1. Export the 2,564 URLs from Search Console and confirm each group is intentional.
2. Pages that should rank: fix the content, remove `noindex`, add to the sitemap.
3. Pages that should not rank: remove them from main menus.

List: [`evidence/noindexed_pages_linked_internally.csv`](evidence/noindexed_pages_linked_internally.csv)

## IDX-09 — Sort 404 and soft 404 URLs (Medium)

After export, handle each URL once:

| Case | Action |
| --- | --- |
| Moved or merged | 301 to the exact replacement |
| Closed job that is still useful | Keep 200, clearly mark as closed, remove from active lists |
| Permanently removed, no replacement | Keep 404 or 410 |
| Never existed | Keep 404 |

Never redirect all 404s to the homepage. Google treats that as a soft 404.

## IDX-10 — Clean up redirects (Low)

1. Update links to final URLs: `/districts/ahmednagar`, `/districts/aurangabad`, `/districts/osmanabad`, `/jobs-in-mumbai`, `/jobs-in-pune`, `/mbbs-medical-jobs-in-gujarat`.
2. Redirect `http://searchsarkarinaukri.com` straight to `https://www.` in one hop.
3. Export the 2 redirect error URLs and trace them with `curl -sIL <url>`.

## IDX-11 — Remove SearchAction (Low)

Delete `potentialAction` / `SearchAction` from the WebSite schema. Keep the rest. [Google's announcement](https://developers.google.com/search/blog/2024/10/sitelinks-search-box)

## IDX-12 — Accurate lastmod (Low)

Output the date the main content really changed. Do not use today's date for every URL.

## After release

1. Run `python3 check_indexing.py`. All checks should pass.
2. Search Console → Settings → robots.txt → request a recrawl.
3. URL Inspection → `https://www.searchsarkarinaukri.com/jobs?search=Forest` → Test live URL. Expected: crawl allowed, `noindex` detected.
4. Page indexing → "Indexed, though blocked by robots.txt" → Validate fix. Repeat for the other fixed reasons.
5. Compare the totals after 2 and 4 weeks. Google sets the timing.
