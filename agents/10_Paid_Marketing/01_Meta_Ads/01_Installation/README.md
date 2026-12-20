# Meta Pixel Installation Pack

This folder is the implementation handoff for adding Meta Pixel through the site's existing Google Tag Manager (GTM) architecture. It uses the Meta standard-event reference supplied with this task and the repository's analytics specification.

## Documents

1. `00_PLAIN_LANGUAGE_META_SETUP_GUIDE.md` — complete beginner-friendly instructions for site classification, Meta login and business assets, messaging, Pixel, all key user events, campaign launch, and QA. Start here.
2. `00_END_TO_END_SETUP_CHECKLIST.md` — short checklist version of business portfolio, Page/Instagram, ad account, dataset, Pixel, install, and launch steps.
3. `01_ACCOUNT_AND_TRACKING_CHECKLIST.md` — record readiness and launch-gate status.
4. `01_SITE_INSTALLATION_RUNBOOK.md` — detailed developer/GTM steps, consent, deployment, and rollback.
5. `02_EVENT_MAPPING.md` — semantic mapping between site events and Meta standard events.
6. `03_QA_AND_RELEASE_CHECKLIST.md` — Preview, Events Manager, production checks, and sign-off.
7. `04_IMPLEMENTATION_STATUS.md` — known repository facts, open dependencies, and implementation evidence.
8. `05_SITE_EVENT_INVENTORY.md` — button/control inventory and tracking rules for site actions.

## Current state

The 2 December 2026 release report supplied for this task records Pixel `1692368949192231` live in the site code since 13:42 IST, with loading gated on **Accept all**. It reports 16/16 production checks passing, `PageView` on eligible pages and `ViewContent` on job-detail pages. This workspace contains documentation and GTM exports, not the live website source or authenticated Meta account; the report evidence has not been independently reproduced here. See `04_IMPLEMENTATION_STATUS.md` for the remaining dataset-setting action and consent-aware Pixel Helper steps.

The GTM JSON export is an older blueprint with a paused placeholder Meta tag. Do not import or enable it for this release: the production Pixel is reported as directly installed in site code, and adding it through GTM could duplicate events or bypass consent.

## Site classification and messaging

The site is an independent job and career-information portal with exam-preparation resources, not a school or government employer. A campaign promoting job openings or a job-aggregation destination may still fall under Meta's Employment Special Ad Category; assess each ad and destination against Meta's current rules. “Messaging” is explained in the beginner guide: a Messenger/Instagram Direct/WhatsApp Business conversation is different from a click to the site's one-way WhatsApp or Telegram channel.

## Source references

- Meta help page supplied by the project: <https://www.facebook.com/business/help/402791146561655?id=1205376682832142>
- Supplied page text: Meta Pixel standard events and the base-code / per-event distinction.
- Site tracking contract: `../../../03_Analytics & Tracking Setup/006_EVENTS.md`
- Meta conversion principles: `../../../03_Analytics & Tracking Setup/007_CONVERSIONS.md`
- GTM tag specification: `../../../03_Analytics & Tracking Setup/005_TAGS.md`
- GTM export notes and placeholders: `../../../03_Analytics & Tracking Setup/010_GTM_Container_Export/000_README.md`
- Site analytics audit: `Audit_Reports/01_SEO_Audit_Review_2026-08-25/outputs/final-reports/13-analytics-tracking-audit-REPORT.md`

