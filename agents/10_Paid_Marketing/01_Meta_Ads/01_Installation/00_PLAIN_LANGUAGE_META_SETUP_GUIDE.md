# SearchSarkariNaukri — Plain-Language Meta Setup Guide

**Purpose:** Follow this guide to prepare Meta Business Suite, Facebook/Instagram advertising, website measurement, and messaging for SearchSarkariNaukri.  
**Site type:** Independent government-job and career-information portal, with exam-preparation resources. It is not a school, college, government department, recruiter, or application-processing service.  
**Important status:** This is a setup guide. It does not mean a Meta account, Pixel, or website code has already been created or installed.

## 1. What this website is — and how to describe it

The live site describes itself as an independent portal that helps people find government recruitment notices, eligibility information, results, admit cards, exam resources, and links to official application portals. It says candidates must apply on the recruiting authority's official site, and that SearchSarkariNaukri does not collect application fees or process applications. The site's study materials and exam preparation content are supporting resources; the main service is job and recruitment information.

Use accurate wording in the Meta Page, ads, messages, and landing pages:

- “Independent government-job information portal” or “job and exam information portal.”
- Say that the official recruiting authority's notice and application portal are final.
- Do not imply government ownership, endorsement, or partnership.
- Do not say SearchSarkariNaukri provides a job, guarantees selection, submits applications, or collects official application fees.
- Check vacancy numbers, deadlines, qualification, salary, and other current claims against the official notice before an ad runs.

### Meta's Employment category is separate from the site's business description

The site is not an employer or school, but a paid ad that promotes or directly links to job opportunities or a job-board/aggregation service can still fall under Meta's **Employment Special Ad Category**. Meta's materials describe employment ads as including job opportunities and job-board or aggregation-service promotions. Select the category when the actual campaign and destination meet Meta's current definition. An ad only about general study resources may be treated differently, but assess the ad and landing page together in the live Ads Manager flow. Do not call a job listing an “education ad” to avoid an employment category. Meta's category and targeting rules can vary by market and change; check the current policy and account prompt for each campaign.

## 2. What “messaging” means

People use “messaging” for two different things. Keep them separate in planning and reporting.

| Term | What it means | SearchSarkariNaukri example | How to measure |
|---|---|---|---|
| Meta messaging ad | An ad starts a conversation in Messenger, Instagram Direct, or WhatsApp Business | “Message us on WhatsApp to ask about using the site” — only if staff actually answer there | Choose a Messages/engagement destination in Ads Manager if available; use Meta's conversation reporting. Do not count a website button click as a completed conversation. |
| Website messaging/contact button | A visitor taps a site's contact method | Contact email, or a link to WhatsApp | Record a simple click event for site analytics. Count `Contact` only when the action really starts a direct conversation with the business and this is the approved conversion. |
| WhatsApp Channel | A broadcast channel where the site posts updates; it is not a private support inbox | The site's “Join Job Alert Community” WhatsApp Channel link | Track `whatsapp_channel_click` as an outbound click in site analytics. A click does not prove that the user joined or messaged the business. |
| Telegram Channel | A broadcast channel on Telegram, outside Meta's messaging products | The site's Telegram channel link | Track `telegram_channel_click` as an outbound click in site analytics. It is not a Meta message or website registration. |

**Recommended starting point:** Unless SearchSarkariNaukri has a staffed Messenger, Instagram Direct, or WhatsApp Business inbox and a clear support process, do not select a messages objective. Start with a website destination and an accurately measured website outcome. Do not route a “Message us” ad to a one-way WhatsApp/Telegram broadcast channel and report it as a conversation.

## 3. Prepare before opening Meta setup

Have these details available. If something is not known, stop and get the correct owner to provide it rather than guessing.

