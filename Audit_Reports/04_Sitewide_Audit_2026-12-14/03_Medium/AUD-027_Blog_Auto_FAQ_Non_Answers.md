# AUD-027 — Auto-generated FAQs put non-answers into FAQPage on blog posts

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | AEO / structured data |
| Owner | Developer |
| Dependency | Developer + content team |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

Blog question-style H2s are automatically converted into FAQPage entries, producing non-answers (e.g. 'Look for patterns. Ask:', 'Let's take a tour of the district administration.'). Two posts print the FAQ twice.

## 2. Where / how many

Blog posts with question-style H2s (6 of 10 sampled).

## 3. Evidence from the audit

Content review R2.

## 4. Root cause

FAQ generator parses H2s ending in '?'.

## 5. How to fix — step by step

1. Disable the automatic H2 → FAQ conversion.
2. Emit FAQPage only from an editor-written FAQ block (explicit field/section in the blog editor).
3. Convert question-style section headings to statements where appropriate (as done for posts 44 and 111).
4. Fix the two posts that print the FAQ twice.
5. Validate with Google Rich Results Test on 5 posts.

## 7. Acceptance tests (Pass 2 recheck)

- [ ] No FAQPage on posts without an editor FAQ block.
- [ ] Rich Results Test passes; no duplicate FAQ.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/07_content_review/result_R2.json`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
