# Developer Instructions

| Field | Value |
|---|---|
| Target route | `/blogs/download-admit-card-exam-day-checklist` |
| Assignment | UPDATE existing route; preserve the URL |
| Canonical | `https://www.searchsarkarinaukri.com/blogs/download-admit-card-exam-day-checklist` |
| Content source | `01_BLOG.md` |
| Metadata | `02_SEO_METADATA.md` |
| FAQ | `05_FAQ.md` (visible FAQ wording must match schema if used) |
| Sources | `04_EXTERNAL_SOURCES.md` |
| Schema notes | `07_SCHEMA_JSONLD.md` |

## Implementation sequence

1. Replace the current placeholder article on this route with reader-facing content from `01_BLOG.md`; do not publish package notes or internal editorial instructions.
2. Preserve the existing slug and self-referencing canonical. Do not create `/government-job-admit-card-download-correction-guide` as a second URL.
3. If the CMS title supplies the H1, omit the duplicate H1 from the body. Ensure the contents links resolve to real section IDs after rendering.
4. Apply the title and description in `02_SEO_METADATA.md`; confirm uniqueness in the rendered head. Use the image supplied with the blog request as described in `08_IMAGES_AND_CTA.md`; upload it to approved image storage, then set the actual hosted URL for OG/Twitter metadata and BlogPosting image. Do not guess the URL.
5. Place contextual internal links from `03_INTERNAL_LINKS.md` only after confirming routes and HTTP responses. Use source links in `04_EXTERNAL_SOURCES.md` close to relevant examples.
6. Use the CMS's existing BlogPosting and breadcrumb schema where accurate. Avoid duplicate schema. Add FAQ schema only for the visible matching FAQ.
7. Update the blog sitemap only through the normal publishing mechanism after deployment. Do not claim deployment or indexing from this draft.

## Acceptance criteria

- [ ] Existing URL returns HTTP 200 and renders the revised article in initial/prerendered HTML.
- [ ] One H1; TOC anchors work; tables have semantic headers; images have accurate alt text and dimensions.
- [ ] Unique title, description and self-canonical render before and after hydration.
- [ ] Source links and internal routes resolve and remain relevant.
- [ ] No duplicate BlogPosting/Article/FAQ schema; FAQ schema matches visible copy exactly.
- [ ] Article is in the blog sitemap after publish; deployment and URL inspection evidence is recorded separately.
- [ ] Recheck authority instructions and links at deployment because exam procedures can change.
