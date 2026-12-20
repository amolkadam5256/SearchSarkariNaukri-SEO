# Sitewide Audit 14 Dec 2026 — SEO & UI Fix Instructions (Master Index)

Source report: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline — it contains security details; ask the SEO lead for a copy) — 9,915 URLs checked, 1,095 pages browser-tested, 30 pages fact-checked, 136 pages reviewed by hand.

**Scope: SEO and UI only — 37 of the audit's 45 findings: 3 Critical · 12 High · 15 Medium · 7 Low.** One instruction file per finding, grouped by priority. Track progress in [`FIX_TRACKER.csv`](FIX_TRACKER.csv). Finding IDs are kept the same as in the PDF, so some numbers are skipped.

## Rules for every fix

1. Each fix needs owner approval first (the audit was audit-only; nothing on the live site was changed).
2. Process: private test copy → guarded release with backup → Pass 2 recheck of the original failure on the live site → short evidence report.
3. Do not change existing URLs; use 301 or the duplicate flow when merging.
4. Content removal needs owner approval; prefer unpublish / noindex over delete.
5. Facts come only from the issuing body's official notice — never from aggregator sites.

## Out of scope (backend / API / security / code process — not in this folder)

8 findings (AUD-001, AUD-017, AUD-018, AUD-019, AUD-035, AUD-036, AUD-041, AUD-042) are backend / API / security / code-process work, not SEO or UI. They are handled privately with the developer and are not stored in this repository.

## Remediation order

1. **Week 1–2 — stop misleading candidates and losing visits:** AUD-002, AUD-003, AUD-005, AUD-006, AUD-007, AUD-008, AUD-009, AUD-004, AUD-015.
2. **Week 2–6 — content and data quality:** AUD-010, AUD-011, AUD-012, AUD-013, AUD-014, AUD-016, AUD-021 to AUD-027.
3. **Ongoing — polish and monitoring:** AUD-020, AUD-028 to AUD-034, AUD-037 to AUD-040, AUD-043 to AUD-045.

## Critical (3)

| ID | Finding | Owner | File |
| --- | --- | --- | --- |
| AUD-002 | Department pages list other employers' jobs and tell candidates they are that department's | Developer | [AUD-002_Department_Pages_Show_Wrong_Employers.md](01_Critical/AUD-002_Department_Pages_Show_Wrong_Employers.md) |
| AUD-003 | Exam pages state eligibility rules that contradict the official notices | SEO / content team | [AUD-003_Exam_Eligibility_Contradicts_Official_Notices.md](01_Critical/AUD-003_Exam_Eligibility_Contradicts_Official_Notices.md) |
| AUD-004 | Digital library offers commercially published, copyrighted books for free download | Site owner | [AUD-004_Digital_Library_Copyrighted_Books.md](01_Critical/AUD-004_Digital_Library_Copyrighted_Books.md) |

## High (12)

