# Share messages — Indexing Audit 23 Dec 2026

Folder: https://github.com/amolkadam5256/SearchSarkariNaukri-SEO/tree/seo-audit-2026-12-23/Audit_Reports/05_Indexing_Audit_2026-12-23

## 1. Email / Slack

**Subject:** SearchSarkariNaukri: indexing fixes needed (Search Console, 23 Dec audit)

Hi team,

Search Console shows 324 indexed and 4,230 not-indexed pages. I checked the exports and all 1,107 sitemap URLs. The sitemap is healthy, but several site settings are confusing Google.

The new alert, "Indexed, though blocked by robots.txt", is for /jobs?search=Forest. That page already has noindex, but robots.txt stops Google from reading it.

Please fix these first:
1. IDX-01: Replace robots.txt with the corrected file in the folder. Keep the existing noindex tags.
2. IDX-02: Stop blog tags linking to /blogs?search=... (610 URLs) and add noindex to blog search pages.
3. IDX-03: /jobs?category=ssc, upsc and mpsc have canonicals pointing to noindexed pages.
4. IDX-04: Reuse one PDF per notice. The same file is being uploaded up to 27 times.

Then: blog page 2 shows page 1 (IDX-05), /index.html duplicates the homepage (IDX-06), and the remaining items in the tracker.

Audit, steps and code:
https://github.com/amolkadam5256/SearchSarkariNaukri-SEO/tree/seo-audit-2026-12-23/Audit_Reports/05_Indexing_Audit_2026-12-23

Start with 01_DEVELOPER_FIX_INSTRUCTIONS.md. The code examples need adapting to our codebase. Please test on a private copy and take a backup before release. Afterwards, run "python3 check_indexing.py" and send me the output.

Please reply with an estimate for items 1–4.

Thanks,
Amol Kadam
Growthik Media

## 2. WhatsApp

Hi 👋 The Search Console indexing audit for SearchSarkariNaukri is ready.

Main problem: robots.txt blocks pages that have noindex, so Google can't read the tag (example: /jobs?search=Forest).

Please fix first:
1) Replace robots.txt with the new file. Keep the noindex tags
2) Blog tags: remove links to /blogs?search= (610 URLs)
3) /jobs?category=ssc, upsc, mpsc: canonical goes to noindex pages
4) Same PDF uploaded up to 27 times: keep one copy

Steps, code and test script:
https://github.com/amolkadam5256/SearchSarkariNaukri-SEO/tree/seo-audit-2026-12-23/Audit_Reports/05_Indexing_Audit_2026-12-23

Test and take a backup before going live, then run check_indexing.py and send me the result. Please share your estimate 🙏
