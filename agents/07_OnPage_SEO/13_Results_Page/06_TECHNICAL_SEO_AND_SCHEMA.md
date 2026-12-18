# Technical SEO delivery

[Developer index](README.md) · [Master plan](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md) · [Task tracker](10_TASK_TRACKER.md)

Plan references · [7. SEO metadata](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#7-seo-metadata) · [11. URL architecture](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#11-url-architecture) · [13. Technical SEO](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#13-technical-seo)

## C3 · Single publication policy

Derive status, canonical, index permission, sitemap eligibility and structured data from one route decision. Apply the same decision to HTTP headers, initial head, hydrated head and XML generation.

1. Inspect the raw response and hydrated DOM. Assert one title, one description, one H1 and the intended canonical count. Check the final destination after redirects. Reject stale metadata left by client navigation.
2. Build the breadcrumb graph from the visible trail. Build the list graph from the primary slice, excluding shortcuts and repeated highlights. Compare ordered canonical URLs, names and positions against rendered links. Use the framework's safe JSON serializer for embedded data.
3. Test the clean root, second page, query variant, translated detail, removed record and a temporary failure. Check both robots meta and X-Robots-Tag. Do not block crawlers from reading a noindex directive.
4. Parse all sitemap children. Reject duplicate locations, redirects, blocked paths, error responses, unpublished locales and date changes caused only by a routine verification.
5. Save validator results and crawl differences with the build. Check page titles and canonical after navigating from a detail back to the list without reloading.