- Business/brand name and legal business contact information.
- Official website: `https://www.searchsarkarinaukri.com/`.
- Business-controlled email and recovery methods.
- Existing Facebook Page and professional Instagram account, if already created.
- Authorized account owner, second administrator, campaign operator, developer, analytics owner, privacy contact, and budget approver.
- Business-owned ad account or decision to create one; owner-approved country, time zone, currency, billing contact, and spend cap.
- Actual GTM container verified on the live site (the repository documents `GTM-TC789H5W`, but that must be checked against the live site/account).
- A working consent-management platform (CMP) and the actual marketing-consent signal to pass to GTM.
- Pixel/dataset ID if one already exists; do not create a duplicate.
- Working website application repository and staging environment for the developer. They are not included in this SEO documentation workspace.
- Privacy policy and the owner who can approve Meta tracking/data use.

## 4. Create or sign in to Meta securely

### 4.1 Sign-in identity

1. Use the real Facebook or Instagram account of the authorized person who will administer the business. Meta business portfolios are administered by individual people.
2. Do not create a fake person, a shared “marketing login,” or a duplicate personal profile. Never send a password or one-time login code in chat, email, or this repository.
3. Turn on two-factor authentication for the personal Facebook/Instagram profile and secure its recovery email and phone.
4. Keep a second trusted person as a business admin for continuity. Give other team members only the access they need.
5. Save recovery codes in the organization's password manager. Review sign-ins and business notifications.

### 4.2 Find an existing business first

1. Go to Meta Business Suite in a desktop browser and sign in.
2. Use the business selector to inspect portfolios already available to the business.
3. In Settings, check business information, People, Pages, Instagram accounts, Ad accounts, and Data Sources. Search for SearchSarkariNaukri and the website domain.
4. If the business already owns a suitable portfolio, Page, ad account, or dataset, request access or use that asset. Do not make duplicates just because an existing asset is not currently visible to you; ask its owner to grant access.

### 4.3 Create a Business Portfolio only if none exists

1. In Meta Business Suite, choose **Create new account** / **Create business portfolio** (the exact label can change).
2. Enter the business portfolio name, the administrator's real name, and business email.
3. Confirm the email and complete the on-screen security checks.
4. Open Business Settings / Settings → Business info. Enter the correct business details and website.
5. Turn on business notifications and any required security settings.
6. Invite a second trusted admin. Invite the marketing operator, developer, and analyst as individual people, then assign only the business assets and tasks they need.
7. If Meta offers business verification and it is required or useful for the account, the authorized owner should submit accurate proof through Meta's secure flow.

## 5. Add or connect the business assets

### Facebook Page

1. In Settings → Accounts → Pages, look for the official SearchSarkariNaukri Page.
2. If it exists, connect/request access to the Page owned by the business. Do not create another Page to bypass access.
3. If no Page exists, create one for the independent information portal. Use the matching brand name, official site URL, logo, support contact, and accurate “About” description. Do not use government seals or wording that suggests official government status.
4. Grant the campaign operator content/ad tasks and keep full Page control with trusted administrators.

### Instagram account (optional)

1. If an official SearchSarkariNaukri Instagram account exists, confirm the owner and recovery details.
2. Convert/connect it as the appropriate professional account through Meta's current interface, then connect it to the correct business portfolio and Page.
3. If no official account exists, Instagram advertising is not a reason by itself to create a misleading or empty brand profile. Create and complete an official profile only when the business is ready to maintain it.

### Ad account

1. In Settings → Accounts → Ad accounts, inspect existing business-owned accounts first.
2. Use the business-owned account or create one only if the portfolio is eligible and no suitable account exists.
3. Select the country, reporting time zone, and currency carefully. These settings may be difficult or impossible to change. Ask the account/billing owner to confirm them before creation.
4. Assign the campaign operator advertiser access and the finance owner billing access. Keep the number of ad account admins small.
5. Do not add a payment method or enable spending until the budget owner has approved the account and test budget. Set any available account spend cap and billing alerts.

### Domain and website

