# Meta Pixel Site Installation Runbook

**Current production report:** Direct site-code installation; Pixel `1692368949192231`; live since 2 Dec 2026 13:42 IST; consent-gated on **Accept all**.
**Site:** `https://www.searchsarkarinaukri.com/`
**GTM container documented in this repository:** `GTM-TC789H5W`
**Important:** This runbook was written as a GTM implementation plan. Do not follow its GTM installation/activation steps for the already-released Pixel. Keep the exported GTM Meta tag paused to avoid a duplicate or a consent bypass. See `04_IMPLEMENTATION_STATUS.md` for live-state notes and remaining account-owner actions.

## 1. What this installation does

Install Meta's base Pixel through GTM so eligible page loads can send `PageView`, then send selected standard events only when the corresponding real user action occurs. The supplied Meta reference says the base code belongs on each page and event snippets should reflect actions that actually happen. This site uses the existing GTM/data-layer architecture; do not paste a second standalone Pixel snippet into the site templates.

## 2. Required inputs (obtain before configuring)

- [ ] Confirm the correct Meta Business Portfolio and dataset/Pixel owned by the business.
- [ ] Obtain the numeric Pixel ID from Meta Events Manager. Do not put passwords, access tokens, or personal data in this repository.
- [ ] Confirm the production GTM container ID from the live site and GTM account. The docs say `GTM-TC789H5W`; verify it against the live implementation before publishing.
- [ ] Confirm the actual consent-management platform (CMP), its documented consent categories, region rules, and consent-update event/API.
- [ ] Confirm the website code repository and responsible developer. This current repository does not contain the site application.
- [ ] Confirm the approved conversion goal and which real site actions satisfy it.
- [ ] Review the current Meta Business Tools privacy/data-use rules and advertising policies for the deployment and campaign.

Do not substitute guessed values. The existing GTM export's `REPLACE_WITH_META_PIXEL_ID` is intentionally a placeholder.

## 3. Consent and data handling gate

1. Identify and test the site's CMP before enabling Meta tags. No CMP or consent signal is documented as implemented here; the GTM consent-update tag is described as a paused stand-in.
2. Obtain privacy/legal owner approval for the applicable regions and consent behavior. Define what happens before consent, after accept, after reject, and after withdrawal.
3. Configure the GTM consent integration with the actual CMP. A Google Consent Mode default tag by itself is not proof that Meta receives or honors the site's advertising consent choice.
4. Gate Meta Pixel and all Meta event tags using the approved advertising/marketing consent signal. If a visitor rejects or withdraws that consent, the tags must not send new events, consistent with the approved CMP design and applicable requirements.
5. Do not pass email, phone, account identifiers, free-text search terms, or other personal/sensitive values as custom parameters. Keep URLs free of personal information. Use only the minimum non-sensitive event data needed for measurement.

If the CMP integration or approved consent behavior is missing, stop before activating Meta tags.

## 4. Configure GTM

Use a new named workspace and preserve the current live version. Follow the repository's GTM release process; the JSON exports are blueprints and are not evidence that the live account has been configured.

1. In GTM, verify the live container and create a workspace such as `Meta Pixel - YYYY-MM-DD`.
2. Inspect existing tags, templates, triggers, and consent settings. Search for any existing Pixel installation to prevent duplicate base code or duplicate events.
3. Configure the existing reserved `TAG - Meta - Base Code (Reserved)` (or its current equivalent) with the verified Pixel ID and Meta's current official base-code implementation. Do not use an old or manually reconstructed snippet if Meta provides updated code.
4. Fire the base tag on all eligible pages only after the CMP's approved marketing consent is granted. Have the base tag initialize the Pixel once and send one `PageView` per actual page view.
5. Create separate standard-event tags only for mappings approved in `02_EVENT_MAPPING.md`. Prefer the GTM template approved by the organization or a reviewed first-party implementation. Restrict custom HTML and permissions if a vetted template is available.
6. Trigger events from the site's established data-layer custom events. The data layer should remain platform-neutral; Meta mapping belongs in GTM. Do not trigger a conversion merely because an element rendered or a page URL contains a keyword.
7. On single-page navigation, ensure page views are counted once per route transition, not once on initial load plus once from a history listener for the same transition.
8. Keep the Meta tags paused until ID, consent, trigger mapping, test, and approver gates are complete.

## 5. Website/data-layer work

The site application should expose existing, reliable custom events for meaningful actions rather than call `fbq` directly. Match names and payloads to `agents/03_Analytics & Tracking Setup/006_EVENTS.md`. At minimum, inspect whether the app already emits:

- `job_view` when a job detail page is viewed;
- `search` after a user submits an on-site search;
- `filter_apply` when a user applies a filter;
- `job_apply` only when a user activates the official application link (record destination domain/path safely, not query-string personal data);
- `bookmark_job` only after a save action succeeds;
- `newsletter_signup` or equivalent only after a genuine, successful opt-in.

Do not fabricate an event or claim a successful submission based on a button click alone. For an asynchronous action, fire after confirmed success. Provide the developer with a staging URL and test account where needed. Never add Meta library code in both the app and GTM.

## 6. Configure Meta Events Manager

1. Verify the Pixel/dataset belongs to the correct business and website.
2. Use Test Events while GTM Preview is connected; verify the expected event names and browser source.
3. Review Diagnostics and event quality notices. Configure domain/web event settings only as currently required by Meta for the account; record settings and date.
4. Do not enable Conversions API or server-side forwarding as part of this browser Pixel installation unless separately scoped. If added later, use a shared event ID and Meta's deduplication method to avoid counting browser and server copies twice.
5. Define custom conversions or campaign optimization events only after the underlying event is verified and the campaign goal is approved.

## 7. QA and release

Follow `03_QA_AND_RELEASE_CHECKLIST.md` in full. Preview representative page types and user actions; test granted, rejected, withdrawn, and no-consent states; inspect browser requests and Meta Test Events; then obtain developer, analytics, privacy, and budget-owner sign-off. Export the final live GTM container after release and update the release log.

## 8. Rollback

If duplicate events, unexpected consent behavior, personal data, broken navigation, or material performance issues are observed:

1. Pause the affected Meta event tag or the base tag in GTM; if necessary, roll back to the previous GTM version.
2. Confirm the pause/rollback in a clean browser session and check that Meta requests stop where required.
3. Preserve the incident evidence without capturing visitor personal data.
4. Record time, affected tags/events, cause, corrective action, owner, and re-test result in the release status.
5. Re-enable only after the failed checks pass and the required owners approve.

