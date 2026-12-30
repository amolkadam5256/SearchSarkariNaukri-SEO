# GEO-05. Entity identity is not consistent (duplicate Organization; no shared @id)

**Priority:** Medium · **Module:** Entity optimization · **Owner:** Developer · **Status:** Open · **Retest:** after deploy

## Evidence (30 Dec 2026)
`/department/maharashtra-police` outputs two Organization blocks (SSN plus the department), without `@id`. The homepage Organization has no `@id` to reuse.

## Why it matters
Engines connect facts about a brand through one stable entity. Duplicates without ids blur which organisation publishes the page and which one recruits.

## Exact fix (code level)
1. One SSN entity sitewide, in `@graph`:
```json
{"@type":"Organization","@id":"https://www.searchsarkarinaukri.com/#org","name":"Search Sarkari Naukri","alternateName":"SSN","url":"https://www.searchsarkarinaukri.com/","logo":"https://www.searchsarkarinaukri.com/<logo>.png","sameAs":["<verified social profiles only>"]},
{"@type":"WebSite","@id":"https://www.searchsarkarinaukri.com/#site","url":"https://www.searchsarkarinaukri.com/","name":"Search Sarkari Naukri","publisher":{"@id":"https://www.searchsarkarinaukri.com/#org"},"inLanguage":["mr-IN","en-IN"]}
```
2. On every page, reference SSN by `{"@id":".../#org"}` instead of repeating it.
3. The recruiting department is a separate entity, used as `about` or `hiringOrganization`, with its own official `sameAs`.
4. Use the same name, logo and description on Google Business Profile, Facebook, Instagram, YouTube and WhatsApp channel.

## Acceptance test
Schema validator: one Organization with `@id` per page; no duplicate SSN blocks.

## Rollback
Revert the template/route change; no data is deleted.
