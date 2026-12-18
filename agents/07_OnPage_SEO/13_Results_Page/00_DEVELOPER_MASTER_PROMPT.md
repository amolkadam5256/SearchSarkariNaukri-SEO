# Developer handoff

[Developer index](README.md) · [Master plan](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md) · [Task tracker](10_TASK_TRACKER.md)

Plan references · [1. Executive summary](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#1-executive-summary) · [2. Project objectives](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#2-project-objectives) · [18. Implementation roadmap](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#18-implementation-roadmap) · [19. Developer acceptance criteria](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#19-developer-acceptance-criteria) · [20. Final launch checklist](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#20-final-launch-checklist)

## Instructions for the implementing developer or coding agent

Work in the application repository once implementation is authorized. Start at A1. Read the linked plan and the instructions for the selected ticket. Record which production observations still reproduce. Treat examples as staging fixtures and preserve working routes, languages, user preferences and current content.

1. Identify the route owner, rendering pipeline, API, models, editor, test commands and deployment controls. Record file paths and call sites in the discovery worksheet. If only the SEO workspace is present, keep work at specification level.
2. Reproduce the issue before editing. Add a failing test or a precise manual reproduction with expected and observed output.
3. Deliver one reviewable change at a time. Reuse the existing components, translation system, design tokens, data access layer and analytics wrapper. Keep optional features disabled until dependencies pass.
4. Implement the smallest end-to-end slice first. Trace one existing detail from initial HTML through the listing, authority link and sitemap. Expand only after the same record survives hydration.
5. Run the repository's relevant checks and the ticket-specific tests. Report failures and skipped checks explicitly. Do not publish, send alerts, change production data or submit a sitemap under this planning brief.

## Pull request template

- Ticket and user outcome
- Reproduction, root cause and affected files
- API, data, URL, locale and cache impact
- Tests run, exact commands, results and evidence links
- Before/after desktop and mobile captures
- Open dependencies, responsible owner and rollback steps
