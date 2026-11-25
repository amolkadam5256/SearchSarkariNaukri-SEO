# Developer Instructions: Government Job Medical Test in India

| Field | Value |
|---|---|
| Target route | `/blogs/government-job-medical-test-india` |
| Assignment | NEW; perform cannibalization review first |
| Canonical | `https://www.searchsarkarinaukri.com/blogs/government-job-medical-test-india` |
| Reader-facing source | `01_BLOG.md` only |
| Metadata | `02_SEO_METADATA.md` |
| Internal links | `03_INTERNAL_LINKS.md` |
| Official citations | `04_EXTERNAL_SOURCES.md` |
| FAQ | `05_FAQ.md` |
| Schema draft | `07_SCHEMA_JSONLD.md` |
| Final release gates | `09_COMPLETE_AUDIT_CHECKLIST.md` |

See the workspace-level [publish and all-blog audit handoff](../../10_DEVELOPER_PUBLISH_AND_AUDIT_HANDOFF.md) for release gates and the 38-topic live-site audit.

## Import and implementation
1. Check existing articles for overlap and confirm canonical intent before creating a new route.
2. Import only the reader-facing copy from `01_BLOG.md`; do not import package notes or audit checklist.
3. Use one H1. If the CMS title is H1, omit the body H1.
4. Apply metadata from `02_SEO_METADATA.md` and verify title, description, canonical, robots, OG and social fields in rendered HTML.
5. Add only internal destinations confirmed live and relevant. Add inline official-source links only after current-version verification.
6. Use one primary CTA and no fabricated logos, seals, author credentials, dates or asset URLs.
7. Do not add BlogPosting/BreadcrumbList schema if equivalent CMS schema already exists. Do not add FAQ schema without current policy review and exact visible-content match.
8. Add breadcrumb Home > Blogs > Government Job Medical Test in India.
9. Publish and add to sitemap only after editorial and medical verification gates pass.

## Acceptance checks after implementation
- [ ] Route returns HTTP 200.
- [ ] Self-referencing canonical is stable before and after hydration.
- [ ] Page is indexable and metadata is unique.
- [ ] Article claims are linked to the correct current official documents.
- [ ] No universal medical limits or unsupported disqualification claims were introduced.
- [ ] Visible FAQ exactly matches any FAQ structured data (if used).
- [ ] No duplicate structured data.
- [ ] Internal and external links resolve and are relevant.
- [ ] Mobile layout, accessibility and performance reviewed.
- [ ] Sitemap includes the route after publish; Search Console inspection requested.
