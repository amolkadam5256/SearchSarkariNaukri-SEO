# AUD-032 — Pages compete for the same broad terms; the keyword directory maps head terms to many pages

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | Keyword mapping |
| Owner | SEO team |
| Dependency | Search Console exports from the SEO team |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

18 candidate overlap groups: several pages target the same broad terms (e.g. 'government jobs 2026' maps to 51 pages; 'latest government jobs' to 31).

## 2. Where / how many

e.g. blog 'government jobs in pune 2026' vs /districts/pune; /blogs/10th-pass-government-jobs-2026 vs /10th-pass-government-jobs; /blogs/upsc-civil-services… vs /exams/upsc-cse; /job-updates vs /jobs vs home for 'latest government jobs'.

## 3. Evidence from the audit

Candidate mapping of 1,464 indexable pages against the 16-cluster directory (no demand data): 673 matched, 791 not.

## 4. Root cause

No one-primary-intent-per-URL rule.

## 5. How to fix — step by step

1. Export Search Console Performance (query + page, last 3 months) and check which URLs actually rank for each overlap term.
2. Assign ONE primary URL per head term (usually the hub). Blogs target long-tail modifiers and link to the hub with descriptive anchors.
3. Retitle supporting blogs so they don't repeat the hub's exact head term.
4. Decide which of home / /jobs / /job-updates owns 'latest government jobs'; differentiate the other two.
5. Update the keyword directory (agents/06_Keywords) with the primary URL per term.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] Each head term has one primary URL in the keyword map.
- [ ] GSC shows fewer URLs splitting impressions for the same query after 6–8 weeks.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`data/keyword_mapping.csv; evidence/14_keywords/cannibalization.json`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
