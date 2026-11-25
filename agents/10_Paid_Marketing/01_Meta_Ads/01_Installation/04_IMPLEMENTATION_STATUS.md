# Meta Pixel Implementation Status

**Last reviewed:** 25 November 2026  
**Status:** Preparation documented; production installation not verified

## Evidence available in this repository

- The analytics plan identifies GTM container `GTM-TC789H5W` and says Meta Pixel should be managed through GTM rather than hardcoded into application pages.
- The GTM export notes list `TAG - Meta - Base Code (Reserved)` with `REPLACE_WITH_META_PIXEL_ID`, paused until an actual Pixel ID is supplied and the base code is configured.
- The export README describes the Meta base tag as paused. This is an export artifact, not proof about the live GTM account.
- The analytics audit dated 25 August 2026 reports that normal user HTML/network traces did not load GTM/GA4; it recommends fixing and validating normal-user delivery. This must be rechecked before Meta setup.
- The GTM consent-update tag is documented as a paused stand-in until a real CMP event is wired. CMP and production consent behavior have not been verified in this repository.
- The site application source and authenticated Meta/GTM account are not present in this workspace.

## Blockers before installation can be called complete

- [ ] Provide developer access to the site application repository and staging environment.
- [ ] Verify or repair normal-user GTM installation on the live site; confirm correct container and no bot-only injection.
- [ ] Confirm the real Pixel ID and owner in Meta Events Manager.
- [ ] Identify and integrate the actual CMP consent signal; obtain privacy review.
- [ ] Verify the relevant site data-layer events and success conditions.
- [ ] Configure the Pixel tag and approved events in the live GTM container.
- [ ] Complete `03_QA_AND_RELEASE_CHECKLIST.md`, publish an approved GTM version, and archive evidence.

## Completion record

| Item | Value |
|---|---|
| Pixel ID (non-secret) | Pending |
| Verified production GTM container | Pending |
| CMP and consent event | Pending |
| Website release / commit | Pending |
| GTM published version | Pending |
| Meta Test Events evidence | Pending |
| Privacy approval reference | Pending |
| Release owner / date | Pending |

