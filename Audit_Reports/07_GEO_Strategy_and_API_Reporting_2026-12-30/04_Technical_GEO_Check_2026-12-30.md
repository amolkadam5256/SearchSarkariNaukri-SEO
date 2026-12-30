# Technical GEO check, change-gate format (30 Dec 2026)

Source: curl as Googlebot and as each AI bot, plus Firecrawl MCP. Sampled: homepage, one new job (`/jobs/nalco-nalco-2026--11115`), one hub (`/department/maharashtra-police`).

| # | Check (handbook section) | Home | Job | Hub | Result | Fix guide |
|---|---|---|---|---|---|---|
| 1 | Status 200 | 200 | 200 | 200 | Pass | – |
| 2 | AI bots allowed (03): GPTBot, OAI-SearchBot, ChatGPT-User, PerplexityBot, ClaudeBot, Google-Extended, Bingbot | 200 for all; robots.txt `Allow: /` | | | Pass | – |
| 3 | `llms.txt` (11, optional) | present, 36 lines, core pages + exam guides | | | Pass (optional) | GEO-06: add Maharashtra hubs |
| 4 | `<html lang>` matches the text (02) | en-IN (text mixed) | **en-IN, but title/H1 in Marathi** | en-IN | **Fix** | GEO-01 |
| 5 | hreflang for language versions (05) | none | none | none | **Fix** (if Marathi/English URLs differ) | GEO-01 |
| 6 | Title / description / canonical (02) | present; title says **2026** | present | present | Fix (year) | 06/10_TEAM-03 |
| 7 | Robots meta (03) | index | index | **noindex** | **Fix** | GEO-04 (= 06/03_GSC-01) |
| 8 | Page-type schema (10) | Organization, WebSite, Breadcrumb, ItemList, FAQPage | **no JobPosting** | Organization ×2, ItemList, Breadcrumb, FAQPage | **Fix** | GEO-02 (= 06/01_GSC-07), GEO-05 |
| 9 | Entity consistency (04): one Organization `@id` reused | – | – | **2 Organization blocks** | Fix | GEO-05 |
| 10 | Open Graph + X Cards (05) | full set | full set | full set | Pass | – |
| 11 | Manifest link (02, optional) | missing | missing | missing | Fix (low) | 06/11_TEAM-05 |
| 12 | Content answers the question near the top | yes (2,498 words) | **187 words** | 251 words | Fix | 06/06_GSC-05 |
| 13 | Lead attribution (GA4 key events) | **0 key events** | | | **Fix** | GEO-07 |

Search visibility baseline (Firecrawl web search, India, 16 fixed queries): **SSN in 2 of 16** results lists (position 2 for "best website for sarkari naukri updates in Maharashtra"; position 9 for "sarkari naukri Maharashtra"). Most frequent competitors: testbook.com (11), freejobalert.com (6), majhinaukri.in (6), mahasarkar.co.in (5), reddit/quora (community answers). Official sites (mahapolice.gov.in, mpsc.gov.in) win notification-PDF queries.
