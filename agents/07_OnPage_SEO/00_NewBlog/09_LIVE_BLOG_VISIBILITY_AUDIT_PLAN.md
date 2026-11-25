# Live Blog Visibility Audit Plan

**Purpose:** Check whether each topic in the current blog library is publicly available on Search Sarkari Naukri, and record evidence. This is a plan and blank tracking sheet; no live checks are claimed as completed here.

**Scope:** All 38 entries in `ALL_BLOGS/00_INDEX.md`. The daily assessment entry has a special route and should be checked at `/daily-assessment`, not assumed to be a `/blogs/` article.

## What “live” means

- **Live on the site:** the expected URL opens, returns HTTP 200, and displays the matching article or product content.
- **Listed:** the public `/blogs` archive links to that same article and route. Listing alone does not prove the page works.
- **Broken or mismatched:** the URL errors, redirects unexpectedly, shows an error/soft-404 page, or displays a different topic.
- **Not found:** no matching page appears at the verified route or in the public archive. Confirm in CMS before marking unpublished.
- **Google indexed:** a separate Search Console URL Inspection result. A page can be live on the site without being indexed by Google.

The route column contains a candidate from the local package or earlier public-site notes. Confirm the canonical URL in the blog folder and against the live archive/CMS before treating a candidate as definitive. Older public-site notes are snapshots, not current results.

## Check procedure

1. Open the public blog archive at `https://www.searchsarkarinaukri.com/blogs` and search by the article title. Record whether it is listed and which URL the link uses.
2. Open the verified URL directly. Record the final URL after redirects, HTTP status, page title/H1, and whether the visible body matches the topic.
3. Inspect the page source and rendered page for canonical URL, `noindex`/robots directives, and errors. Check the sitemap for the URL.
4. Mark **Live** only when the page returns 200 and visible content matches. Mark **Live, needs correction** for wrong canonical, noindex, sitemap omission, or material content mismatch.
5. If the question includes Google visibility, run Search Console URL Inspection separately and record its result/date. Do not infer indexing from a successful browser visit.
6. Save evidence: checked date, final URL, status code, archive result, page title, canonical, robots, sitemap result, and screenshot or inspection link as available.

For command-line HTTP status checks, after confirming the URL, use:

```sh
curl -L -s -o /dev/null -w '%{http_code} %{url_effective}\n' 'VERIFIED_URL'
```

A 200 response is only one check; confirm the visible page content as well. Respect site access limits and avoid aggressive repeated requests.

## Tracking sheet

