# AUD-015 — Policies and pages contradict each other and the site's practice; no operator identity

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **High** |
| Category | Trust / policies |
| Owner | Site owner |
| Dependency | Site owner + legal review |
| Plan phase | Week 1–2 |

## 1. Problem (plain words)

The /jobs FAQ openly says listings come from 'automated scrapers' of named aggregators, while the Editorial Policy says 'official-source-first' and the Terms forbid scraping. No legal entity, address or grievance officer is shown. Contact details appear only after JavaScript. The Refund Policy names 'sarkariresult' as a scam clone. /career-guidance carries unsourced quotes about named real officers and testimonials labelled 'A real aspirant's experience'.

## 2. Where / how many

/jobs FAQ, /about, /editorial-policy, /terms, /contact, /privacy, /refund-policy, /career-guidance, /disclaimer.

## 3. Evidence from the audit

/jobs FAQ: 'Job listings refresh hourly from our automated scrapers (MahaBharti daily 07:30 IST, MHGovtJobs 06:30 IST…)'. Server HTML of /contact has no contact form or email.

## 4. Root cause

Policies written separately from actual operations; no legal review.

## 5. How to fix — step by step

1. Owner: decide the real sourcing practice (and review whether scraping aggregators should continue — see AUD-010).
2. Remove the scraper disclosure from the /jobs FAQ and replace with an honest, approved description of how listings are sourced and verified.
3. Align About, Editorial Policy and Terms with that same practice (sourcing, third-party feeds, AI-generated questions, review process).
4. Add operator identity on /about and /contact: legal entity name, registered address, contact email, and a Grievance Officer (name, email, response time) as required by the Indian IT Rules 2021.
5. Put the contact email/form in the SERVER HTML of /contact (not only after JavaScript).
6. Remove the third-party name 'sarkariresult' from the Refund Policy; describe clone-site risk generically.
7. /career-guidance: remove or properly source quotes and biographical claims about named real officers; remove testimonials unless genuine with consent. Until then, set noindex.
8. Privacy Policy: fix minors wording (18+ vs under-13 vs 16–17), disclose email alerts and push notifications if used, add IT Rules timelines.
9. Legal review of all eight trust/legal pages before publishing.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] /jobs FAQ has no scraper names.
- [ ] /contact server HTML contains an email/form.
- [ ] Operator identity + grievance officer visible.
- [ ] No 'sarkariresult' on /refund-policy.
- [ ] Legal sign-off saved.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/07_content_review/result_R1.json (trust/legal, jobs listing); result_R2.json (page 078)`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
