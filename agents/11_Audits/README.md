# 11 · Audits

Every new audit goes here, as one folder: `YYYY-MM-DD_Topic/` (e.g. `2027-01-15_Indexing_Recheck/`).

Each audit folder contains:
1. `00_INDEX.md`: scope, date, data sources (API / live curl / crawl), summary and table of issues
2. One fix guide per issue (template in `../README.md` §4) with a "Done when" test
3. Evidence files (CSV, exports) or links to `../00_Issues_reports/`
4. A tracker CSV if there are more than 5 issues

Issues the developer must fix are also added to `../12_Developer_Handoff/`.

Audits before 30 Dec 2026: `../../Audit_Reports/` ([index](../../Audit_Reports/00_AUDIT_INDEX.md)).
