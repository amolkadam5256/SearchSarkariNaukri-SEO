# Project rules: Search Sarkari Naukri SEO repo

Site: https://www.searchsarkarinaukri.com/ · This repo is **public** on GitHub.

1. **All new work goes in `agents/`**, in the section that matches it. Read [`agents/README.md`](agents/README.md) first; it is the routing table and the 6-step process for every website change. Do not add new folders at the repo root or in `Audit_Reports/` (both are kept for history).
2. Every website change, audit or report follows the global `growthik-seo-geo-audit` skill: an evidence-based fix guide with a code-level fix and a "Done when" test. Never just an audit list.
3. GSC/GA4 numbers come from the APIs (`run_api_report.sh` writes to `agents/02_Reports_GSC_GA4/api/`), never from a signed-in browser. Never invent numbers.
4. Developer packs go in `agents/12_Developer_Handoff/` and contain site content only: no agency or personal names, emails, keys or server details.
5. Every live-site change gets a row in `agents/14_Change_Log/CHANGE_LOG.csv`.
6. Never store secrets, key files, IPs or personal emails in this repo. Never delete: move to `_Archive/` and log it in `_Archive/_MOVE_LOG.txt`.
7. Scope is SEO, GEO and UI. Backend, server and security work is out of scope.
8. Commit or push only when asked.
