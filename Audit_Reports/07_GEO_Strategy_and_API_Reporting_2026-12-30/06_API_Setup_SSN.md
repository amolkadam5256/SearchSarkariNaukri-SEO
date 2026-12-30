# SSN: get report data by API (not browser)

Global method: `~/.claude/skills/growthik-seo-geo-audit/references/data-sources-api.md`.

| Item | SSN value |
|---|---|
| Search Console property (API `siteUrl`) | `https://www.searchsarkarinaukri.com/` (the URL-prefix property the Growthik account can see) |
| GA4 property ID | `546903874` (account "Search Sarkari Naukri") |
| Key file (outside git) | `~/.config/growthik/ssn-sa.json` |
| Brand words | `search sarkari,searchsarkari,sarkarinaukri.com,searchsarkarinaukari` |

## One-time steps (Amol)
1. Google Cloud → project → enable **Search Console API** and **Google Analytics Data API**.
2. Create service account `seo-reporting` → JSON key → save as `~/.config/growthik/ssn-sa.json`, then `chmod 600`.
3. Search Console (www property) → Users and permissions → add the service-account email as **Restricted**.
4. GA4 property 546903874 → Property access management → add the same email as **Viewer**.
5. `pip3 install google-auth requests`

## Run
```bash
bash run_api_report.sh
```
Writes `agents/02_Reports_GSC_GA4/api/<date>_api_report.md` and CSVs (days, queries, pages, GA4 events). The daily 9 AM task runs it automatically once the key file exists.
