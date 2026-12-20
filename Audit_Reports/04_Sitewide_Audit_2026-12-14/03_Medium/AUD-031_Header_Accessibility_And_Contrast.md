# AUD-031 — Two header components fail accessibility checks on every page; small grey text fails contrast on 276 pages

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | Accessibility |
| Owner | Developer |
| Dependency | Developer |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

Header nav dropdown uses an ARIA menu role without menu items (critical, 1,092 pages); language toggle's accessible name doesn't contain its visible text (serious, 1,092 pages); small grey text fails contrast (276 pages, 1,137 elements); tool forms miss labels.

## 2. Where / how many

Sitewide header; colour contrast on 276 pages; select-name 7, label 5, button-name 2 pages (tools). Also: cookie-bar buttons come before the skip link in tab order; document-title and html-has-lang fail on 1 page.

## 3. Evidence from the audit

axe-core 4.14 (WCAG 2.0/2.1/2.2 A+AA, desktop). Positive: skip link present and visible focus on all 30 keyboard steps.

## 4. Root cause

role='menu' on a plain link list; aria-label='Switch to English' on a button whose text differs; .text-gray-400 at 10–12 px.

## 5. How to fix — step by step

1. Nav dropdown (4th menu item): remove `role="menu"`/`menuitem` and use a plain disclosure pattern — a `<button aria-expanded>` that shows a `<ul>` of links.
2. Language toggle: make the accessible name include the visible text (e.g. visible 'EN' → `aria-label="EN – Switch to English"`, or remove aria-label and use visible text).
3. Darken grey text tokens to ≥ 4.5:1 contrast (e.g. replace `text-gray-400` with `text-gray-600` on white for small text).
4. Tools: add `<label for>` to every input/select and text or aria-label to icon-only buttons.
5. Move the skip link before the cookie bar in tab order.
6. Fix the one page missing <title> and lang attribute.
7. Re-run axe on 20 templates.

## 6. Example (adapt to the real code — not tested against the live source)

```html
<button aria-expanded="false" aria-controls="more-menu">More</button>
<ul id="more-menu" hidden> <li><a href="/exams">Exams</a></li> ... </ul>
```

## 7. Acceptance tests (Pass 2 recheck)

- [ ] axe: 0 critical; aria-required-children and label-content-name-mismatch gone sitewide.
- [ ] Contrast issues < 10 pages.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/11_accessibility/axe_summary.json`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
