# GEO-04. High-intent department hubs are noindex

**Priority:** High · **Module:** Technical GEO · **Owner:** Developer · **Status:** Open · **Retest:** after deploy

## Evidence (30 Dec 2026)
`/department/maharashtra-police` and `/department/mpsc` → `noindex, follow` (30 Dec). Same as audit 06 [03_GSC-01](../../06_GSC_Errors_and_Tracking_2026-12-29/04_Fix_Plan_One_By_One/03_GSC-01.md).

## Why it matters
"Maharashtra Police Bharti" and "MPSC recruitment" are core queries. A noindex page can never be cited.

## Exact fix (code level)
Change the hub rule to `index` when the hub has ≥3 active jobs **or** an intro and FAQ. Add the hubs to `sitemap-departments.xml`. Add links to the official notification PDFs (mahapolice.gov.in, mpsc.gov.in) in a "Latest official notifications" table: this is what wins the "notification PDF" queries.

## Acceptance test
`curl -s -A Googlebot <hub> | grep robots` → `index`. The URL is in the sitemap. URL Inspection API → "URL is on Google" within 2 weeks.

## Rollback
Revert the template/route change; no data is deleted.
