# Audit Reports — SearchSarkariNaukri

> **Developer start point:** [`../Developer_Handoff_2026-12-30/`](../Developer_Handoff_2026-12-30/README.md) combines the open tasks from audits 04–07 into one prioritised list (18 tasks) with a to-do checklist and a verify script.

All audit reports for https://www.searchsarkarinaukri.com/ in one place, oldest first. **The latest audit is 05 (23 Dec 2026, indexing).** Audit 04 (14 Dec 2026) is still the main sitewide fix plan.

| # | Audit | Date | What it contains | Start here |
| --- | --- | --- | --- | --- |
| 01 | [Full SEO / AEO / GEO audit](01_SEO_Audit_Review_2026-08-25/) | 25 Aug 2026 | 13 specialist reports (technical, on-page, sitemap, schema, media, performance, AEO, GEO, E-E-A-T, off-page, hreflang, accessibility, analytics), raw crawl data, screenshots, developer remediation report | [00-EXECUTIVE-SUMMARY-REPORT.md](01_SEO_Audit_Review_2026-08-25/outputs/final-reports/00-EXECUTIVE-SUMMARY-REPORT.md) |
| 02 | [Regression + competitor audit](02_SEO_Audit_Review_2026-09-29/) | 29 Sep 2026 | Live regressions (sitemap 500, wrong job slugs, JobPosting, 404 jobs), MySarkariNaukri competitor audit, fix tracker, live regression check script | [COMPLETE_SEO_GEO_AEO_AUDIT_AND_FIX_PLAN.md](02_SEO_Audit_Review_2026-09-29/COMPLETE_SEO_GEO_AEO_AUDIT_AND_FIX_PLAN.md) |
| 03 | [Post-release audit](03_Post_Release_Audit_2026-09-30/) | 30 Sep 2026 | Live verification of the 30 Sep release, remaining backlog, developer pending-work instructions | [00_LIVE_RELEASE_VERIFICATION_AUDIT.md](03_Post_Release_Audit_2026-09-30/00_LIVE_RELEASE_VERIFICATION_AUDIT.md) |
| 04 | [Complete sitewide audit — SEO & UI fix plan](04_Sitewide_Audit_2026-12-14/) | 14 Dec 2026 | 37 SEO & UI findings, one step-by-step fix file each (3 Critical, 12 High, 15 Medium, 7 Low), fix tracker, team share message | [00_MASTER_INDEX.md](04_Sitewide_Audit_2026-12-14/00_MASTER_INDEX.md) |
| 05 | [Indexing audit — Search Console errors](05_Indexing_Audit_2026-12-23/) | 23 Dec 2026 | 12 indexing findings, corrected robots.txt, developer steps, SEO/AEO/GEO rules, test script, URL evidence | [00_MASTER_INDEX.md](05_Indexing_Audit_2026-12-23/00_MASTER_INDEX.md) |
| 06 | [GSC page errors, team audit review, tracking setup](06_GSC_Errors_and_Tracking_2026-12-29/) | 29 Dec 2026 | Live check of GSC error URLs (2 new bugs), review of team "PARTIALLY READY" audit, MCP connector status sheet | [00_MASTER_INDEX.md](06_GSC_Errors_and_Tracking_2026-12-29/00_MASTER_INDEX.md) |
| 07 | [GEO strategy, AI visibility, API reporting](07_GEO_Strategy_and_API_Reporting_2026-12-30/) | 30 Dec 2026 | 16-query GEO strategy, search baseline (2/16), technical GEO check, 7 developer GEO fix guides, KPIs, GSC/GA4 API setup | [00_INDEX.md](07_GEO_Strategy_and_API_Reporting_2026-12-30/00_INDEX.md) |

## Kept outside this folder (on purpose)

| Location | Why it stays there |
| --- | --- |
| [`../00_Master_Docs/COMPLETE_SITEWIDE_AUDIT_PLAYBOOK.md`](../00_Master_Docs/COMPLETE_SITEWIDE_AUDIT_PLAYBOOK.md) | The playbook (method) used for the 14 Dec audit — a master document, not a report |
| [`../agents/07_OnPage_SEO/09_Sitewide_Audit/`](../agents/07_OnPage_SEO/09_Sitewide_Audit/) | Instructions and checklists for running a sitewide audit — not a report |
| [`../_Archive/Old_Issue_Reports_Jun-Aug_2026/01_audit/`](../_Archive/Old_Issue_Reports_Jun-Aug_2026/01_audit/) | The prompt and seed findings used to produce audit 01 — kept with the old issue history |
| [`../agents/00_Issues_reports/02_Issue_29_August/`](../agents/00_Issues_reports/02_Issue_29_August/) | Search Console and Bing error fixes (issue work, not an audit report) |
| `../_Archive/Audit_2026-12-14_Backend_API_Security_Out_of_SEO_Scope/` | 8 backend/security findings from audit 04 — **local only, not in GitHub** |
| `04_Sitewide_Audit_2026-12-14/00_Source_Audit_PDF/` | Original 14 Dec audit PDF — **local only, not in GitHub** (contains security details) |

## Rules when adding a new audit

1. New folder here: `NN_<Type>_Audit_YYYY-MM-DD/` (next number, date of the audit).
2. Put a `00_MASTER_INDEX.md` or `README.md` in it, and add one row to the table above.
3. Never put security details (open routes, vulnerabilities, personal data) in this repository — it is public.
