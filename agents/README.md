# agents/: the home for all Search Sarkari Naukri SEO work

Site: https://www.searchsarkarinaukri.com/

**Rule:** from 30 Dec 2026, every new piece of SEO, GEO, GSC/GA4, audit, website-change or developer work for this site goes into this folder, in the section below that matches it. Nothing new goes in the repo root or in `Audit_Reports/`. Those older folders stay where they are because links to them have already been shared.

## 1. Where each kind of work goes

| Section | Put here | Examples |
|---|---|---|
| `00_Issues_reports/` | Raw error evidence exported from Search Console / Bing / crawlers, one dated folder per export | GSC "Crawled – not indexed" export, Bing site scan |
| `01_Account-Setup/` | Search Console, GA4, Bing, Clarity, other tool access and verification | New property, verification file, user access record (no passwords) |
| `02_Reports_GSC_GA4/` | Performance and tracking reports from the **APIs** (never a signed-in browser) | `daily/`, `api/`, `monthly/` reports, `DAILY_REPORT_LOG.csv` |
| `03_Analytics & Tracking Setup/` | GTM, dataLayer, GA4 events and conversions specs | New event spec (e.g. `apply_click`) |
| `04_Technical_SEO/` | Crawl, indexing, robots, canonical, redirects, speed, schema-wide fixes | redirect rule spec, Core Web Vitals fix |
| `05_Sitemap/` | Sitemap URL lists, URL health checks and scripts | sitemap recheck |
| `06_Keywords/` | Keyword research and keyword-to-page maps | new keyword universe |
| `07_OnPage_SEO/` | Per-page or per-template work: titles, meta, H1, copy, FAQs, internal links, blogs | `01_Home_Page/`, `00_NewBlog/<nn_slug>/`, new hub page folder |
| `08_Press_Release/` | Press releases | `PR_2/` |
| `09_OffPage_SEO/` | Backlinks, profiles, Medium/Blogger/LinkedIn/Quora/Reddit posting | post logs |
| `10_Paid_Marketing/` | Ads | Meta campaign plan |
| `11_Audits/` | Every new audit (SEO, GEO, technical, content, competitor) | `2027-01-15_Indexing_Recheck/` |
| `12_Developer_Handoff/` | Everything sent to the developer or their AI assistant | `2027-01-20_Schema_Fixes/` |
| `13_GEO_AI_Visibility/` | AI-search work: query set, AI answer checks, llms.txt, entity/brand | monthly AI visibility register |
| `14_Change_Log/` | One row for every change made on the live website | `CHANGE_LOG.csv` |

Unsure which section? Choose by **what is being changed or measured**: a single page goes in 07, the whole site's crawling goes in 04, and numbers go in 02. If an item belongs in two places, put the file in one and link to it from the other. Never keep two copies.

## 2. Naming

- Dated work: `YYYY-MM-DD_Short_Topic/` for folders, `YYYY-MM-DD.md` for daily reports.
- Inside a folder: `00_INDEX.md` first, then `01_…`, `02_…` in reading order.
- Task IDs: carry on the existing series. For example, the developer tasks are `SSN-01`…`SSN-18`, so the next one is `SSN-19`. Never reuse an ID.
- English file names, no spaces in new names, no "final", "new" or "v2" in names. Use the date instead.

## 3. Every website change: the 6 steps

1. **Evidence**: record the live URL check or API data in the right section, with the date.
2. **Fix guide**: write the exact code-level fix and a "Done when" test (see the template below). Never just an audit list.
3. **Developer share**: if a developer must do it, add it to `12_Developer_Handoff/` (and to its `tasks.json` and `DEVELOPER_TODO.md` if a pack is open).
4. **Change log**: when it goes live, add a row to `14_Change_Log/CHANGE_LOG.csv`.
5. **Verify**: run the test (`verify_fixes.sh` or the task's `curl` command) on the live site and save the result.
6. **Report**: the next daily report in `02_Reports_GSC_GA4/daily/` shows whether it held. After 28 days, compare clicks, CTR and indexing.

Every change is also checked with the SEO + GEO standard: indexable, canonical, title/meta/H1, `lang`, schema valid for the page type, Open Graph, in the right sitemap, internal links, and an answer-first summary for AI search.

## 4. Fix guide template (copy for each issue)

```markdown
### SSN-NN · P0/P1/P2/P3 · Area: Title
**Evidence (date):** URL(s) + what was seen (status, tag, number)
**Why:** effect on search / AI search / users
**Fix:** numbered steps, code or target HTML/JSON-LD
**Done when:** a command or check that proves it, e.g. `curl -s -A Googlebot <url> | grep …`
**Depends on:** other IDs, if any
```

## 5. Data rules

- GSC and GA4 numbers come from the **APIs** only (`Audit_Reports/07_…/run_api_report.sh`, which writes to `02_Reports_GSC_GA4/api/`). Do not take numbers from a signed-in browser.
- Never invent numbers, dates or sources. Write "not verified" when something wasn't checked.
- **This repo is public.** Never store passwords, API keys, tokens, key files, server IPs or personal emails here. Key files stay in `~/.config/…`, outside the repo.
- Files meant for the developer contain site content only: no agency or personal names.
- Never delete. Old material moves to `../_Archive/` with a line in `../_Archive/_MOVE_LOG.txt`.

## 6. Automatic jobs that write here

| Job | Writes to |
|---|---|
| Daily 9 AM check (`Audit_Reports/06_…/daily_check.py`) | `02_Reports_GSC_GA4/daily/<date>.md` + `DAILY_REPORT_LOG.csv` |
| GSC/GA4 API report (`Audit_Reports/07_…/run_api_report.sh`, once the key is set up) | `02_Reports_GSC_GA4/api/` |

## 7. Older material (kept in place, still valid)

- `../Audit_Reports/01`–`07`: audits from 25 Aug to 30 Dec 2026 ([index](../Audit_Reports/00_AUDIT_INDEX.md))
- `../Developer_Handoff_2026-12-30/`: the current developer pack, 18 tasks ([README](../Developer_Handoff_2026-12-30/README.md), [to-do](../Developer_Handoff_2026-12-30/DEVELOPER_TODO.md)). New developer packs go in `12_Developer_Handoff/`.
