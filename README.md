# SearchSarkariNaukri-SEO

SEO working repository for https://www.searchsarkarinaukri.com/

## Audit reports

All audits are in **[`Audit_Reports/`](Audit_Reports/00_AUDIT_INDEX.md)** — see [`00_AUDIT_INDEX.md`](Audit_Reports/00_AUDIT_INDEX.md). **Developer start point:** [`Developer_Handoff_2026-12-30/`](Developer_Handoff_2026-12-30/README.md) — all open SEO/GEO/UI tasks in one place ([to-do checklist](Developer_Handoff_2026-12-30/DEVELOPER_TODO.md)). Latest audits: [30 Dec GEO strategy](Audit_Reports/07_GEO_Strategy_and_API_Reporting_2026-12-30/00_INDEX.md) and [29 Dec Search Console errors](Audit_Reports/06_GSC_Errors_and_Tracking_2026-12-29/00_MASTER_INDEX.md); earlier: [23 Dec indexing audit](Audit_Reports/05_Indexing_Audit_2026-12-23/00_MASTER_INDEX.md). The main sitewide plan is the **14 Dec 2026 audit**: [SEO & UI fix plan](Audit_Reports/04_Sitewide_Audit_2026-12-14/00_MASTER_INDEX.md).

### 25 Aug 2026 full SEO / AEO / GEO audit — start here

| File | What it is |
| --- | --- |
| [`outputs/final-reports/00-EXECUTIVE-SUMMARY-REPORT.md`](Audit_Reports/01_SEO_Audit_Review_2026-08-25/outputs/final-reports/00-EXECUTIVE-SUMMARY-REPORT.md) | Executive summary across all 13 audit areas |
| [`outputs/final-reports/`](Audit_Reports/01_SEO_Audit_Review_2026-08-25/outputs/final-reports/) | The 13 specialist reports (technical, on-page, sitemap, schema, media, performance, AEO, GEO, E-E-A-T, off-page, hreflang, accessibility, analytics) |
| [`outputs/remediation/DEVELOPER-REMEDIATION-REPORT.md`](Audit_Reports/01_SEO_Audit_Review_2026-08-25/outputs/remediation/DEVELOPER-REMEDIATION-REPORT.md) | What the developers fixed, deployed and verified — and what is left for the SEO team |
| [`outputs/remediation/before-after-findings.csv`](Audit_Reports/01_SEO_Audit_Review_2026-08-25/outputs/remediation/before-after-findings.csv) | Finding-by-finding before/after status |
| [`outputs/raw-crawl-data/`](Audit_Reports/01_SEO_Audit_Review_2026-08-25/outputs/raw-crawl-data/) | Raw evidence: crawl exports, sitemap reconciliation, Lighthouse runs, HTTP captures |
| [`outputs/screenshots/`](Audit_Reports/01_SEO_Audit_Review_2026-08-25/outputs/screenshots/) | Rendered mobile/desktop evidence |

See that folder's [README](Audit_Reports/01_SEO_Audit_Review_2026-08-25/README.md) for scope, method, and the documented limitations.

## Repository layout

| Folder / file | What it holds |
| --- | --- |
| [`SEO_MASTER_CHECKLIST_AND_TRACKER.md`](SEO_MASTER_CHECKLIST_AND_TRACKER.md) | Master SEO checklist and tracker — links to every key file |
| [`Audit_Reports/`](Audit_Reports/00_AUDIT_INDEX.md) | All audit reports in date order: `01` 25 Aug 2026 full audit · `02` 29 Sep regression + competitor · `03` 30 Sep post-release · `04` 14 Dec sitewide audit (37 SEO & UI fixes) · `05` 23 Dec indexing audit · `06` 29 Dec Search Console errors + daily check · `07` **30 Dec GEO strategy + API reporting (latest)** |
| [`Developer_Handoff_2026-12-30/`](Developer_Handoff_2026-12-30/README.md) | **What the developer must do now:** 18 tasks, week-by-week checklist, AI-assistant brief, `tasks.json`, `verify_fixes.sh` |
| [`00_Master_Docs/`](00_Master_Docs/) | Sitewide audit playbook, developer share message, account setup guide, enterprise SEO documentation |
| [`agents/`](agents/README.md) | **Home for all new work (rule from 30 Dec 2026, see [`agents/README.md`](agents/README.md)).** Sections: `00` issue evidence, `01` account setup, `02` GSC/GA4 reports, `03` analytics & GTM, `04` technical SEO, `05` sitemap, `06` keywords, `07` on-page SEO, `08` press releases, `09` off-page SEO, `10` paid marketing, `11` audits, `12` developer handoff, `13` GEO/AI visibility, `14` website change log. Older list: `00` issue reports, `01` account setup, `03` analytics & GTM, `04` technical SEO, `05` sitemap, `06` keywords, `07` on-page SEO (pages + blogs), `08` press releases, `09` off-page SEO, `10` paid marketing |
| [`Report/`](Report/) | Client performance reports by month: `August/`, `September/`, `October/` |
| [`Data_Exports/`](Data_Exports/) | `01_Keyword_Research/` keyword spreadsheets; `02_Search_Console_Exports/` GSC exports |
| [`tools/`](tools/) | Helper scripts (blog package audit generator) |
| [`Media/`](Media/) | Video and creative assets (reel) |
| [`_Archive/`](_Archive/) | Kept, not in use: exact duplicate folders and Office lock files (`~$…`). Nothing here was deleted. |
