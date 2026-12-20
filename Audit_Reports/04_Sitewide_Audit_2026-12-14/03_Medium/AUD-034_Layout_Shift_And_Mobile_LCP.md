# AUD-034 — The footer jumps while pages load (high layout shift) and mobile LCP is above 2.5 s on every template measured

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | Performance / Core Web Vitals (lab) |
| Owner | Developer |
| Dependency | Developer; Search Console CWV export from the SEO team |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

Desktop CLS 0.22–0.58 on listing/detail templates; mobile LCP 2.8–3.8 s on all measured templates; home mobile TBT ≈ 560 ms.

## 2. Where / how many

/results/135 (CLS 0.58), /districts/pune (0.40; mobile 0.77), /jobs-in-maharashtra (0.40), /department/upsc (0.35), /10th-pass-government-jobs (0.39), /exam-calendar (0.27), /10th-pass-jobs-in-pune (0.22).

## 3. Evidence from the audit

Lighthouse 13.8.0 'layout-shifts': the shifting element is `footer.mt-auto` (pushed down when React replaces the loading state); on /results/135 the page header block.

## 4. Root cause

React replaces server-rendered content with a short loading state, then the full content, so the footer moves.

## 5. How to fix — step by step

1. Keep the server-rendered content visible until React data is ready (hydrate with initial data embedded in the HTML, e.g. `window.__INITIAL_DATA__`), instead of swapping to a loading skeleton.
2. If a loading state is needed, give it the final height (`min-height` matching the content) so the footer cannot move.
3. Give images/banners explicit width/height or aspect-ratio.
4. Mobile LCP: preload the LCP element (hero image/font), self-host the Rajdhani font with `font-display: swap`, code-split routes, defer non-critical JS.
5. Home TBT: reduce main-thread work (lazy-load below-the-fold widgets, defer analytics until consent/idle).
6. Confirm with Search Console Core Web Vitals field data after release.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] Lighthouse desktop CLS ≤ 0.1 on the listed templates.
- [ ] Mobile LCP ≤ 2.5 s lab on home, job, listing templates.
- [ ] GSC CWV report improves after 28 days.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/10_performance/lighthouse_13_runs; data/lighthouse.csv`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
