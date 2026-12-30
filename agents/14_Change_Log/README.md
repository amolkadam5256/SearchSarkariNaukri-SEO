# 14 · Website change log

`CHANGE_LOG.csv` gets one row for **every change made on the live website** (code, content, robots, sitemap, schema, redirects, tracking), on the day it goes live.

Columns: `date, task_id, area, url_or_template, change, done_by, verified_how, result`

- `done_by`: Developer / Content team / Site owner
- `verified_how`: the test that was run (e.g. `verify_fixes.sh SSN-03 PASS`, `curl …`)
- `result`: PASS / FAIL / pending, plus what to check after 28 days

The change log lets a traffic or indexing change be matched to a date.