| # | Blog / local folder | Candidate URL (verify first) | Archive listing | HTTP + visible content | Final status | Evidence / check date |
|---:|---|---|---|---|---|---|
| 01 | [How to Build a Resume When You Have Absolutely No Experience](ALL_BLOGS/01_how-to-build-a-resume-with-no-experience/) | `/blogs/how-to-build-a-resume-when-you-have-absolutely-no-experience` | Pending | Pending | Pending |
| 02 | [10th Pass Government Jobs 2026](ALL_BLOGS/02_10th-pass-government-jobs-2026/) | `/blogs/10th-pass-government-jobs-2026`; draft proposes `/blogs/government-jobs-after-10th-pass-guide` | Pending | Pending | Pending |
| 03 | [Government Jobs Without Graduation 2026](ALL_BLOGS/03_government-jobs-without-graduation/) | `/blogs/government-jobs-without-graduation` | Pending | Pending | Pending |
| 04 | [Maharashtra Government Jobs 2026](ALL_BLOGS/04_maharashtra-government-jobs-2026/) | `/blogs/maharashtra-government-jobs-2026` | Pending | Pending | Pending |
| 05 | [Electrician Government Jobs in Maharashtra 2026](ALL_BLOGS/05_electrician-government-jobs-maharashtra-2026/) | `/blogs/electrician-government-jobs-in-maharashtra-2026` | Pending | Pending | Pending |
| 06 | [Fitter Government Jobs in Maharashtra 2026](ALL_BLOGS/06_fitter-government-jobs-maharashtra-2026/) | `/blogs/fitter-government-jobs-in-maharashtra-2026` | Pending | Pending | Pending |
| 07 | [Nagpur ITI Government Jobs 2026](ALL_BLOGS/07_nagpur-iti-government-jobs-2026/) | `/blogs/nagpur-iti-government-jobs-2026` | Pending | Pending | Pending |
| 08 | [Pune ITI Government Jobs 2026](ALL_BLOGS/08_pune-iti-government-jobs-2026/) | `/blogs/pune-iti-government-jobs-2026` | Pending | Pending | Pending |
| 09 | [Railway ITI Recruitment in Maharashtra 2026](ALL_BLOGS/09_railway-iti-recruitment-maharashtra-2026/) | `/blogs/railway-iti-recruitment-maharashtra-2026` | Pending | Pending | Pending |
| 10 | [UPI Charges From October 2026](ALL_BLOGS/10_upi-charges-october-2026/) | `/blogs/upi-charges-october-2026` | Pending | Pending | Pending |
| 11 | [12th Pass Sarkari Naukri 2026](ALL_BLOGS/11_12th-pass-sarkari-naukri-2026/) | `/blogs/12th-pass-sarkari-naukri-2026`; draft proposes `/blogs/government-jobs-after-12th-pass-guide` | Pending | Pending | Pending |
| 12 | [Age Limit for Government Jobs 2026](ALL_BLOGS/12_age-limit-government-jobs-2026/) | `/blogs/age-limit-government-jobs-2026` | Pending | Pending | Pending |
| 13 | [Bank Apprentice Jobs 2026](ALL_BLOGS/13_bank-apprentice-jobs-2026/) | `/blogs/bank-apprentice-jobs-2026` | Pending | Pending | Pending |
| 14 | [RRB NTPC Graduate Recruitment 2026](ALL_BLOGS/14_rrb-ntpc-graduate-recruitment-2026/) | `/blogs/rrb-ntpc-graduate-recruitment-2026` | Pending | Pending | Pending |
| 15 | [SSC CHSL 2026 Apply Online Guide](ALL_BLOGS/15_ssc-chsl-2026-apply-online-guide/) | `/blogs/ssc-chsl-2026-apply-online-guide` | Pending | Pending | Pending |
| 16 | [Diploma Government Jobs and Junior Engineer Guide](ALL_BLOGS/16_diploma-government-jobs-junior-engineer-guide/) | `/blogs/diploma-government-jobs-junior-engineer-guide` | Pending | Pending | Pending |
| 17 | [District-Wise Government Jobs in Maharashtra Guide](ALL_BLOGS/17_district-wise-government-jobs-maharashtra-guide/) | `/blogs/district-wise-government-jobs-maharashtra-guide` | Pending | Pending | Pending |
| 18 | [Download Admit Card and Exam Day Checklist](ALL_BLOGS/18_download-admit-card-exam-day-checklist/) | `/blogs/download-admit-card-exam-day-checklist` | Pending | Pending | Pending |
| 19 | [Government Job Probation Period Rules](ALL_BLOGS/19_government-job-probation-period/) | `/blogs/what-happens-during-probation-in-a-government-job-can-you-lose-the-job` (existing URL; check update parity) | Pending | Pending | Pending |
| 20 | [How to Apply for Government Jobs in India](ALL_BLOGS/20_how-to-apply-government-jobs-india/) | `/blogs/how-to-apply-government-jobs-india` | Pending | Pending | Pending |
| 21 | [How to Check Government Exam Results and Merit List](ALL_BLOGS/21_check-government-exam-results-merit-list/) | `/blogs/check-government-exam-results-merit-list` | Pending | Pending | Pending |
| 22 | [ITI Government Jobs, Trade and Apprenticeship Guide](ALL_BLOGS/22_iti-government-jobs-trade-apprenticeship-guide/) | `/blogs/iti-government-jobs-trade-apprenticeship-guide` | Pending | Pending | Pending |
| 23 | [Nagpur Government Bharti 2026](ALL_BLOGS/23_nagpur-government-bharti-2026/) | `/blogs/nagpur-government-bharti-2026` | Pending | Pending | Pending |
| 24 | [ZP Nashik Recruitment 2026](ALL_BLOGS/24_zp-nashik-recruitment-2026/) | `/blogs/zp-nashik-recruitment-2026` | Pending | Pending | Pending |
| 25 | [How Graduates Can Choose a Government Exam](ALL_BLOGS/25_choose-government-exam-after-graduation/) | `/blogs/choose-government-exam-after-graduation` | Pending | Pending | Pending |
| 26 | [MBBS Government Medical Jobs Application Checklist](ALL_BLOGS/26_mbbs-government-medical-jobs-application-checklist/) | `/blogs/mbbs-government-medical-jobs-application-checklist` | Pending | Pending | Pending |
| 27 | [How to Check Government Job Eligibility](ALL_BLOGS/27_check-government-job-eligibility-age-qualification/) | `/blogs/check-government-job-eligibility-age-qualification` | Pending | Pending | Pending |
| 28 | [MPSC PSI and Group B Recruitment Verification Guide](ALL_BLOGS/28_mpsc-psi-group-b-notification-checklist/) | `/blogs/mpsc-psi-group-b-notification-checklist` | Pending | Pending | Pending |
| 29 | [Railway Jobs and Apprenticeships Compared](ALL_BLOGS/29_railway-jobs-rrb-rrc-apprenticeship-differences/) | `/blogs/railway-jobs-rrb-rrc-apprenticeship-differences` | Pending | Pending | Pending |
| 30 | [Search Sarkari Naukri Platform Launch](ALL_BLOGS/30_search-sarkari-naukri-platform-launch/) | `/blogs/search-sarkari-naukri-platform-launch` | Pending | Pending | Pending |
| 31 | [Government Job Selection Process in India](ALL_BLOGS/31_government-job-selection-process-india/) | `/blogs/government-job-selection-process-india` | Pending | Pending | Pending |
| 32 | [Daily UPSC and MPSC Quiz Assessment](ALL_BLOGS/32_daily-upsc-mpsc-quiz-assessment-2026/) | `/daily-assessment` (special product page, not a `/blogs/` URL) | Pending | Pending | Pending |
| 33 | [Gazetted Officer Attestation 2026](ALL_BLOGS/33_gazetted-officer-attestation-2026/) | `/blogs/gazetted-officer-attestation-2026` | Pending | Pending | Pending |
| 34 | [Gazetted Officer in India 2026](ALL_BLOGS/34_gazetted-officer-in-india-2026/) | `/blogs/gazetted-officer-in-india-2026` | Pending | Pending | Pending |
| 35 | [Government Job Medical Test in India](ALL_BLOGS/35_government-job-medical-test-india/) | `/blogs/government-job-medical-test-india` | Not listed in archive snapshot checked 2026-11-22 | Exact URL inaccessible to web checker; HTTP/content not confirmed | **Pending: verify in browser/CMS; not confirmed live** | Archive checked 2026-11-22; [archive](https://www.searchsarkarinaukri.com/blogs), [target URL](https://www.searchsarkarinaukri.com/blogs/government-job-medical-test-india) |
| 36 | [Government Jobs in Pune 2026](ALL_BLOGS/36_government-jobs-in-pune-2026/) | `/blogs/government-jobs-in-pune-2026` | Pending | Pending | Pending |
| 37 | [IOCL Data Entry Operator Recruitment 2026](ALL_BLOGS/37_iocl-data-entry-operator-recruitment-2026/) | `/blogs/iocl-data-entry-operator-recruitment-2026` | Pending | Pending | Pending |
| 38 | [Sarkari Naukri 2026: Latest Government Jobs in India](ALL_BLOGS/38_sarkari-naukri-latest-government-jobs-india/) | `/blogs/sarkari-naukri-latest-government-jobs-india` | Pending | Pending | Pending |

## Completion summary

- Total topics: 38
- Public checks attempted: 1 (partial; topic #35 only)
- Confirmed live and matching: 0
- Confirmed live with issues: 0
- Confirmed not found / unpublished: 0
- Pending definitive outcome: 38 (topic #35 requires direct/CMS verification; 37 topics not checked)
- Google indexing checked: 0

Update these counts only after recording evidence for each row. For a definitive deployment history or unpublished determination, compare against CMS records; for Google indexing, use Search Console.
