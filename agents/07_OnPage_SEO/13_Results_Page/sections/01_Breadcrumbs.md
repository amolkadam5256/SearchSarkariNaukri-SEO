# 01 · Breadcrumbs

[Developer index](../README.md) · [Task A4](../10_TASK_TRACKER.md) · [Master copy](../RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#8-final-page-content) · [Frontend rules](../04_FRONTEND_AND_ACCESSIBILITY.md)

## Proposed English copy

**Home › Results**

Home links to the homepage. Results is the current page.

Resolve braces from reviewed data. Treat button labels, placeholders and layout directions as component instructions. Never display editorial instructions to candidates.

## Build

- **Desktop** — Breadcrumb nav before H1
- **Mobile and interaction** — Wrap, preserve Home link
- **Source and purpose** — Route tree gives hierarchy
- **Fallback** — Skip an unpublished parent. Mark the current item with aria-current.

## Acceptance

- [ ] Compare visible links and JSON-LD after Back navigation.
- [ ] Verify keyboard access and narrow-screen layout with the longest supported translation.
- [ ] Attach observed output to A4 with the build, locale and fixture used.
