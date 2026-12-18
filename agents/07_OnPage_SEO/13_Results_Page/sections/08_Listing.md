# 08 · Listing

[Developer index](../README.md) · [Task B3](../10_TASK_TRACKER.md) · [Master copy](../RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#8-final-page-content) · [Frontend rules](../04_FRONTEND_AND_ACCESSIBILITY.md)

## Proposed English copy

**All exam results**

Showing {start}–{end} of {total} updates. “View details” · “Official notice” · “Previous” · “Next”.

Resolve braces from reviewed data. Treat button labels, placeholders and layout directions as component instructions. Never display editorial instructions to candidates.

## Build

- **Desktop** — Stacked cards, count and link pagination
- **Mobile and interaction** — Single card column, actions wrap
- **Source and purpose** — Published records link to canonical pages
- **Fallback** — Use separate loading, retry and empty states. Hide unverified file actions.

## Acceptance

- [ ] Compare initial and rendered IDs on both pages and tab through all actions.
- [ ] Verify keyboard access and narrow-screen layout with the longest supported translation.
- [ ] Attach observed output to B3 with the build, locale and fixture used.
