# 02 · Reports: Search Console + GA4

Numbers from the **Search Console API** and **GA4 Data API** only, never copied from a signed-in browser.

| Folder / file | What | Written by |
|---|---|---|
| `daily/YYYY-MM-DD.md` | Daily live check: every sitemap URL as Googlebot, watchlist, new problems | 9 AM daily task (`../../Audit_Reports/06_GSC_Errors_and_Tracking_2026-12-29/daily_check.py`) |
| `DAILY_REPORT_LOG.csv` | One row per day: totals + clicks/impressions/CTR/position when the API ran | same task |
| `api/` | GSC queries/pages/dates + GA4 channels/events (MD + CSV) | `../../Audit_Reports/07_GEO_Strategy_and_API_Reporting_2026-12-30/run_api_report.sh` (needs the key file outside the repo) |
| `monthly/YYYY-MM.md` | Month summary: KPIs vs previous month, fixes that went live, next actions | written by hand from `api/` + `daily/` |

The monthly report uses the KPI list in `../../Audit_Reports/07_GEO_Strategy_and_API_Reporting_2026-12-30/05_KPI_Report_SSN.csv`.
