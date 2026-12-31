# Release verification: SEO fix pack SSN-01 to SSN-18 (30 Dec 2026)

Checked: 30 Dec 2026, 23:27 IST, live site, Googlebot user agent.
Source: the developer's release evidence PDF (10 pages), checked line by line against the live site.
Files: `spot.py` (page checks), `sweep.py` (every sitemap job page), output below.

## Result: the developer's claims match the live site

| Check | Developer says | Live result | Verdict |
|---|---|---|---|
| verify_fixes.sh | 22 PASS, 1 FAIL | 22 PASS, 1 FAIL (SSN-09: 44 bad slugs) | ✅ matches |
| SSN-01 JobPosting | 855 open jobs, 12 without | 855 of 855 return 200; exactly the same 12 IDs have no JobPosting; 0 broken JSON-LD | ✅ |
| SSN-01 required fields | complete | 11115, 11116, 11105: title, description, datePosted, validThrough, hiringOrganization and jobLocation are all present | ✅ |
| SSN-02 | 4268 answers 410 | 410 | ✅ |
| SSN-03 hubs | police, MPSC, ZP indexable and in sitemap | all 3 are index,follow, 1 H1, self canonical, in sitemap; ~940 to 1,300 words | ✅ |
| SSN-04 duplicates | 13 pairs, 301 to older | all 13 answer 301 to the stated older job | ✅ |
| SSN-05 language | 205 job pages mr-IN | 205 mr-IN, 650 en-IN | ✅ |
| SSN-05 hreflang | one pair | /jobs-in-maharashtra ↔ /maharashtra-sarkari-nokari, reciprocal, with x-default | ✅ |
| SSN-06 new pages | 4 new, 4 extended | all 200, indexable, in sitemap, 1 H1; word counts within ±15 of the PDF | ✅ |
| SSN-12 year | from the India date | title shows 2026 today; the switch at midnight is **not verified yet** (recheck on 1 Jan) | ⏳ |
| SSN-13 entity | @id …#org + sameAs | `GovernmentOrganization` …/maharashtra-police#org, sameAs mahapolice.gov.in | ✅ |
| SSN-14 | /index.html 301; blogs paged | 301 to /; /blogs?page=2 and 10 have self canonical and own title; page 99 answers 404 | ✅ |
| SSN-16 | SearchAction removed | not present | ✅ |
| SSN-17, 18 | manifest; llms.txt | both pass | ✅ |
| Sitemap health | 0 noindex, 0 wrong canonical | 855 job URLs: 0 noindex, 0 canonical to another page | ✅ |

## Not verified (needs Google accounts or a person)
- SSN-07 GA4 events arriving in the property (DebugView), and marking key events.
- Google Rich Results Test on 5 job pages.
- Accuracy of the new page texts (Talathi 1,840 posts, prelim 24 Jan 2027, etc.) against the official notices.
- Phone pop-up behaviour (SSN-17 UX) and layout shift numbers.
- SSN-12 year change on 1 Jan 2027.

## Still open (next round): SSN-08, 09, 10, 11, 15
- SSN-09: 44 bad slugs still in the sitemap. The duplicate redirect targets show the problem, e.g. `/jobs/bel-bel-2026--10833`.
- 12 jobs without a post name: an editor adds the post name from the official notice.
- The developer's tip: /jobs-in-maharashtra matches only the word "Maharashtra" in the location field, so it lists 25 of 166 Maharashtra jobs. Worth adding to the next round (searches 2 and 3).
- 26 Marathi/English twin pairs: owner's decision on whether to merge them.

## Actions for the SEO team (from PDF page 2)
1. GSC: request indexing for the 6 new or changed hub pages; resubmit sitemap.xml; Validate fix on the 2 duplicate reports, but not on "Excluded by noindex".
2. GA4: DebugView check; mark the 4 key events; register job_id, department, page_language and page_type as custom dimensions; link GSC.
3. Read the new pages (above all the Marathi one) and send corrections.
4. Rich Results Test on 5 job pages.
5. Compare indexing and clicks on 13 and 27 Jan 2027 (API report).