1. Confirm that `searchsarkarinaukri.com` is controlled by the business.
2. In Business Settings → Brand Safety / Domains (label may change), add the exact site domain if the account's current web setup requests verification.
3. Use a verification method Meta currently offers (DNS, HTML file, or meta tag, as available). Coordinate DNS or site code changes with the site owner. Do not publish a verification token in this repository.
4. Verify ownership in Meta after placing the record. Record the verification method and date in the secure business record.
5. Domain verification proves control; it does not mean the Pixel is installed or that events are working.

## 6. Create or select the Pixel/dataset

Meta may call the source a **Pixel**, **dataset**, or **data source** in different screens. The browser website tracking source is still commonly called Meta Pixel.

1. Open Events Manager from Meta Business Suite / All tools.
2. Select the correct Business Portfolio.
3. Inspect existing data sources for a Pixel already associated with SearchSarkariNaukri. Prefer the existing business-owned source if it is correct.
4. If none exists, select **Connect data** / create a web data source and follow the website setup flow. Name it clearly, for example `SearchSarkariNaukri Website`.
5. Choose the web/Pixel setup. Do not install a partner plugin or a second base code because GTM is the agreed site installation route.
6. Assign the source to the business ad account and the people who need to configure or review it.
7. Copy the numeric Pixel/dataset ID into the secure account record and the non-secret implementation status sheet. Never store access tokens, passwords, recovery codes, or payment details here.
8. Do not configure Conversions API in this initial setup. Server-side tracking needs separate technical design, data handling approval, event IDs, and deduplication tests.

## 7. Install the Pixel on the website through GTM

### Current project facts to account for

- This workspace contains analytics documentation, not the live site application's source code.
- The repository's GTM export has a paused Meta base tag with a placeholder Pixel ID.
- The analytics audit found GTM/GA4 absent from ordinary-user network traces and said normal-user installation was unverified.
- The GTM consent-update tag is documented as a stand-in; a real CMP signal has not been verified here.

For these reasons, the actual deployment requires a website developer and the authorized live GTM/Meta account owners. Follow the full technical detail in `01_SITE_INSTALLATION_RUNBOOK.md`.

### Implementation order

1. Ask the developer to confirm whether `GTM-TC789H5W` is on normal site pages for human visitors. Check the website source, not only this export file.
2. Fix and validate the site's GTM loader if it is absent before configuring Meta. Avoid bot-only tracking.
3. Identify the site's CMP and its real marketing/advertising consent state. If no CMP/approved consent integration exists, do not activate Pixel tags; ask the owner to implement and approve it first.
4. In GTM create a new workspace. Do not overwrite the live container or publish an unreviewed container export.
5. Open the existing reserved Meta tag. Insert the actual Pixel ID and use Meta's current official base implementation or an approved maintained GTM template.
6. Gate the tag using the actual CMP advertising/marketing consent signal. A Google Consent Mode setting alone does not prove Meta is consent-gated.
7. Send one `PageView` per eligible page view/route change. Make sure both a page-load trigger and a single-page-app history trigger are not counting the same view twice.
8. Add only events in the approved mapping table below. Use the site's stable data-layer event, not a fragile button CSS selector, wherever possible.
9. Use GTM Preview, browser network inspection, Meta Events Manager Test Events, and the site QA checklist. Keep tags paused until all tests and approvals pass.
10. Publish a clearly named GTM version; record the release, Pixel ID, GTM version, consent behavior, and evidence location.

## 8. Track site sign-up, login, and actions correctly

The public site says users can save/bookmark jobs in a candidate account and set deadline reminders. Confirm the actual current flows with the developer before creating triggers.

