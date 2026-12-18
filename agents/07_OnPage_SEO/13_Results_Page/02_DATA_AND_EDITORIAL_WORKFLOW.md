# Record verification and publishing

[Developer index](README.md) · [Master plan](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md) · [Task tracker](10_TASK_TRACKER.md)

Plan references · [10. Individual result page template](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#10-individual-result-page-template) · [12. Database and dynamic content](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#12-database-and-dynamic-content) · [15. Content strategy](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#15-content-strategy)

## A2–A3 · Editorial and backend contract

Use one ledger row per notice version. Capture stable ID, advertisement, cycle, stage, unit, list type, source reference, final host, evidence date, reviewer, disposition and surviving URL. Keep the editorial export private.

1. Compare Rajyaseva 112/97/9 and 111/52/23 within their respective cycles. Compare SBI CBO 116/55 separately. Match source documents before changing any IDs.
2. An unchanged source import must preserve timestamps and emit no notification. A correction creates a new immutable version linked to its predecessor. Reject edits based on an outdated version and reload the current record.
3. Validate submitted sources on the server. Restrict retrieval to approved public authority hosts, recheck redirects, enforce timeout and size limits, reject unexpected media types and require editorial content review. A login page is never a PDF.
4. Commit the reviewed version and current pointer together. Trigger cache and sitemap refresh after commit. Retry failed refreshes by version without repeating alerts. Suppress external delivery in staging.
5. On withdrawal, remove active actions and totals, keep a dated explanation where useful and re-evaluate index eligibility. Preserve historical references.

## Migration gate

Map each field to an existing column, derived value or documented gap. For approved additions use nullable fields first, batch a restartable backfill, compare null counts and foreign keys, then switch reads behind a flag. Test rollback with a corrected record created after the snapshot. Avoid restoring stale content over that correction.
