# Discovery and baseline

[Developer index](README.md) · [Master plan](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md) · [Task tracker](10_TASK_TRACKER.md)

Plan references · [3. Existing page audit](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#3-existing-page-audit) · [4. Problem and opportunity analysis](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#4-problem-and-opportunity-analysis) · [16. Competitor analysis](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#16-competitor-analysis)

## A1 · Complete before implementation

Use a read-only snapshot. Capture the same timestamp, locale and publication version across each comparison. Store evidence in the team's approved location and remove personal data.

|Trace|Record the actual location and behavior|
|---|---|
|GET /results|Router, prerender loader, page size, cache key, head generator|
|Browser load|Initial state, request URL, default sort, client-side slicing, locale source|
|Detail|Numeric route matcher, missing record response, canonical builder|
|Publishing|Editor validation, model relations, transaction, cache purge, sitemap job|
|Operations|Build and test commands, staging URL, release flag, backup and restore owner|

Extract unique detail hrefs from the primary list, excluding recommendations. Compare ordered rows per page, then union across pagination. Compare sitemap membership separately against indexable owners. Recheck IDs 18, 42, 45, 115, 127, 129, 134 and 135. Never restore an ID just because it appeared in the historical snapshot.

Record each discrepancy as ID, initial position, hydrated position, sitemap presence, publication state, cause, action and retest. Inspect query limits, locale filters and stale caches independently. A changed live total is acceptable when every difference has evidence.