| ID | Finding | Owner | File |
| --- | --- | --- | --- |
| AUD-005 | Any URL with a tracking parameter answers HTTP 404 'Page Not Found' (noindex) | Developer | [AUD-005_Tracking_Parameter_URLs_Return_404.md](02_High/AUD-005_Tracking_Parameter_URLs_Return_404.md) |
| AUD-006 | Published current-affairs articles answer 404 to search engines | Developer + SEO team | [AUD-006_Current_Affairs_Articles_Return_404.md](02_High/AUD-006_Current_Affairs_Articles_Return_404.md) |
| AUD-007 | /current-affairs shows crawlers a different page from what users see | Developer | [AUD-007_Current_Affairs_Hub_Server_vs_Browser_Mismatch.md](02_High/AUD-007_Current_Affairs_Hub_Server_vs_Browser_Mismatch.md) |
| AUD-008 | News sitemap points at the wrong records | Developer | [AUD-008_News_Sitemap_Points_To_Wrong_Records.md](02_High/AUD-008_News_Sitemap_Points_To_Wrong_Records.md) |
| AUD-009 | About 3,900 aggregated news pages are open to indexing | Developer + SEO team | [AUD-009_Aggregated_News_Pages_Indexable.md](02_High/AUD-009_Aggregated_News_Pages_Indexable.md) |
| AUD-010 | A quarter of open job pages are thin aggregator records with misleading details | Content team + developer | [AUD-010_Thin_Scraped_Job_Pages_Misleading.md](02_High/AUD-010_Thin_Scraped_Job_Pages_Misleading.md) |
| AUD-011 | Manually entered job pages contain factual errors | Content team | [AUD-011_Manual_Job_Pages_Factual_Errors.md](02_High/AUD-011_Manual_Job_Pages_Factual_Errors.md) |
| AUD-012 | Admit-card and result pages use placeholder dates, homepage links and stale or unnamed records | Content team + developer | [AUD-012_Admit_Card_Result_Placeholder_Data.md](02_High/AUD-012_Admit_Card_Result_Placeholder_Data.md) |
| AUD-013 | Exam pages show other exams' past dates and miss their own current cycle | Content team + developer | [AUD-013_Exam_Pages_Wrong_Key_Dates.md](02_High/AUD-013_Exam_Pages_Wrong_Key_Dates.md) |
| AUD-014 | Listing hubs promise recruiters they do not show, split one notice into many cards and mis-tag jobs | Developer | [AUD-014_Listing_Hubs_Mis_Tag_And_Split_Notices.md](02_High/AUD-014_Listing_Hubs_Mis_Tag_And_Split_Notices.md) |
| AUD-015 | Policies and pages contradict each other and the site's practice; no operator identity | Site owner | [AUD-015_Policies_Contradict_Practice_No_Operator_Identity.md](02_High/AUD-015_Policies_Contradict_Practice_No_Operator_Identity.md) |
| AUD-016 | The 'Daily Current Affairs' page shows nine-month-old, unsourced items, some doubtful | Content team | [AUD-016_Daily_Current_Affairs_Stale_Unsourced.md](02_High/AUD-016_Daily_Current_Affairs_Stale_Unsourced.md) |

## Medium (15)

| ID | Finding | Owner | File |
| --- | --- | --- | --- |
| AUD-020 | Search engines and users see different titles, descriptions or headings on 244 pages | Developer | [AUD-020_Server_vs_Browser_Metadata_Mismatch_244_Pages.md](03_Medium/AUD-020_Server_vs_Browser_Metadata_Mismatch_244_Pages.md) |
| AUD-021 | Duplicate job records for the same notice are live | Content team | [AUD-021_Duplicate_Job_Records_Live.md](03_Medium/AUD-021_Duplicate_Job_Records_Live.md) |
| AUD-022 | Job records without a last date stay 'open' indefinitely | Content team | [AUD-022_Jobs_Without_Last_Date_Open_Forever.md](03_Medium/AUD-022_Jobs_Without_Last_Date_Open_Forever.md) |
| AUD-023 | Co-operative and private-sector employers are shown as government jobs | SEO team | [AUD-023_Cooperative_Private_Employers_As_Government_Jobs.md](03_Medium/AUD-023_Cooperative_Private_Employers_As_Government_Jobs.md) |
| AUD-024 | Important pages are orphaned or deep | Developer | [AUD-024_Orphan_And_Deep_Pages.md](03_Medium/AUD-024_Orphan_And_Deep_Pages.md) |
| AUD-025 | Qualification × location pages are thin, orphaned and mis-tagged | SEO team + developer | [AUD-025_Qualification_x_Location_Pages_Thin.md](03_Medium/AUD-025_Qualification_x_Location_Pages_Thin.md) |
| AUD-026 | Template text leaks internal QA wording and repeats the same FAQ on hundreds of pages | Developer | [AUD-026_Template_Leaks_QA_Text_And_Repeated_FAQ.md](03_Medium/AUD-026_Template_Leaks_QA_Text_And_Repeated_FAQ.md) |
| AUD-027 | Auto-generated FAQs put non-answers into FAQPage on blog posts | Developer | [AUD-027_Blog_Auto_FAQ_Non_Answers.md](03_Medium/AUD-027_Blog_Auto_FAQ_Non_Answers.md) |
| AUD-028 | Titles and descriptions are cut mid-phrase | Developer | [AUD-028_Titles_Descriptions_Cut_Mid_Phrase.md](03_Medium/AUD-028_Titles_Descriptions_Cut_Mid_Phrase.md) |
| AUD-029 | Job and exam pages show no source line or last-verified date | Content team | [AUD-029_No_Source_Line_Or_Last_Verified_Date.md](03_Medium/AUD-029_No_Source_Line_Or_Last_Verified_Date.md) |
| AUD-030 | Hundreds of outbound official links are dead or show certificate warnings | Content team | [AUD-030_Dead_Outbound_Official_Links.md](03_Medium/AUD-030_Dead_Outbound_Official_Links.md) |
| AUD-031 | Two header components fail accessibility checks on every page; small grey text fails contrast on 276 pages | Developer | [AUD-031_Header_Accessibility_And_Contrast.md](03_Medium/AUD-031_Header_Accessibility_And_Contrast.md) |
| AUD-032 | Pages compete for the same broad terms; the keyword directory maps head terms to many pages | SEO team | [AUD-032_Keyword_Cannibalization.md](03_Medium/AUD-032_Keyword_Cannibalization.md) |
| AUD-033 | Thin or third-party-heavy learning pages are indexed | SEO team | [AUD-033_Thin_Learning_Pages_Indexed.md](03_Medium/AUD-033_Thin_Learning_Pages_Indexed.md) |
| AUD-034 | The footer jumps while pages load (high layout shift) and mobile LCP is above 2.5 s on every template measured | Developer | [AUD-034_Layout_Shift_And_Mobile_LCP.md](03_Medium/AUD-034_Layout_Shift_And_Mobile_LCP.md) |

