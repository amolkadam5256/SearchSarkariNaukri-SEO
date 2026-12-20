# AUD-004 — Digital library offers commercially published, copyrighted books for free download

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Critical** |
| Category | Legal / trust |
| Owner | Site owner |
| Dependency | Site owner decision and legal advice — content removal needs owner approval (playbook rule) |
| Plan phase | Now / Week 1–2 |

## 1. Problem (plain words)

The /digital-library page offers commercially published books (e.g. Pearson 'Objective English For Competitive Examinations', Wren & Martin 'English Grammar', coaching notes) for free download from the site's own server. This is a copyright and legal risk.

## 2. Where / how many

/digital-library (indexable); files served from /uploads/books/ on the site's own host; API `/api/v1/public/books`.

## 3. Evidence from the audit

Server HTML 14 Dec quotes 'Every book can be read online or downloaded at no cost'. Second check: Wren and Martin PDF served from /uploads/books.

## 4. Root cause

Books uploaded without a rights check.

## 5. How to fix — step by step

1. Site owner: get legal advice and approve the plan below in writing (content removal needs owner approval).
2. Export the full book list (title, publisher, author, file path, uploader, upload date) from the books table to a sheet.
3. For each book record the rights status: Government/open licence (NCERT, official syllabus, previous papers released by the exam authority, Creative Commons) = KEEP; commercial publisher / coaching material / unknown = REMOVE.
4. For every REMOVE book: unpublish the record AND block the file — move it out of /uploads/books/ to private storage (do not delete until legal says so). Make the old file URL answer 410.
5. For every KEEP book: show the source and licence on the card (e.g. 'Source: NCERT, ncert.nic.in — free to use').
6. Change the page text 'Every book can be read online or downloaded at no cost' to describe only the open material.
7. Add an upload rule in the admin: rights/licence field is mandatory before a book can be published.
8. If many books are removed, decide whether /digital-library stays indexed (if it becomes thin, set noindex).

## 6. Example (adapt to the real code — not tested against the live source)

```nginx
# block removed files while keeping approved ones (example)
location ^~ /uploads/books/removed/ { return 410; }
```

## 7. Acceptance tests (Pass 2 recheck)

- [ ] No commercially published title is listed on /digital-library or returned by /api/v1/public/books.
- [ ] Old file URLs of removed books answer 404/410.
- [ ] Every remaining book shows a source and licence.
- [ ] Owner approval and legal note saved in the project folder.

## 8. Do not

- Do not permanently delete files before legal advice.
- Do not re-upload commercial books under new names.
- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/07_content_review/result_R1.json (page 088)`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
