# AUD-033 — Thin or third-party-heavy learning pages are indexed

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | Content / learning pages |
| Owner | SEO team |
| Dependency | SEO team decision |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

/quiz (112 words) and /videos (a list of outbound links incl. competitor channels/adverts) are indexed; /daily-assessment uses AI-generated questions with no human-review statement and has contradictions (Marathi text, negative marking).

## 2. Where / how many

/quiz, /videos, /daily-assessment.

## 3. Evidence from the audit

Content review R1.

## 4. Root cause

Pages published before content was ready.

## 5. How to fix — step by step

1. /quiz: rebuild with real content (topic, question sets, answers, explanations) or set noindex.
2. /videos: remove competitor channels/adverts; add own descriptions; otherwise noindex.
3. /daily-assessment: add a visible statement of how AI-generated questions are reviewed by a human; fix the Marathi/negative-marking contradictions; de-duplicate questions.
4. Give each learning page a distinct query family (no overlap with each other).

## 7. Acceptance tests (Pass 2 recheck)

- [ ] /quiz and /videos either substantive or noindex.
- [ ] Review statement visible on /daily-assessment.

## 8. Do not

- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/07_content_review/result_R1.json (learning/engagement)`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