## Low (7)

| ID | Finding | Owner | File |
| --- | --- | --- | --- |
| AUD-037 | Official and editorial links are marked nofollow | Developer | [AUD-037_Official_Links_Marked_Nofollow.md](04_Low/AUD-037_Official_Links_Marked_Nofollow.md) |
| AUD-038 | Some job URLs are generic or repeat the organisation name | Developer | [AUD-038_Generic_Or_Repetitive_Job_Slugs.md](04_Low/AUD-038_Generic_Or_Repetitive_Job_Slugs.md) |
| AUD-039 | Duplicate or inconsistent URL handling | Developer | [AUD-039_Duplicate_Or_Inconsistent_URL_Handling.md](04_Low/AUD-039_Duplicate_Or_Inconsistent_URL_Handling.md) |
| AUD-040 | Sitemap metadata gaps | Developer | [AUD-040_Sitemap_Lastmod_Gaps.md](04_Low/AUD-040_Sitemap_Lastmod_Gaps.md) |
| AUD-043 | Year labels and calendar coverage need a rollover plan | Content team | [AUD-043_Year_Rollover_2027_Plan.md](04_Low/AUD-043_Year_Rollover_2027_Plan.md) |
| AUD-044 | A job card overflows the page on 11 listing pages | Developer | [AUD-044_Job_Card_Overflow_Desktop.md](04_Low/AUD-044_Job_Card_Overflow_Desktop.md) |
| AUD-045 | Blog tables break words mid-word on phones | Developer | [AUD-045_Blog_Tables_Break_Words_On_Mobile.md](04_Low/AUD-045_Blog_Tables_Break_Words_On_Mobile.md) |

## Not assessed in the audit (needs data from the SEO team)

- Google Search Console and Bing data (indexing, queries, Core Web Vitals field data) — export and share with the developer for AUD-032 and AUD-034.
- Keyword demand data (keyword map is candidates only).
- AEO/GEO answers in AI products (no prompts or accounts agreed).

## Items from the 29 Sep 2026 audit — rechecked 14 Dec

Fixed: sitemap.xml 500, wrong job slug, /jobs?district_slug redirect, hreflang, Organization sameAs, duplicate job pairs 6146/6147/6280. Improved but still open: broken internal targets (462 → 16), orphans (3,111 → 301, see AUD-024), duplicate titles/descriptions (764/719 → 17/19). Still not assessed: CWV field data.
