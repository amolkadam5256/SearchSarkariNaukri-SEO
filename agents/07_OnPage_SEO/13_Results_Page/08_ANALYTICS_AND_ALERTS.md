# Analytics, privacy and alerts

[Developer index](README.md) · [Master plan](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md) · [Task tracker](10_TASK_TRACKER.md)

Plan references · [15. Content strategy](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#15-content-strategy) · [17. Analytics](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#17-analytics)

## D4, E1 · Instrument once

Map each event in §17 to its existing listener or one new owner. Use successful state changes for saves and subscriptions. Count a PDF action once even when it is an external link. Do not block navigation while waiting for telemetry.

|Scenario|Inspect in staging|
|---|---|
|Consent undecided or declined|Respect the configured consent policy. Check network calls and stored identifiers before any interaction.|
|Analytics only|Check allowed measurement and absence of marketing events.|
|Accepted|Compare DebugView event counts with one mouse and one keyboard activation.|
|Consent withdrawn|Repeat actions and confirm subsequent tracking follows the changed choice.|
|Search includes synthetic private data|Inspect requests, page URLs, referrers, automatic events and logs for leakage.|
|Channel opens without joining|Record outbound intent only. Do not count a subscription.|

For optional alerts, store explicit scope, channel, consent time and subscription state. Check current opt-in immediately before delivery. Deduplicate by subscription, announcement and version. Test repeated imports, correction, withdrawal and unfollow against a sandbox transport. Never send live messages during testing.
