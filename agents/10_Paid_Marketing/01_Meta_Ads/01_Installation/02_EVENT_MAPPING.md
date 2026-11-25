# Meta Pixel Event Mapping for SearchSarkariNaukri

Map the site's actual data-layer events to Meta standard events based on meaning. The Meta event names below are the canonical Meta names; the site's analytics events remain lowercase `snake_case`. A GTM tag translates between them. Fire only after the described action truly occurs and the consent gate allows it.

| Site action / data-layer event | Meta standard event | Mapping decision |
|---|---|---|
| Eligible page view | `PageView` | Base Pixel event, once per page/route view. |
| Open a job detail page (`job_view`) | `ViewContent` | Suitable if the page is a meaningful content detail. Optional content parameters should be non-sensitive and minimal, such as a stable public job ID and content type. |
| Submit an on-site search (`search`) | `Search` | Fire after an actual search submission. Do not send raw free-text `search_term` to Meta; it could contain personal data. If useful, pass a reviewed, non-sensitive category value only. |
| Successful opt-in to job alert/email updates (`newsletter_signup`) | `CompleteRegistration` | Only if the user completes a genuine registration/opt-in. Do not fire on opening a form or clicking submit before success. |
| Contact request successfully sent (`contact_submit`) | `Contact` or `Lead` | Choose one after confirming the real workflow: `Contact` for contacting the organization; `Lead` only when the user knowingly submits information for follow-up. Avoid firing both for one action. |
| Click to official job application destination (`job_apply` / outbound click) | No default standard conversion | This site appears to provide job information and may redirect to an external recruiter. A click is not a submitted application. Track as a custom event only if justified and reviewed; do not map to `SubmitApplication`. |
| Save/bookmark job (`bookmark_job`) | No default standard conversion | Useful as an analytics engagement event; Meta has no directly equivalent standard event. Do not label as registration or lead. |
| Add to cart, payment, purchase, donation, trial, subscription, appointment booking, location search, product customization, wishlist | Corresponding commerce standard event | Not applicable to the documented job-information business model unless an actual feature is introduced and verified. Do not emit these events as placeholders. |

## Parameter rules

- Use Meta's documented standard event spelling/casing (for example `ViewContent`, `CompleteRegistration`).
- Do not pass raw search text, email, phone number, name, job seeker profile data, or account identifiers in event parameters.
- Do not include URL query strings in `content_name`, destination, or custom parameters. Strip tracking and user-specific query values when constructing any safe URL field.
- Do not send job eligibility, exam result, employment status, or other sensitive inferences for audience creation.
- Use `value` and `currency` only for real monetary actions with truthful amounts. Do not send zero-dollar purchase events to represent job views or clicks.
- Document any custom event in the campaign brief and obtain approval before use.

## Event deduplication

One user action must produce one browser event. Check for duplicate firing from overlapping GTM triggers, app-level `fbq` code, browser-history changes, or a second Pixel. If a separately approved server-side Meta integration is ever deployed, implement a shared event ID and test Meta deduplication; do not assume that browser and server copies deduplicate automatically.

