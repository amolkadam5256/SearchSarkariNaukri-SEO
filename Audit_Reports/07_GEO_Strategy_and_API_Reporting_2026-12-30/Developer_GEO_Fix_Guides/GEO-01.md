# GEO-01. Marathi pages declare `lang="en-IN"`; no hreflang

**Priority:** High · **Module:** Technical GEO · **Owner:** Developer · **Status:** Open · **Retest:** after deploy

## Evidence (30 Dec 2026)
`/jobs/nalco-nalco-2026--11115`: `<html lang="en-IN">`, but the title and H1 are "NALCO भरती २०२७ — ५१ रिक्त जागांकरिता अर्ज सुरु". No `hreflang` on any sampled page.

## Why it matters
Search and AI engines use `lang` and `hreflang` to match a page to Marathi searches ("सरकारी नोकरी महाराष्ट्र"). The wrong language signal weakens the Marathi market, which is SSN's main audience.

## Exact fix (code level)
1. **Server prerender** (`/__prerender` in Express) and the client: set `<html lang>` from the page's content language, not from the UI default. Marathi content → `mr-IN`, English → `en-IN`.
2. If Marathi and English exist at different URLs (e.g. `?lang=en` or `/en/...`), output on **both** versions:
```html
<link rel="alternate" hreflang="mr-IN" href="https://www.searchsarkarinaukri.com/jobs/<slug>">
<link rel="alternate" hreflang="en-IN" href="https://www.searchsarkarinaukri.com/en/jobs/<slug>">
<link rel="alternate" hreflang="x-default" href="https://www.searchsarkarinaukri.com/jobs/<slug>">
```
If the language only switches on the client with the same URL, do **not** add hreflang. Set `lang` to the language of the server-rendered text.
3. `og:locale` must match (`mr_IN` / `en_IN`).
4. JSON-LD: add `"inLanguage":"mr-IN"` on WebPage/JobPosting for Marathi pages.

## Acceptance test
`curl -s -A Googlebot <marathi job URL> | grep -o '<html[^>]*lang="[^"]*"'` → `lang="mr-IN"`. hreflang pairs return each other (both URLs 200, self-referencing).

## Rollback
Revert the template/route change; no data is deleted.