| User action | Site analytics event | Meta Pixel event | Exact fire rule |
|---|---|---|---|
| New account form opened | `registration_start` (optional internal) | None | Not a completed registration. |
| New account successfully created | `registration_success` | `CompleteRegistration` | After server confirms account creation. Fire once. Do not send email, phone, name, or account ID. |
| Existing account logs in | `login_success` | None by default | Internal site analytics only. A login is not a new `CompleteRegistration` conversion. |
| Password reset requested/completed | `password_reset` (if needed) | None | Never send the account identifier or reset token. Usually not a marketing conversion. |
| Job saved successfully | `bookmark_job` | None by default | After save succeeds. Never label this a lead or registration. |
| Job removed from saved list | `bookmark_remove` (if needed) | None | After removal succeeds. |
| Deadline reminder successfully set | `reminder_set` | None by default | Only after confirmed save. Do not pass the reminder date or job seeker details unless specifically approved and needed. |
| Visitor clicks Apply / official application link | `job_apply` or `outbound_click` | None by default | A click leaving this portal does not prove an application was submitted. Do not fire `SubmitApplication`. |
| Newsletter/job-alert signup successfully confirmed | `newsletter_signup` | `CompleteRegistration` only if this is the agreed registration goal | After confirmed opt-in. Do not pass contact details. Ensure the form text explains the subscription. |
| Contact form successfully sent | `contact_submit` | `Contact` or `Lead` only where semantically true | `Contact` for a genuine contact interaction; `Lead` only when the user knowingly requests follow-up. Do not send form fields. |

If actual product behavior differs, update the event inventory before building the tag. Do not send events for buttons that do not exist or flows that have not been verified.

## 9. Complete event tracking plan

Meta's event names use Meta's standard capitalization. The website's internal analytics events stay lowercase `snake_case`; GTM maps one to the other. A Pixel standard event should describe a real action, not just an important-sounding button.

| Site behavior | Internal event | Meta event | Use it? |
|---|---|---|---|
| Eligible page/route viewed | `page_view` | `PageView` | Yes, once per consent-eligible view. |
| Job page read | `job_view` | `ViewContent` | Yes if job-detail content view is a useful optimization/measurement event. |
| Search submitted | `search` | `Search` | Optional; never pass raw search text. |
| Account registration completed | `registration_success` | `CompleteRegistration` | Yes only after successful account creation, not login/form start. |
| Job alert/newsletter opt-in | `newsletter_signup` | Usually `CompleteRegistration` if selected as the real signup goal | Only after confirmed opt-in; keep separate if this is not account creation. Choose one clear primary event. |
| Genuine follow-up request | `contact_submit` | `Lead` | Only when visitor intentionally asks the business to contact them and submission succeeds. |
| Genuine direct support conversation | `contact_start` | `Contact` | Only if the action is to contact SearchSarkariNaukri directly, not merely join a broadcast channel. A button click cannot prove the conversation happened. |
| Filter, sort, pagination, load more | `filter_apply`, `sort_change`, etc. | None by default | Keep these in site analytics. |
| Save/share/download job information | `bookmark_job`, `share_job`, `download` | None by default | Keep in site analytics unless a specific approved use requires a Meta custom event. |
| WhatsApp Channel / Telegram channel tap | `whatsapp_channel_click` / `telegram_channel_click` | None by default | These are outbound joins, not inbox messages, leads, or confirmed subscriptions. |
| Official application outbound click | `job_apply` / `outbound_click` | None by default | Not a submitted application; don't use `SubmitApplication`. |
| Purchase, checkout, donation, paid subscription, appointment, product wishlist/cart | matching site event | Matching Meta event | Not part of the documented portal model; don't create these as placeholders. |

### Event data and privacy rules

- Do not send email, phone, name, password, reset token, candidate account ID, application ID, raw search phrases, or form text to Meta through event parameters.
- Do not send inferred age, gender, caste, disability, health, exam performance, employment status, financial status, or other sensitive personal inferences for targeting.
- Do not place personal data in URL query strings. Pixel may collect the page URL automatically; inspect actual network payloads, especially on search/account routes. Where URLs contain user-entered or private data, the developer must prevent those values from being transmitted and re-test.
- Use public job identifiers only if needed; avoid sending complete official application URLs with query strings.
- Do not send `value`/`currency` for a free informational page view, channel click, or job alert.
- Do not fire both `Lead` and `CompleteRegistration` for the same signup unless they represent two distinct, intentional steps and the measurement plan explicitly defines them.
- If two separate systems later send the same event (browser Pixel plus server CAPI), design shared event IDs and test deduplication first.

