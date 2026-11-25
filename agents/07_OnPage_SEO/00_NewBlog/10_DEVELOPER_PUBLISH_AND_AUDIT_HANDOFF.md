# Developer Handoff: Publish Medical-Test Blog and Audit Blog Library

**Requested by:** Search Sarkari Naukri editorial  
**Prepared:** 2026-11-22  
**Scope:** Publish the Government Job Medical Test article, complete its release QA, and audit public availability for every topic in `ALL_BLOGS/`.

## 1. Publish the Government Job Medical Test article

Target article package:

- Blog folder: `agents/07_OnPage_SEO/00_NewBlog/ALL_BLOGS/35_government-job-medical-test-india/`
- Reader-facing copy: `01_BLOG.md`
- SEO and canonical metadata: `02_SEO_METADATA.md`
- Internal links: `03_INTERNAL_LINKS.md`
- Official sources and claim controls: `04_EXTERNAL_SOURCES.md`
- FAQ: `05_FAQ.md`
- Schema draft: `07_SCHEMA_JSONLD.md`
- Thumbnail: `assets/government-job-medical-test-india-thumbnail.png`
- Image/CTA details: `08_IMAGES_AND_CTA.md`
- Release checklist: `09_COMPLETE_AUDIT_CHECKLIST.md`
- Existing implementation steps: `10_DEVELOPER_INSTRUCTIONS.md`

### Before publishing

1. Review every unchecked item in `09_COMPLETE_AUDIT_CHECKLIST.md` and record its result. Do not mark an item complete without evidence.
2. Confirm the slug and canonical strategy. The proposed route is `/blogs/government-job-medical-test-india`; check the CMS and live archive for an existing matching route before creating a new one.
3. Complete editorial/source review for the applicable current recruitment rules. The IndianOil PDF is older and must be confirmed as applicable. The Oil India PDF could not be fetched during the content review; verify it directly or remove claims based on it. Check the current MHA/CAPF scheme and any recruitment-specific notice before relying on appeal deadlines.
4. Confirm the article does not duplicate or compete with the existing selection-process article. If the new page has distinct intent, record the distinction and cross-link appropriately.
5. Upload the thumbnail and record its public URL. It must remain an image-only thumbnail without text, logo, seal or watermark. Add responsive sizing and confirm alt text and Open Graph image output.
6. Map metadata to CMS fields. Render only the schema needed; avoid duplicate CMS schema and do not add FAQPage markup unless current policy permits it and the visible FAQ matches exactly.
7. If a required medical-source or editorial gate remains unresolved, report the exact blocker and owner. Do not publish unsupported medical thresholds, universal disqualification claims or unverified appeal deadlines.

### Publish and verify

After pre-publish gates pass, publish the article and verify the deployed page:

- Final URL returns HTTP 200 and displays the complete article.
- One visible H1; title, description, canonical and robots directives are correct.
- Canonical stays self-referencing before and after JavaScript hydration.
- No soft 404, unintended redirect, broken internal link or source link.
- Thumbnail loads and renders with no overlaid text or logo; alt text is accurate.
- Structured data is valid, accurate and not duplicated.
- Mobile layout is readable; FAQ content matches any markup.
- Article URL appears in the blog archive and sitemap.
- Record Search Console URL Inspection separately; a live page is not proof of Google indexing.

Update the checklist with pass/fail, evidence, date and owner. Do not mark indexing as complete until Search Console confirms it.

## 2. Audit whether every library blog is live

Use the inventory and tracking sheet:

- Inventory: `agents/07_OnPage_SEO/00_NewBlog/ALL_BLOGS/00_INDEX.md`
- Audit plan: `agents/07_OnPage_SEO/00_NewBlog/09_LIVE_BLOG_VISIBILITY_AUDIT_PLAN.md`
- Current dated public-site comparison: `agents/07_OnPage_SEO/00_NewBlog/08_PUBLISH_STATUS_CHECK_2026-11-21.md` (historical evidence only; recheck all routes)

For all 38 index entries, verify the actual route from CMS/frontmatter and the public archive; do not assume the folder name is the live slug. For each topic, record:

1. Public archive listing and linked URL.
2. Direct URL result, final URL and HTTP status.
3. Visible page title/H1 and whether the content matches the intended topic.
4. Canonical, robots/indexability, sitemap inclusion and relevant broken links.
5. Search Console indexing result, in a separate field and only where access is available.
6. Check date, evidence link or screenshot, final status, and any action owner.

Use these statuses consistently:

- **Live and matching:** HTTP 200 and visible article/product content matches the topic.
- **Live with issues:** page is present but has a canonical, indexing, sitemap, rendering, content-parity or other QA issue.
- **Not found:** no matching page at the verified route or in the archive; confirm with CMS before calling unpublished.
- **Pending:** access or evidence is insufficient.

The daily assessment entry (#32) is a special product route at `/daily-assessment`, not a `/blogs/` article. Preserve this distinction in the audit.

## 3. Return a concise completion report

Send the editorial owner:

- The published article URL and publish date, or the specific blockers preventing publication.
- Results for all 38 topics: live/matching, live with issues, not found, and pending counts.
- The updated audit sheet and checklist paths.
- Every failed check with evidence, recommended fix and owner.
- Search Console status separately from site-publication status.

Do not say that every blog is published, indexed or fixed unless the recorded checks support that statement.
