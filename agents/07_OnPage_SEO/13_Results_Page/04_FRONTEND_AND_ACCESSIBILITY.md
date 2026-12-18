# Frontend implementation

[Developer index](README.md) · [Master plan](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md) · [Task tracker](10_TASK_TRACKER.md)

Plan references · [7. SEO metadata](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#7-seo-metadata) · [8. Final page content](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#8-final-page-content) · [9. Complete UI/UX specification](RESULTS_PAGE_COMPLETE_SEO_UX_IMPLEMENTATION_PLAN.md#9-complete-uiux-specification)

## A4, B1–B4 · Component boundaries

Render the breadcrumb, heading, search form, list, pagination and source links on the server. Enhance autocomplete, drawer, saved preferences and calendar independently. Hydrate from the initial response to avoid a second conflicting first paint.

Keep one owner for committed filters, page, sort and locale. Use a temporary drawer selection until Apply. Keep expanded panels and focused suggestion local to the component. Restore focus after navigation using stable record IDs. Do not move focus on every keystroke.

- Use a labelled search landmark, one main landmark, one H1 and descriptive section headings. Give icons accessible names only if they convey an action.
- Use native links for destinations and buttons for changes. Give repeated actions exam-specific accessible names. Never wrap multiple actions inside one card link.
- Use flexible grid tracks, allow children to shrink and wrap long authority names. Measure document scroll width against viewport width before and after consent choices. Fix the overflowing element instead of hiding overflow globally.
- Check keyboard order, Escape, visible focus, reduced motion, high contrast, 200% zoom and long Marathi text. Verify consent decisions stay reachable without obscuring the focused card.

Attach screenshots for untouched, loading, filtered, empty, error, revised and mobile drawer states. Use the [section tickets](README.md#section-tickets) for module-level checks.
