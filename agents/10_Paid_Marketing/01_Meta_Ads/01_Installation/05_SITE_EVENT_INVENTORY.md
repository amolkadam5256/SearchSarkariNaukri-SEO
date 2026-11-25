# Site Event and Button Inventory

This inventory is the implementation contract for Meta Pixel and a practical QA list for the site's interactive controls. Confirm actual controls, selectors, routes, and event names with the site developer; the website source is not included in this workspace. GTM should consume stable data-layer events rather than CSS selectors where possible.

**Important:** “Every button” does not mean every button should become a Meta conversion. Ordinary navigation and interface clicks do not represent a business outcome. Track meaningful user actions at the correct completion point, avoid sending sensitive data, and send only the events needed for a defined measurement purpose.

| Site area / control | Site event (analytics naming) | Meta event | When to fire | Important conditions |
|---|---|---|---|---|
| Any eligible page / SPA route | `page_view` | `PageView` | Once after a real initial page load or route transition | Consent gate; prevent GTM + app + history trigger duplicates. |
| Job detail opens | `job_view` | `ViewContent` | Once when the detail page is displayed | Optional public job ID/content type only; no inferred applicant attributes. |
| Search form submit / search button | `search` | `Search` | After valid search submission | Never send raw search term; omit if it can contain personal information. |
| Filter apply control | `filter_apply` | None by default | Once after the user applies a filter | Keep as internal analytics unless there is an approved Meta use case; don't send free-form filter values. |
| Sort control | `sort_change` (if implemented) | None | When selected sorting is applied | Internal usability metric only. |
| Pagination / load more | `pagination_click` or `load_more` | None by default | After next results load successfully | Avoid sending every low-value UI action to Meta. |
| Apply Now / official recruiter link | `job_apply` or `outbound_click` | None by default | On successful outbound navigation/click measurement | Click is not an application submission; never label `SubmitApplication`. Track official destination domain only where needed. |
| Save/bookmark job | `bookmark_job` | None | After save action succeeds; track remove separately if useful | No `CompleteRegistration`/`Lead`; do not attach account/email identifiers. |
| Share job button | `share_job` | None | When the share action succeeds/opens the share target as designed | Internal engagement; avoid target URL with tracking or user tokens. |
| WhatsApp button | `whatsapp_click` | None | When the user intentionally opens the contact/community link | Do not call this `Contact` unless it starts a genuine direct conversation with the business and that mapping is approved. |
| Telegram button | `telegram_click` | None | When the user opens the Telegram destination | Community join is not a website registration unless completion is measured and verified. |
| Email link | `email_click` | None | On explicit email-link activation | Do not emit contact success; opening an email app does not prove a message was sent. |
| Download notice/admit card/result/PDF | `download` | None | After download begins or completes, consistently defined | Public file type only; do not send private query values or personal file names. |
| Signup/job alert form open | `signup_start` (optional internal) | None | Form opened | Never fire a completion event on form open. |
| Signup/job alert successful opt-in | `newsletter_signup` / `registration_success` | `CompleteRegistration` | Only after server/app confirms successful opt-in | Consent gate; don't pass email/name/phone to Pixel. Be clear about what user signed up for. |
| Contact form successful submission | `contact_submit` | `Contact` or `Lead` | Only after confirmed successful submission; choose semantic match | `Lead` only if the person knowingly submits details for follow-up. Do not send the form fields. Don't fire both for one action. |
| Contact form validation error | `form_error` | None | When submission fails validation/server-side | No success conversion. Keep error message free of entered values. |
| Login / account creation (if site supports it) | `login_success` / `registration_success` | `CompleteRegistration` only for completed registration | After confirmed account creation | Login itself is not a new registration; don't send identifiers. |
| Job alert subscription (if distinct from account registration) | `alert_subscribe` | `CompleteRegistration` only if true completed subscription and selected as primary outcome | After confirmed subscription | Do not fire on button click alone. Check consent and avoid contact details. |
| Video play (if any) | `video_start` | None | On deliberate playback | Internal engagement unless a specific campaign use case justifies Meta event. |
| Menu, logo, breadcrumb, back-to-top, tab, accordion, modal close | Existing UI event only if needed | None | UI interaction | Not a conversion; no default Pixel event. |
| Ad CTA to landing page | Campaign UTMs + `page_view` | `PageView` (consented) | Landing-page view | UTM values identify campaign/creative; no PII in URL. |

## Event implementation rules

1. Keep site data-layer events platform-neutral and named in lowercase `snake_case`, consistent with `agents/03_Analytics & Tracking Setup/006_EVENTS.md`.
2. GTM maps those events to Meta's exact standard names and title casing, such as `PageView`, `ViewContent`, `Search`, `Lead`, `Contact`, and `CompleteRegistration`.
3. For actions that can fail, emit the completion event only after the website confirms success. Track the attempted action separately in internal analytics if useful.
4. Ensure each action has one event owner and one trigger. Avoid simultaneous direct code, GTM, CMS/plugin, and Meta partner integration sends.
5. Do not configure `Purchase`, `AddToCart`, `InitiateCheckout`, `AddPaymentInfo`, `Donate`, `StartTrial`, `Subscribe`, `Schedule`, `FindLocation`, or `SubmitApplication` unless an actual matching feature exists and has its own approved specification.

