# QA evidence and rollback

[Developer index](README.md) · [Master plan](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md) · [Task tracker](10_TASK_TRACKER.md)

Plan references · [18. Implementation roadmap](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#18-implementation-roadmap) · [19. Developer acceptance criteria](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#19-developer-acceptance-criteria) · [20. Final launch checklist](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#20-final-launch-checklist)

## E2–E4 · Release record

Run every test in §19 against a named staging build. Use synthetic data for negative cases. Record actual results and attach reproducible evidence. A missing environment or untested permission is a blocked check.

|Build and snapshot|Ticket|Browser, device and locale|Steps|Expected|Actual|Evidence|Owner and status|
|---|---|---|---|---|---|---|---|
|Pending|A1|Pending|Compare initial, hydrated and sitemap owners|Every difference explained|Pending|Pending|Unassigned|

## Stop and recovery procedure

1. Hold rollout for incorrect declarations, privacy failures, inaccessible core actions, missing detail routes or unintended index changes. Record the affected version and URLs.
2. For a content error, hold the affected action, preserve revision history and obtain editorial verification. For broad rendering defects switch to the previous working renderer or route configuration.
3. Purge affected variants and regenerate the derived sitemap from approved records. Reconcile corrected records before restoring any data. Verify numeric detail, directory, category, locale and invalid route behavior.
4. Repeat failed tests and the main journey on mobile and desktop. Compare event delivery and source links. Record the recovery time, evidence and owner before resuming.
5. Follow §20 after separate release authorization. Keep field performance and index coverage pending until sufficient data exists.
