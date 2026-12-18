# Listing and search contract

[Developer index](README.md) · [Master plan](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md) · [Task tracker](10_TASK_TRACKER.md)

Plan references · [9. Complete UI/UX specification](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#9-complete-uiux-specification) · [11. URL architecture](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#11-url-architecture) · [12. Database and dynamic content](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#12-database-and-dynamic-content)

## A3, B2 · Adapt to the existing endpoint

The following describes behavior, without assuming an API route or framework. Keep existing consumers compatible.

|Input|Rule|
|---|---|
|locale, authority, category, state, stage, status|Validate controlled values. Omitted means unrestricted within the active locale. Deduplicate repeated selections.|
|year|Match recruitment cycle. Keep declaration-year archive filters separate.|
|page, sort|Use positive integer pages and approved sort names. Default page 1. Reject malformed values before querying.|
|query|Trim and normalize. Propose a 100-character cap and reject longer input with a helpful message. Keep text out of URLs, logs and third-party telemetry.|

Return a stable snapshot identifier, ordered items, matched total, page, page size, available facets and global summary counts. Each item needs a stable ID, canonical path, display fields, typed date values and reviewed actions. Return null for unknown values. Never serialize reviewer notes or credentials.

Apply visibility and locale first, then search and facets, then stable sort and finally pagination. Sort ties by stable ID. Use the same query for initial HTML and browser navigation. Key public caches by locale, page, normalized facets, sort and version. Do not share private search responses.

## Contract tests

- Seed 38 synthetic rows. With a page size of 20, page two contains 18 distinct records. Zero overlap, 38 in union. Test 0, 1, 20, 21 and 40 rows too.
- Search for an item originally on page two while viewing page one. It must appear immediately. A changed facet resets pagination.
- Return an empty successful search with a clear reset. An unavailable service returns an error with retry. A nonexistent public pagination path returns 404.
- Delay request A until after B. Only B may update results, counts or announcements. Back restores the selected controls and focus.
