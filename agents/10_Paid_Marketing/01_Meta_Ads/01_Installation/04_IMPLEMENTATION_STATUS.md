# Meta Pixel Implementation Status

**Last reviewed:** 2 December 2026
**Status:** Production switch-on reported complete; follow-up dataset settings and independent browser verification remain open

## Current production record

The release report supplied for the 2 December 2026 switch-on records:

- **Meta Pixel / dataset ID:** `1692368949192231`
- **Live since:** 2 December 2026, 13:42 IST (08:12:49 UTC)
- **Installation method:** Directly in the site code, not through Google Tag Manager.
- **Consent behavior:** Pixel loads only after the visitor selects **Accept all** on the cookie bar. Decline and **Analytics only** send no Meta events.
- **Events:** `PageView`; `ViewContent` on job-detail pages.
- **Reported QA:** 16/16 private checks before switch-on and the same 16/16 checks on production after switch-on.
- **Restart observation:** Homepage was unavailable for about one second in 2 of 60 half-second checks during the API restart.

These details are transcribed from the release report excerpt provided in this task. The PDF is in this folder. This workspace does not contain the live website source, authenticated Meta account, or a browser-extension session, so the report's production checks are recorded as supplied evidence, not independently reproduced here.

## Required follow-up: dataset-level switches

The report says both dataset settings were ON at release time, while the site code currently blocks the associated behavior:

1. **Automatic advanced matching**
2. **Track events automatically without code** / automatic event tracking

The report asks the Meta dataset owner to switch both OFF as a second safeguard. The account owner or a person assigned the dataset permission to manage events must do this in Meta Events Manager. Afterward, verify the setting states and confirm against Meta's public configuration file as described in the release report. Do not put access tokens, passwords, or customer data in this repository.

## Pixel Helper verification

Pixel Helper should detect the Pixel only in an eligible consented session:

1. Use a fresh browser profile or clear this site's saved consent choice. If using Chrome Incognito, enable the Pixel Helper extension for Incognito.
2. Open `https://www.searchsarkarinaukri.com/` and select **Accept all**. **Analytics only** and decline intentionally do not load Meta.
3. Refresh the page and open Pixel Helper. Confirm the ID is `1692368949192231` and the page sends one `PageView`.
4. Open a job-detail page and confirm one `ViewContent`.
5. Repeat with decline and Analytics only; expect no Pixel initialization or Meta requests.

If it remains absent after Accept all, check the consent choice was saved, then check browser ad blockers, the DevTools Console for CSP errors, and the Network panel for requests to `connect.facebook.net` and `facebook.com/tr`. Use Events Manager Test Events as a second check. Do not diagnose a blocked request from Pixel Helper alone.

## GTM export is not the production implementation

The repository's GTM export still has a paused Meta tag with the placeholder `REPLACE_WITH_META_PIXEL_ID`. This is an old implementation blueprint and does not describe the reported production deployment. Do not import, unpause, or recreate the Pixel in GTM. A second base tag could duplicate events and bypass the site's consent gate.

The GTM container documented here is `GTM-TC789H5W`, but its live production status is not required to prove the directly installed Meta Pixel and was not verified by the supplied report excerpt.

## Completion record

| Item | Value |
|---|---|
| Pixel ID (non-secret) | `1692368949192231` |
| Production installation | Reported direct in site code; not GTM |
| Live since | 2 Dec 2026, 13:42 IST |
| Consent gate | Accept all only; decline / Analytics only sends no Meta events |
| Reported events | `PageView`; `ViewContent` on job-detail pages |
| Reported release checks | 16/16 private; 16/16 live |
| Dataset automatic advanced matching | Open: reported ON; owner asked to switch OFF |
| Dataset automatic event tracking | Open: reported ON; owner asked to switch OFF |
| Meta account owner confirmation | Pending |
| Pixel Helper independent verification | Pending in a consented browser session |
| GTM Pixel tag | Keep paused; placeholder export is not production |
| Deployment / commit reference | Not included in supplied excerpt |
| Full release evidence review | Pending; excerpt used for this update |
