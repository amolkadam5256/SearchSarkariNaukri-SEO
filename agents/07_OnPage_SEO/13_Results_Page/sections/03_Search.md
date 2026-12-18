# 03 · Search

[Developer index](../README.md) · [Task B2](../10_TASK_TRACKER.md) · [Master copy](../RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#8-final-page-content) · [Frontend rules](../04_FRONTEND_AND_ACCESSIBILITY.md)

## Proposed English copy

**Find your exam result**

Search by exam, authority or recruitment year. Placeholder “Try MPSC Group B, SSC CGL or SBI Clerk”. Button “Search”. Hint “Enter your roll number only on the official website.”

Resolve braces from reviewed data. Treat button labels, placeholders and layout directions as component instructions. Never display editorial instructions to candidates.

## Build

- **Desktop** — Labelled search form, submit and clear
- **Mobile and interaction** — Full width, keyboard Search, close suggestions on Escape
- **Source and purpose** — Published exam aliases resolve specific queries
- **Fallback** — If suggestions fail, allow plain submission and retain the query in memory.

## Acceptance

- [ ] Select a suggestion by keyboard, then test an unmatched query and reset.
- [ ] Verify keyboard access and narrow-screen layout with the longest supported translation.
- [ ] Attach observed output to B2 with the build, locale and fixture used.
