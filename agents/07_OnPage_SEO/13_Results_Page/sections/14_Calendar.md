# 14 · Calendar

[Developer index](../README.md) · [Task B4](../10_TASK_TRACKER.md) · [Master copy](../RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#8-final-page-content) · [Frontend rules](../04_FRONTEND_AND_ACCESSIBILITY.md)

## Proposed English copy

**Result calendar**

Compare exam dates with announced result dates. Dates marked “Expected” can change. “View exam calendar”.

Resolve braces from reviewed data. Treat button labels, placeholders and layout directions as component instructions. Never display editorial instructions to candidates.

## Build

- **Desktop** — Table with caption, linked exam, exam date, expected date, actual date, status
- **Mobile and interaction** — Labelled stacked rows, month selector
- **Source and purpose** — Authority dates connect exam calendar
- **Fallback** — Keep date-only fields unchanged. Remove expired estimates pending review.

## Acceptance

- [ ] Test a postponed notice across month boundaries and compare the exam calendar.
- [ ] Verify keyboard access and narrow-screen layout with the longest supported translation.
- [ ] Attach observed output to B4 with the build, locale and fixture used.
