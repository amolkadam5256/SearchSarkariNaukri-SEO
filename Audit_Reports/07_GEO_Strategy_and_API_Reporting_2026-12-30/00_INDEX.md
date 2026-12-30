# GEO strategy, AI visibility and API reporting (30 Dec 2026)

Site: https://www.searchsarkarinaukri.com/ · Standard: global skill `growthik-seo-geo-audit` + `geo-implementation-handbook`.
Data sources: curl as Googlebot/AI bots, Firecrawl search MCP. Search Console / GA4 data will come from the API (`run_api_report.sh`) once the service-account key is set up. No browser-session data is used in this folder.

## Verdict
SSN is technically open to AI crawlers (robots allows all AI bots, `llms.txt` present, full Open Graph). Search visibility outside the brand name is weak: **2 of 16** fixed queries. Main blockers: no JobPosting on new jobs, Marathi pages declared `en-IN`, noindexed Police/MPSC hubs, missing Talathi/ZP/Marathi hub pages, and no key events to prove leads.

## Files
| File | What |
|---|---|
| [01_GEO_Query_Strategy_SSN.md](01_GEO_Query_Strategy_SSN.md) | 16 fixed queries in 4 groups, the target page for each, and gaps |
| [02_Search_Visibility_Baseline_2026-12-30.csv](02_Search_Visibility_Baseline_2026-12-30.csv) | SSN position + top 5 domains per query (Firecrawl, India) |
| [03_AI_Visibility_Register.csv](03_AI_Visibility_Register.csv) | ChatGPT / AI Mode / Perplexity / Gemini register (to fill on each run) |
| [04_Technical_GEO_Check_2026-12-30.md](04_Technical_GEO_Check_2026-12-30.md) | 13 change-gate checks: 6 Pass, 7 Fix |
| [Developer_GEO_Fix_Guides/](Developer_GEO_Fix_Guides/00_INDEX.md) | GEO-01 to GEO-07, code-level fix + acceptance test each |
| [05_KPI_Report_SSN.csv](05_KPI_Report_SSN.csv) | GEO + SEO KPIs, cadence, baseline, target |
| [06_API_Setup_SSN.md](06_API_Setup_SSN.md) + `run_api_report.sh` | Search Console + GA4 by API (service account, read-only) |

## Competitors seen most (16 queries)
testbook.com 11 · freejobalert.com 6 · majhinaukri.in 6 · reddit.com 6 · mahasarkar.co.in 5 · quora.com 5. Official sites (mahapolice.gov.in, mpsc.gov.in) win "notification PDF" queries.

## Not done yet
- AI-answer engine run (ChatGPT, Google AI Mode, Perplexity, Gemini): no API or connector for them is connected. The register is ready.
- Search Console / GA4 API run: waiting for the service-account key (06).
