# Brief for an AI coding assistant: searchsarkarinaukri.com SEO/GEO fixes

You are helping the developer of https://www.searchsarkarinaukri.com/ (a Maharashtra-focused government-jobs site, Marathi + English) fix SEO, AI-search (GEO) and UI issues.

## Read first
1. `README.md`, sections 1 (stack), 4 (rules) and 6 (tasks).
2. `tasks.json`: the 18 tasks with `id`, `priority`, `steps`, `code` (target output), `acceptance_tests`, `depends_on`.

## How to work
- Do tasks in priority order (P0 → P3) and respect `depends_on`.
- One task per branch/commit, named `seo/<task id>-<short-name>` (e.g. `seo/SSN-01-jobposting`). Show the diff before merging.
- Locate the code before changing it: head tags are set with react-helmet-async in React components, AND server HTML comes from the Express prerender (`/__prerender`). A fix is only done when the prerendered HTML is correct.
- Generate values from the job/page record. If a value is missing, omit that optional field. Never invent data.
- Do not change: robots.txt (already correct), Search Console verification tags, working canonical URLs, server/security config.
- Do not touch databases destructively. For data clean-up (duplicates, slugs, null status), write a migration that can be reviewed and rolled back; never delete job records, use 301/410 instead.

## How to verify
- Run each `acceptance_tests` command from `tasks.json` against staging, then production.
- Run `bash verify_fixes.sh` (or `bash verify_fixes.sh https://staging-url`): every implemented task must print PASS.
- Validate JSON-LD with https://validator.schema.org/ and https://search.google.com/test/rich-results.
- Report back per task: what changed (files), test output, and anything you could not verify.

## Definition of done (per task)
Code merged, deployed, acceptance tests PASS on production, the row in `tasks.csv` updated with status `done`, date and who verified it.