See `05_SITE_EVENT_INVENTORY.md` for the per-control inventory and `03_QA_AND_RELEASE_CHECKLIST.md` for test cases.

## 10. What to do with WhatsApp/Messenger/Instagram messaging

### If SearchSarkariNaukri wants real questions answered

1. Decide which inbox is actually staffed: Messenger, Instagram Direct, or WhatsApp Business (not a personal number or broadcast channel).
2. Publish hours, response owner, escalation path, and an honest description of the help offered. Do not promise eligibility confirmation or official recruitment support if the business cannot provide it.
3. Connect the inbox/account to the right business portfolio. Give the responder access only to messages they need.
4. Create a separate messaging test campaign if the business wants conversations. Choose the appropriate message destination in the current Ads Manager interface and send a test message from a separate user account.
5. Confirm the conversation opens in the intended inbox, staff can respond, privacy information is appropriate, and the contact can be handed off or closed.
6. Report conversations using Ads Manager's messaging results. Do not count a `whatsapp_click` Pixel event as a conversation or a lead.

### If it only wants to grow the WhatsApp/Telegram update channels

Use an ad that clearly says “Join the job alert channel,” links to the correct public channel, and measures landing-page/outbound clicks. A visitor who taps the link may or may not join; the website cannot reliably confirm a channel subscription. Don't call this direct messaging, customer support, or a completed registration.

## 11. Create and check the first campaign

Do not create a live campaign until budget and launch approvals exist.

1. In Ads Manager, select the correct portfolio, Page, Instagram identity (if used), and ad account.
2. Create a campaign using an objective that matches the real goal and the options currently available in the account. For measured site visits, choose the appropriate traffic/website destination setup; for a real staffed inbox, use an appropriate messaging flow. Do not select a conversion event just because it appears in the menu.
3. Review whether the ad promotes or directly links to job opportunities/job-board listings. If it meets Meta's employment definition, mark **Employment** Special Ad Category as required in the live campaign flow. Follow its targeting restrictions; never try to bypass them.
4. Set geography and language to the actual service area and supported content. Use broad, inclusive audience settings that comply with any special-category limits. Do not target/exclude based on protected or sensitive characteristics.
5. Choose placements and creative. Preview each format. Check the landing page on a mobile browser.
6. Use a stable UTM scheme such as `utm_source=meta`, `utm_medium=paid_social`, `utm_campaign=YYYY-MM_goal_audience`, and `utm_content=creative_slug`. Do not put names, emails, or raw search data in UTMs.
7. Enter approved start/end dates, daily/total spending cap, and monitoring owner. Ask the budget owner to verify the amount and currency before publishing.
8. Review the final ad, destination, special category, budget, and disclaimers. Submit for review only after approvals.
9. Monitor first delivery, spend, destination health, comments/inbox, event quality, and policy status. Pause if the page is broken, information is inaccurate, spend exceeds the agreed cap, or tracking/privacy behavior is wrong.
10. Record the hypothesis and outcomes in the monthly plan and reporting template.

## 12. Test sign-up and all important site actions

Use a staging environment/test account if available. Have a developer or analytics owner observe GTM Preview and Events Manager Test Events.

