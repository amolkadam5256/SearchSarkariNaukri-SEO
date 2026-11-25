# Meta Ads Account and Pixel Setup — End-to-End

This is the short checklist for setting up Meta and installing its Pixel on SearchSarkariNaukri. For plain-language explanations, the site classification, messaging definitions, and detailed login and event instructions, start with `00_PLAIN_LANGUAGE_META_SETUP_GUIDE.md`. Meta's interface labels can change; follow the current on-screen flow and record what you actually see. Do not create duplicate business portfolios, Pages, Instagram accounts, ad accounts, datasets, or Pixels if the business already owns them.

## Phase A — Gather ownership and business information

- [ ] Confirm the legal/business owner, brand name, website, business email, country, currency, billing owner, and people authorized to administer the assets.
- [ ] Search existing Meta Business Suite/Business Settings accounts for SearchSarkariNaukri assets before creating anything.
- [ ] Agree who owns the assets long term. Assets should belong to the business rather than an individual staff member or agency.
- [ ] Identify the privacy contact, website developer, GTM owner, analytics owner, and campaign approver.
- [ ] Prepare the current privacy policy and contact/support information for the website.

## Phase B — Create or secure the business portfolio

1. Sign in to Meta Business Suite using the real account of an authorized business representative. Meta business portfolios are managed by real people; do not share personal login credentials.
2. If no portfolio exists, use the current Meta Business Suite flow to create one with the correct business name and business contact information. Confirm the email and any requested business details.
3. Turn on two-factor authentication for all people with business access. Secure recovery email/phone and enable business security notifications.
4. Add a second trusted business administrator for continuity, then grant everyone else only the asset/task access they need. Review access periodically and remove leavers promptly.
5. Complete business verification if Meta requests it or if the account's needed features require it. Submit only accurate documentation through Meta's secure interface.

## Phase C — Connect Facebook, Instagram, website, and ad account

- [ ] Connect the official Facebook Page. If none exists, create one that clearly represents the site/business before running ads.
- [ ] Connect the official Instagram professional account, if the business has one and intends to advertise on Instagram. Ensure the business controls the login and recovery methods.
- [ ] Add/confirm `https://www.searchsarkarinaukri.com/` as the business website in business information.
- [ ] Create or connect one business-owned ad account. Set its country, time zone, and currency carefully; these may be difficult or impossible to change later. Current campaign reporting needs India/Kolkata local time and the billing currency selected by the owner.
- [ ] Configure billing only after the budget owner confirms the account, spend controls, payment method, and billing responsibility.
- [ ] Verify domain ownership using an available Meta-supported verification method if required for the account's web event configuration. Coordinate DNS/site changes with the website owner; do not place verification tokens in this repository.
- [ ] Assign Page, Instagram, ad account, and data source access to the minimum necessary people. Do not give an agency ownership if partner access is sufficient.

## Phase D — Create or select the Pixel/dataset

1. Open Events Manager for the correct business portfolio.
2. Check existing data sources first. Select the site's existing Pixel/dataset if the business already owns the correct source; avoid making a second source for the same website.
3. If no suitable source exists, use the current Events Manager flow to connect a new data source for a website. The interface may call the source a Pixel, dataset, or data source. Name it clearly, for example `SearchSarkariNaukri Website`.
4. Connect the source to the correct business-owned ad account and assign the developer/analytics operator the necessary access.
5. Record its numeric ID in the secure business system and in the non-secret deployment record at `04_IMPLEMENTATION_STATUS.md`. Never store access tokens or login information here.
6. Use the web setup path. Do not install Meta's partner plugin or a second direct code snippet when GTM is the agreed implementation route.

## Phase E — Install through website GTM

Follow `01_SITE_INSTALLATION_RUNBOOK.md` and `03_QA_AND_RELEASE_CHECKLIST.md`:

1. Obtain the site application repository/staging access. This SEO documentation workspace does not contain the application code.
2. Verify/fix GTM on ordinary human website traffic first. Existing audit evidence says normal-user requests did not load GTM/GA4, so resolve that independent site-delivery issue before claiming Pixel setup complete.
3. Connect the actual CMP to GTM. The documented consent-update tag is only a paused stand-in; do not infer that a real CMP is active.
4. Add the current official Meta base implementation to the existing reserved GTM tag, set the real Pixel ID, and gate it with the approved marketing consent state.
5. Add only the event tags approved in `02_EVENT_MAPPING.md`. Trigger from confirmed data-layer events; do not fire a generic conversion on every button click.
6. Keep tags paused until preview testing passes, then publish a named GTM version with the required owner approvals.

## Phase F — Test and activate

- [ ] GTM Preview confirms the right tag fires once on allowed page views and stays silent when consent is not granted/rejected/withdrawn according to the approved CMP behavior.
- [ ] Meta Events Manager Test Events receives the expected test events from the intended source.
- [ ] Validate homepage, listings, detail pages, search, filters, external application links, downloads, and any real signup/contact flow.
- [ ] Confirm no raw personal data, raw search text, private account values, or sensitive inference appears in event payloads or URLs.
- [ ] Confirm no duplicate Pixel, no double page view, and no false `Lead`, `CompleteRegistration`, or `SubmitApplication` event.
- [ ] Review data-source diagnostics and document unresolved warnings.
- [ ] Publish only after developer, analytics, privacy, site owner, and budget owner approvals appropriate to each change.
- [ ] Verify live production behavior in a clean browser and record the evidence location and GTM version.

## Phase G — Prepare for campaigns

- [ ] Set account spend limits/notifications and a named daily monitoring owner.
- [ ] Create an approved campaign brief with the actual outcome being tested, audience, destination, creative, budget cap, schedule, and pause rules.
- [ ] Ensure the ad and landing page accurately describe SearchSarkariNaukri as an information service. Do not imply government affiliation, promise selection, or claim that an ad click submits a job application.
- [ ] Start with an approved controlled test. Review after a meaningful data window; do not optimize to an unverified event.
- [ ] Use the monthly campaign folder template for planning and reporting.

## Meta references

- [Meta Business Suite setup and business portfolio overview](https://eventsmanager.facebook.com/business/learn/lessons/introduction-meta-business-suite) — portfolio creation, linking assets, managing users and business information. Meta notes its interface examples may change.
- [Meta Pixel standard events](https://www.facebook.com/business/help/402791146561655?id=1205376682832142) — reference supplied by the project; login may be required.
- [Meta Pixel and Conversions API event overview](https://developers.facebook.com/docs/facebook-business-extension/fbe/guides/pixel-events/) — distinguishes browser Pixel events from server-side Conversions API events.
- [Meta Business asset management overview](https://developers.facebook.com/docs/business-management-apis/business-asset-management/overview/) — ownership and access model for business assets.
- [Meta account protection guidance](https://en-gb.facebook.com/business/protecting-businesses) — two-factor authentication and reviewing business access.

