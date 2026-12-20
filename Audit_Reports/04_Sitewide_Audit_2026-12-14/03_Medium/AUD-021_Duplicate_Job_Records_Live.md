# AUD-021 — Duplicate job records for the same notice are live

> Source: `SSN_Sitewide_Audit_Evidence_2026-12-14.pdf` (kept offline; Complete sitewide audit, 14 Dec 2026). Audit status: **Pass 1 diagnosed — fix not yet authorised. Pass 2 not started.**

| Field | Value |
| --- | --- |
| Priority | **Medium** |
| Category | Content / duplication |
| Owner | Content team |
| Dependency | Editor |
| Plan phase | Week 2–6 |

## 1. Problem (plain words)

The same notice is published as several open job pages.

## 2. Where / how many

At least 7 groups: Mumbai Railway Development Corp (8979, 9522, 10134), RCFL Mumbai (9507, 9541), SBI Mumbai (9662, 10266), PMPML (9123, 9488), Vasai-Virar MC (9439, 9543), UPSC NDA & NA (I) 2027 (9178, 9754, 9826), CDS (I) 2027 (9753, 9827).

## 3. Evidence from the audit

Identical titles / near-identical text (MinHash ≥ 0.90); exam-page vacancy lists repeat the notifications.

## 4. Root cause

No duplicate check on import.

## 5. How to fix — step by step

1. For each group, keep the most complete record and mark the others with the existing `is_duplicate` flow (which redirects to the kept record).
2. Add an import-time duplicate check on (organisation + advertisement number + last date); flag matches for an editor instead of publishing.
3. Run a weekly duplicate report (same org + similar title + same last date).

## 6. Example (adapt to the real code — not tested against the live source)

```sql
SELECT organization_name, last_date, COUNT(*) c, GROUP_CONCAT(id)
FROM jobs WHERE status='open' AND is_duplicate=0
GROUP BY organization_name, last_date HAVING c > 1;
```

## 7. Acceptance tests (Pass 2 recheck)

- [ ] The 7 listed groups each have one live record; others redirect.
- [ ] Weekly report shows 0 unreviewed groups.

## 8. Do not

- Do not delete records; use the duplicate flow.
- Do not skip the release process: private test copy → guarded release with backup → Pass 2 recheck on the live site → evidence report.

## 9. Evidence files (in the audit evidence folder)

`evidence/05_rules/rules.json META-TITLE-DUP, NEAR-DUP`

## 10. Sign-off

| Step | Name | Date | Notes |
| --- | --- | --- | --- |
| Fix approved by owner | | | |
| Fixed on staging | | | |
| Released to live (backup taken) | | | |
| Pass 2 recheck passed | | | |
