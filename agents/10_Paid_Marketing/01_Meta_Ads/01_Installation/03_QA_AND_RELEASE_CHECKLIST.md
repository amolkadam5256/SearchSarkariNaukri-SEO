# Meta Pixel QA and Release Checklist

Complete in staging where available, then repeat core checks on production. Save dated screenshots or exports in the approved evidence store; avoid saving visitor data.

## Before preview

- [ ] Correct GTM container and workspace verified against the live website.
- [ ] Pixel ID confirmed from the correct Meta business account.
- [ ] No second Pixel exists in the application, CMS, plugin, or another GTM container.
- [ ] CMP category and behavior approved; advertising-consent signal wired to GTM.
- [ ] Pixel base code and events use the current approved implementation.
- [ ] GTM tags remain paused until the preview checks below pass.
- [ ] Data-layer events are emitted only for genuine user actions and success states.

## GTM Preview matrix

| Scenario | Expected behavior | Result / evidence |
|---|---|---|
| First visit, no choice recorded | Follow the CMP-approved default; no Meta request before permitted consent | |
| Visitor rejects marketing | No Pixel initialization or events where required by consent design | |
| Visitor grants marketing consent | One Pixel initialization and one `PageView` for current page | |
| Visitor changes route in SPA | One `PageView` per real route transition, no duplicate initialization | |
| Job detail opened | One `ViewContent` if this mapping is enabled | |
| Search submitted | One `Search`; no raw search text in network payload | |
| Signup/contact successful | Only the approved event fires after success | |
| Signup/contact fails or validation rejects | No success conversion fires | |
| Official apply link clicked | Do not send `SubmitApplication`; any custom click measurement follows approved mapping | |
| Consent withdrawn | Future Meta requests stop according to approved CMP behavior | |

For each case verify GTM's fired/not-fired tags, browser network requests to Meta, event payload, consent state, and absence of duplicate events. Validate on homepage, job listing, job detail, search/results, and any real signup/contact completion page.

## Meta Events Manager

- [ ] Test Events receives events from the intended website and Pixel.
- [ ] Event names match the mapping and are not duplicated.
- [ ] Parameters contain no personal data, raw search text, or sensitive values.
- [ ] Diagnostics checked and issues recorded.
- [ ] Pixel activity is attributable to the test session; no production campaign optimization is enabled during validation.

## Production release gates

- [ ] GTM Preview passes the full matrix.
- [ ] Analytics/engineering owner signs off on event accuracy and duplicate prevention.
- [ ] Privacy owner approves the CMP and Meta data-use behavior for intended regions.
- [ ] Site owner approves the production window and rollback owner.
- [ ] Budget owner approves any campaign spend separately.
- [ ] GTM version published with a clear version name and release notes.
- [ ] Clean-browser production test confirms expected consent behavior, page view, and enabled events.
- [ ] Monitor errors, page performance, delivery, and Meta diagnostics after release.
- [ ] Export the live GTM container and archive release evidence.

## Sign-off record

| Role | Name | Date | Decision / evidence |
|---|---|---|---|
| Developer | | | |
| Analytics / GTM owner | | | |
| Privacy owner | | | |
| Site owner | | | |

