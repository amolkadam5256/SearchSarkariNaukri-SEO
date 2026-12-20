# AUD-044 — A job card overflows the page on 11 listing pages

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Low** |
| Category | Desktop UI |
| Owner | Developer |
| Dependency | Developer |
| Plan phase | Ongoing |

## 1. Problem (plain words)

On 11 listing pages a job card extends to x = 1,668 px at 1,366 px width, so the page scrolls sideways.

## 2. Where / how many

/jobs-in-uttar-pradesh, /jobs-in-bihar, /jobs-in-jharkhand and 8 qualification × location pages for those states (desktop 1366 px).

## 3. Evidence from the audit

Browser run: an a.block card extends to x = 1,668 px; probably a long unbroken job title.

## 4. Root cause

Long unbroken word in a flex/grid child without min-width:0.

## 5. How to fix — step by step

1. On the job card add `overflow-wrap: anywhere` (Tailwind `break-words`) to the title and `min-w-0` on the flex/grid child.
2. Constrain the card: `max-width: 100%`.
3. Check the 11 pages at 1366 px and 390 px.

## 6. Example (adapt to the real code — not tested against the live source)

```html
<a class="block min-w-0 max-w-full"> <h3 class="break-words">…</h3> </a>
```

## 7. Acceptance tests (Pass 2 recheck)

- [ ] No horizontal scroll on the 11 pages at 1366 px.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/08_browser/browser_results.jsonl`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
