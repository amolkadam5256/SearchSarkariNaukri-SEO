# GEO-06. llms.txt is missing the Maharashtra hubs

**Priority:** Low · **Module:** Technical GEO · **Owner:** Developer · **Status:** Open · **Retest:** after deploy

## Evidence (30 Dec 2026)
`/llms.txt` (36 lines) lists core pages and exam guides (UPSC, MPSC Rajyaseva, SSC, banking, railway), but not the Maharashtra / Police / Talathi / ZP / district hubs.

## Why it matters
Optional file. Some AI tools read it to find key pages. It does not replace robots.txt or rankings.

## Exact fix (code level)
Add a "## Maharashtra recruitment hubs" section linking `/jobs-in-maharashtra`, `/department/maharashtra-police`, `/department/mpsc`, `/exams/talathi`, `/department/zilla-parishad`, `/districts`, `/eligibility-checker`. Update it whenever a hub is added.

## Acceptance test
`curl -s .../llms.txt | grep -c maharashtra` ≥ 3.

## Rollback
Revert the template/route change; no data is deleted.
