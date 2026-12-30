# One-by-one fix plan (SEO and UI only)

Work through these in order. Each file has the issue, the affected URLs, why it matters, the exact fix and how to verify it. Live data from the 30 Dec 2026 check. Server and database items belong to the developer and are not listed here.

| # | ID | Priority | Issue | File |
| --- | --- | --- | --- | --- |
| 01 | GSC-07 | Critical | New job pages have no JobPosting schema | [01_GSC-07.md](01_GSC-07.md) |
| 02 | GSC-02 | High | Job ID reused: an old URL redirects to a different job | [02_GSC-02.md](02_GSC-02.md) |
| 03 | GSC-01 | High | Department hubs (Police Bharti, etc.) are noindex | [03_GSC-01.md](03_GSC-01.md) |
| 04 | GSC-08 / TEAM-02 | High | Duplicate job pages (same job posted twice) | [04_GSC-08.md](04_GSC-08.md) |
| 05 | GSC-04 | Medium | Generic and repeated-word slugs | [05_GSC-04.md](05_GSC-04.md) |
| 06 | GSC-05 / TEAM-01 | Medium | Thin job pages and no official notification link | [06_GSC-05.md](06_GSC-05.md) |
| 07 | GSC-03 | Medium | Closed jobs become noindex (large noindex count in GSC) | [07_GSC-03.md](07_GSC-03.md) |
| 08 | GSC-06 | Low | Page with redirect / Redirect error | [08_GSC-06.md](08_GSC-06.md) |
| 09 | VAL-01 | Action (Amol) | Validate fixes already live in GSC | [09_VAL-01.md](09_VAL-01.md) |
| 10 | TEAM-03 / 04 | Medium | Hard-coded 2026 and the unproven "#1" claim | [10_TEAM-03.md](10_TEAM-03.md) |
| 11 | TEAM-05 / 06 | Low | Manifest link, Marathi lang and mobile pop-ups | [11_TEAM-05.md](11_TEAM-05.md) |
| 12 | GROWTH-01 | High | Homepage gets 97% of clicks: make inner pages earn traffic | [12_GROWTH-01.md](12_GROWTH-01.md) |

After each fix is deployed: tick it in `../02_GSC_Fix_Tracker.csv` and check the next daily report in `../../../agents/02_Reports_GSC_GA4/daily/`.
