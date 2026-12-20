# AUD-002 — Department pages list other employers' jobs and tell candidates they are that department's

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Critical** |
| Category | Content accuracy / listings |
| Owner | Developer |
| Dependency | Developer; SEO team to confirm the intended scope of /department/railway-rrb |
| Plan phase | Now / Week 1–2 |

## 1. Problem (plain words)

Department pages show jobs from the wrong organisations. /department/lic shows only police and public-service jobs, /department/ssc shows only state boards, /department/railway-rrb shows non-RRB railway units — and the FAQ/FAQPage says 'N active vacancies are listed for <department>'. Candidates are misled.

## 2. Where / how many

/department/lic (21 of 21 wrong), /department/ssc (30 of 30 are RSSB/UKSSSC/OSSC), /department/railway-rrb (30 of 30 non-RRB). All 12 indexable department pages use the same logic.

## 3. Evidence from the audit

Server HTML 14 Dec: /department/lic FAQ says 'Yes — 21 active vacancies are listed for Life Insurance Corporation' while the ItemList holds 'Police Commissionerate Assistant Sub Inspector', 'Police Warder', 'Police Firemen'.

## 4. Root cause

`departments.match_keywords` values ('lic,life insurance' / 'ssc,staff selection' / 'rrb,railway') are matched as SUBSTRINGS of `organization_name` in `buildJobLikeFilter`. So 'lic' matches Po-**lic**-e and Pub-**lic**; 'staff selection' matches state staff-selection boards.

## 5. How to fix — step by step

1. Immediately (same day): set `noindex, follow` on /department/lic and /department/ssc and remove them from sitemap-departments.xml until the fix is live.
2. Ask the SEO team: should /department/railway-rrb mean only Railway Recruitment Boards, or all railway jobs? If all railway jobs, rename the page to 'Railway Jobs' (title, H1, FAQ) — do not change its URL.
3. Preferred fix: add a `department_id` column on `jobs` and set it explicitly (at import and in the admin form). Department pages then query `WHERE department_id = ?`.
4. If a quick fix is needed first: change `buildJobLikeFilter` to whole-word / exact-identifier matching. Use MySQL REGEXP with word boundaries (`REGEXP '\\b(lic|life insurance corporation)\\b'`) or a mapping table of exact organisation names per department.
5. Add an exclusion list: SSC page must exclude state boards (RSSB, UKSSSC, OSSC, HSSC, etc. — any 'State/Subordinate Services Selection'); RRB page must exclude RRC/zonal/KRCL/metro units unless the scope decision in step 2 includes them.
6. Back-fill `department_id` for existing open jobs with a one-time script, then have an editor spot-check 20 random rows per department.
7. Fix the FAQ wording so the count is computed from the same filtered list that is displayed.
8. Re-run the department checks on all 16 department pages (12 indexable + 4 noindex), then remove the temporary noindex from LIC/SSC.

## 6. Example (adapt to the real code — not tested against the live source)

```sql
-- quick fix: whole-word match instead of LIKE '%lic%'
SELECT * FROM jobs
WHERE status='open'
  AND LOWER(organization_name) REGEXP '(^|[^a-z])(lic|life insurance corporation)([^a-z]|$)';
```

## 7. Acceptance tests (Pass 2 recheck)

- [ ] /department/lic lists only Life Insurance Corporation jobs (or shows the empty state).
- [ ] /department/ssc lists no RSSB/UKSSSC/OSSC jobs.
- [ ] /department/railway-rrb matches the scope decision.
- [ ] FAQ count = number of cards actually shown (or 'N listings', not 'N vacancies').
- [ ] Spot-check 20 jobs per department page: 0 wrong employers.

## 8. Do not

- Do not change department URLs.
- Do not use substring LIKE matching for organisation names.
- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/07_content_review/result_R4.json (pages 046, 048, 039); evidence/02_architecture/department_keywords.txt`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
