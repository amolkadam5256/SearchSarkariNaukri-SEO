# GSC and GA4 live data (read 30 Dec 2026)

> **One-off manual read in a browser (30 Dec).** From now on, report numbers come from the API (`07_.../run_api_report.sh`), not from a browser.

Read-only, in Chrome, with the Growthik Media Google account.
- Search Console property: URL-prefix `https://www.searchsarkarinaukri.com/` (the Domain property `searchsarkarinaukri.com` is not shared with this account).
- GA4: account "Search Sarkari Naukri", property `searchsarkarinaukri`.

## 1. Page indexing (Search Console)

**Indexed: 331 · Not indexed: 4,290** (10 reasons; no validation started yet)

| Reason | Source | Pages | Fix file |
| --- | --- | ---: | --- |
| Excluded by 'noindex' tag | Website | 2,696 | [07](04_Fix_Plan_One_By_One/07_GSC-03.md) closed jobs, [03](04_Fix_Plan_One_By_One/03_GSC-01.md) hubs |
| Crawled – currently not indexed | Google | 226 | [06](04_Fix_Plan_One_By_One/06_GSC-05.md) thin pages, [01](04_Fix_Plan_One_By_One/01_GSC-07.md) schema |
| Blocked by robots.txt | Website | 212 | Audit 05 (corrected robots.txt) |
| Duplicate, Google chose different canonical | Google | 148 | [04](04_Fix_Plan_One_By_One/04_GSC-08.md) duplicates |
| Duplicate without user-selected canonical | Website | 140 | [04](04_Fix_Plan_One_By_One/04_GSC-08.md) duplicates |
| Not found (404) | Website | 131 | [09](04_Fix_Plan_One_By_One/09_VAL-01.md) (410/404 correct) |
| Page with redirect | Website | 45 | [08](04_Fix_Plan_One_By_One/08_GSC-06.md) |
| Alternate page with proper canonical tag | Website | 26 | No action (correct) |
| Redirect error | Website | 2 | [08](04_Fix_Plan_One_By_One/08_GSC-06.md) |
| Soft 404 | Website | 0 | – |

Only 331 pages are indexed, against 1,252 URLs in the sitemaps. Raising that number is the main SEO goal.

## 2. Performance (Search Console, last 28 days: 1–28 Dec)

**6,130 clicks · 67,200 impressions · CTR 9.1% · average position 8.4**

**The 18 Dec spike is branded search.** On 18 Dec there were 2,373 clicks from 5,001 impressions (CTR 47.5%, position 4.9), against about 15 clicks a day on 11–17 Dec. The top queries that day were "search sarkari naukri" (914), "search sarkari naukri.com" (225) and "search sarkarinaukri com" (219), all variations of the site name. People were searching for the brand after seeing it somewhere else (promotion, reel, WhatsApp, news or an offline mention). Ask the client what was promoted on 17–18 Dec. Since then, traffic has held at 170–400 clicks a day.

| Day | Clicks | Impressions |
| --- | ---: | ---: |
| 1–17 Dec | 8–36 per day | 550–4,300 |
| **18 Dec** | **2,373** | **5,001** |
| 19 Dec | 973 | 5,730 |
| 20 Dec | 402 | 1,436 |
| 21 Dec | 382 | 1,204 |
| 22–27 Dec | 173–256 | 1,182–2,812 |
| 28 Dec | 335 | 5,771 |

**Top queries (28 days)**

| Query | Clicks | Impressions | Note |
| --- | ---: | ---: | --- |
| search sarkari naukri | 1,698 | 2,011 | brand |
| search sarkarinaukri com | 1,350 | 1,522 | brand |
| search sarkari naukri.com | 398 | 464 | brand |
| sarkari job | 136 | 13,135 | **generic, CTR 1.0%** |
| sarkari naukri | 100 | 16,051 | **generic, CTR 0.6%** |

Generic searches ("sarkari naukri", "sarkari job") already give 29,000 impressions but almost no clicks. That is the biggest growth opportunity: see [12_GROWTH-01](04_Fix_Plan_One_By_One/12_GROWTH-01.md).

**Top pages (28 days)**: homepage 5,974 clicks (**97.5%**), /job-updates 102, /jobs 49, /districts 11, Bombay HC job --9421 9; 230 pages had at least one impression.

## 3. GA4 (last 28 days: 2–29 Dec)

**4,807 sessions · engagement rate 79.8% · average engagement 2 min 45 s · key events: 0**

| Channel | Sessions | Share |
| --- | ---: | ---: |
| Organic Search | 3,113 | 64.8% |
| Direct | 1,248 | 26.0% |
| Organic Social | 236 | 4.9% |
| AI Assistant (ChatGPT etc.) | 171 | 3.6% |
| Referral | 38 | 0.8% |

- GA4 also flags the 19 Dec organic jump (about 1,200 sessions vs. 2 expected) and new traffic to `/jobs` (+886 sessions).
- **No key events are set up (0 conversions).** Mark `apply_click`, `notification_download` and `whatsapp_join` as key events so the site can show results, not just visits. The roadmap's "measurement" gap is confirmed.
- Search Console is not linked to this GA4 property. Link it: GA4 Admin → Product links → Search Console links.