- [ ] No choice yet / reject marketing consent: Pixel behaves exactly as the approved CMP rules require.
- [ ] Accept marketing consent: one Pixel initialization and one `PageView` per page/route.
- [ ] Change page or route: one additional page view, no duplicate.
- [ ] Open a job detail: one `ViewContent` if enabled.
- [ ] Submit a search: one `Search` if enabled; network request has no raw search phrase.
- [ ] Apply a filter, sort, paginate: internal analytics event behaves as defined; no accidental lead conversion.
- [ ] Save and remove a job: site state succeeds; no registration or lead event fires.
- [ ] Set and remove a reminder: site state succeeds; no false conversion fires.
- [ ] Click official application link: record outbound navigation as specified; no `SubmitApplication` fires.
- [ ] Complete new account registration: one `CompleteRegistration` only after server confirmation.
- [ ] Log in to an existing account: no new registration conversion.
- [ ] Submit and fail a form: no success conversion.
- [ ] Complete a genuine contact/signup form: only its approved event fires after confirmed success.
- [ ] Tap WhatsApp/Telegram channel: outbound click is recorded internally; do not count a join or direct conversation without confirmation.
- [ ] Consent withdrawn: future tags stop according to approved CMP design.
- [ ] Check browser network payloads for personal data, raw user text, query string leakage, duplicate Pixel, and duplicate events.
- [ ] Events Manager Test Events shows the correct source, event names, and parameters.

When checks pass, publish a named GTM version and save evidence without capturing visitor information. Use the QA checklist sign-off table.

## 13. Suggested reporting definitions

- **Reach / impressions:** delivery measures in Ads Manager; not proof someone visited the site.
- **Link clicks:** taps/clicks on the ad link; not necessarily a loaded page.
- **Landing page views:** destination loaded according to Meta's measure; compare with site analytics cautiously.
- **Content views:** Pixel `ViewContent` for a job detail page; not an application.
- **Registration:** confirmed account creation only, if the site has that flow and the business chooses it as a goal.
- **Lead:** confirmed follow-up request only, not a channel join or apply-link tap.
- **Messaging conversation:** actual conversation results in the selected supported inbox, not merely a click to open WhatsApp/Telegram.
- **Official application:** only the recruiting authority can confirm actual submission. SearchSarkariNaukri should not report its outbound click as an application completion.

Write down the report date range, timezone, currency, attribution setting, consent/tracking limitations, and any changes made during the period.

## 14. Existing project references

- Technical site event list: `../../../03_Analytics & Tracking Setup/006_EVENTS.md`
- Conversion planning: `../../../03_Analytics & Tracking Setup/007_CONVERSIONS.md`
- GTM tag design: `../../../03_Analytics & Tracking Setup/005_TAGS.md`
- Current Pixel placeholder/export note: `../../../03_Analytics & Tracking Setup/010_GTM_Container_Export/000_README.md`
- Current installation status: `04_IMPLEMENTATION_STATUS.md`
- Full event/control inventory: `05_SITE_EVENT_INVENTORY.md`
- Live site home: <https://www.searchsarkarinaukri.com/>
- About the site: <https://www.searchsarkarinaukri.com/about>
- Contact page: <https://www.searchsarkarinaukri.com/contact>

## 15. Meta help references

- [Meta Business Suite setup](https://eventsmanager.facebook.com/business/learn/lessons/introduction-meta-business-suite) — business portfolio creation, linking Facebook/Instagram assets, people access, and business information. Meta notes that screen examples can change.
- [Meta Pixel standard events](https://www.facebook.com/business/help/402791146561655?id=1205376682832142) — the standard event reference supplied for this project.
- [Pixel and Conversions API event overview](https://developers.facebook.com/docs/facebook-business-extension/fbe/guides/pixel-events/) — distinguishes browser Pixel events from server-side Conversions API.
- [Business asset management](https://developers.facebook.com/docs/business-management-apis/business-asset-management/overview/) — business asset ownership and access concepts.
- [Meta account protection](https://en-gb.facebook.com/business/protecting-businesses) — account security, two-factor authentication, and access reviews.
- [Meta Advertising Standards learning material](https://en-gb.facebook.com/business/learn/lessons/advertising-standards-best-practices) — Special Ad Category overview, including employment-related ads.
- [Meta Ads campaign documentation: special ad categories](https://developers.facebook.com/docs/graph-api/reference/ad-campaign/) — explains declaring Housing, Employment, and Credit categories for relevant campaigns.

