# 10 — Paid Marketing

**Project:** Search Sarkari Naukri  
**Website:** https://www.searchsarkarinaukri.com

This folder is the working hub for paid acquisition planning, campaign setup, creative review, measurement, and reporting. Keep campaign changes and results documented here. Never store passwords, access tokens, payment details, or personal data in this repository.

## Folder structure

```text
10_Paid_Marketing/
├── README.md
├── 00_PAID_MARKETING_MASTER_PLAN.md
├── 01_Meta_Ads/
│   ├── README.md
│   ├── 01_Installation/ (account setup, site runbook, event inventory and QA)
│   ├── 02_Campaign_Operations/ (campaign briefs and creative log)
│   └── 03_Reporting/ (performance log)
├── 02_Other_Channels/
│   └── CHANNEL_PLANNING.md
└── 06_Monthly_Campaigns/TEMPLATE/ (monthly plan, campaign brief, results)
```

## Getting started

1. Complete the master plan and define the first measurable business outcome.
2. Confirm analytics events and consent behavior in `agents/03_Analytics & Tracking Setup/` before launching ads.
3. Complete the Meta account and tracking checklist. Record IDs and status only; keep credentials in the relevant secure account manager.
4. Write a campaign brief and have its audience, destination, budget, creative, and measurement reviewed.
5. Launch only after the landing page, tracking, policy review, and budget owner approval are ready.
6. Record each creative and campaign result in the CSV logs. Annotate material changes so results remain interpretable.
7. For month-by-month planning, duplicate `06_Monthly_Campaigns/TEMPLATE/` and use the copied folder for that month.

The Meta account and Pixel implementation handoff is in `01_Meta_Ads/01_Installation/`. Reusable monthly planning and reporting files are in `06_Monthly_Campaigns/TEMPLATE/`.

## Working rules

- Treat Meta Ads as the initial channel; use `02_Other_Channels/CHANNEL_PLANNING.md` to assess other channels before expanding.
- Use accurate, current job information and clearly identify the publisher. Do not imply government affiliation or guaranteed selection.
- Avoid targeting or copy that makes unsupported claims about employment, salary, eligibility, or outcomes.
- Send ads to relevant, functional pages. Check mobile usability, page speed, privacy notice, and conversion path before launch.
- Follow platform advertising policies and applicable privacy, consent, and consumer-protection requirements. Recheck current platform rules during campaign setup.
- Set a daily spend cap and a named owner for monitoring before enabling a campaign.
- Separate hypotheses from measured results; document date range, attribution settings, and any tracking caveats in reports.

