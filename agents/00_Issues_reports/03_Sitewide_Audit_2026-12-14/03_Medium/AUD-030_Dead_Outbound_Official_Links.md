# AUD-030 — Hundreds of outbound official links are dead or show certificate warnings

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | External links |
| Owner | Content team |
| Dependency | Content team |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

326 unique outbound links fail (137 dead, 104 certificate errors, 74 timeouts, 11 server errors) on 672 pages, including 64 open job pages.

## 2. Where / how many

Top failing: tiss.edu (39 pages, timeout/cert), employmentnews.gov.in (39, cert expired), esic.nic.in (20, cert name), ssc.nic.in (14, timeout — use ssc.gov.in), aripune.org (11), sssc.uk.gov.in (11, DNS), bombayhighcourt.nic.in (11), new.iari.res.in (9), mescoltd.co.in (9, 404), nrcgrapes.icar.gov.in (9, DNS), nagpurzp.com (8, DNS).

## 3. Evidence from the audit

Checked from two Indian vantage points; top 60 rechecked in Chrome: 31 real certificate errors (16 expired), 13 timeouts, 9 fine in Chrome.

## 4. Root cause

Links never re-checked; official domains moved.

## 5. How to fix — step by step

1. Export failing links on the 64 OPEN job pages first (data/external_links.csv). For each, find the current official notice URL and replace.
2. Replace ssc.nic.in → ssc.gov.in sitewide (after checking each target).
3. Where an official site has an expired certificate but is the only source, keep the link and add the notice PDF copy as backup.
4. Closed jobs: leave links as historical and label 'Link may no longer work (archived notice)'.
5. Developer: add a weekly link check for open job pages (HEAD/GET with timeout; report DNS/404/410/cert errors) and email the list to the content team.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] 0 failing outbound links on open job pages.
- [ ] Weekly link report running.

## 8. Do not

- Do not count 401/403/429 'blocked' responses as broken.
- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`data/external_links.csv; evidence/09_links/chrome_linkcheck.json`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
