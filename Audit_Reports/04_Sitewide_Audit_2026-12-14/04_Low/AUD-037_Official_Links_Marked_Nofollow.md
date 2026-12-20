# AUD-037 — Official and editorial links are marked nofollow

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Low** |
| Category | External links |
| Owner | Developer |
| Dependency | Developer |
| Plan phase | Ongoing |

## 1. Problem (plain words)

Main-content links to official government sources are marked rel='nofollow' on 4,862 pages.

## 2. Where / how many

Job, exam, admit-card and blog pages.

## 3. Evidence from the audit

rel attribute on official links in the server HTML.

## 4. Root cause

Global nofollow on all external links.

## 5. How to fix — step by step

1. Drop `nofollow` on links to official sources (*.gov.in, *.nic.in, official exam bodies, editorially chosen sources).
2. Keep `noopener noreferrer` when opening in a new tab.
3. Keep `nofollow` / `sponsored` / `ugc` for user-generated, sponsored or ad links.

## 6. Example (adapt to the real code — not tested against the live source)

```js
const isOfficial = (h) => /\.(gov|nic)\.in$|^(upsc|ssc|ibps|mpsc)\./i.test(new URL(h).hostname);
const rel = isOfficial(href) ? 'noopener noreferrer' : 'nofollow noopener noreferrer';
```

## 7. Acceptance tests (Pass 2 recheck)

- [ ] Official links on job/exam pages have no nofollow.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/05_rules/rules.json EXT-NOFOLLOW-EDITORIAL`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
