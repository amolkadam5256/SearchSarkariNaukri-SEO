# GEO-02. New job pages have no JobPosting schema

**Priority:** Critical · **Module:** Technical GEO · **Owner:** Developer · **Status:** Open · **Retest:** after deploy

## Evidence (30 Dec 2026)
See audit 06 [01_GSC-07](../../06_GSC_Errors_and_Tracking_2026-12-29/04_Fix_Plan_One_By_One/01_GSC-07.md): 200 of 814 sitemap jobs on 30 Dec, e.g. NALCO `--11115` has only Organization, WebSite and BreadcrumbList.

## Why it matters
JobPosting is the page-type schema for a job (handbook 10). Without it there is no Google for Jobs listing, and AI engines get fewer structured facts (dates, posts, location) to cite.

## Exact fix (code level)
Output on every active job (values from the record, never invented):
```json
{"@context":"https://schema.org","@type":"JobPosting",
 "title":"NALCO Non-Executive Recruitment 2027",
 "description":"<visible job summary HTML>",
 "datePosted":"2026-12-29","validThrough":"2027-01-19T23:59:59+05:30",
 "employmentType":"FULL_TIME","totalJobOpenings":51,
 "hiringOrganization":{"@type":"Organization","name":"National Aluminium Company Limited","sameAs":"<official site>"},
 "jobLocation":{"@type":"Place","address":{"@type":"PostalAddress","addressRegion":"Odisha","addressCountry":"IN"}},
 "directApply":false,"inLanguage":"mr-IN",
 "url":"https://www.searchsarkarinaukri.com/jobs/<slug>--<id>"}
```
Leave out only optional fields that are truly unknown. Closed jobs: remove the JobPosting (or `validThrough` in the past) and drop them from the sitemap. Re-render all jobs from ID 11000 onward.

## Acceptance test
Rich Results Test → "Job posting" valid on 5 new jobs. The daily report shows 0 "has no JobPosting schema" lines.

## Rollback
Revert the template/route change; no data is deleted.
