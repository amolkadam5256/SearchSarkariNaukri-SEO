# Content Refresh and Publishing Instructions

## Decision

Refresh the existing salary article in place. The GSC/crawl inventory records this URL as an indexable page with 862 words and a thin body:

`https://www.searchsarkarinaukri.com/blogs/government-job-salary-explained-what-you-actually-take-home-every-month`

The new route suggested in the source text (`/blogs/government-job-salary-structure-india`) must not be created. Keep the established canonical, URL, existing page history, and live CMS publication date. Do not claim that the draft is published, indexed, or live.

## Draft and evidence

- `BLOG.md` is the proposed full replacement body and SEO/editorial package.
- `SOURCE_BLOG.md` is the user's supplied source, preserved for review.
- DA, HRA, Transport Allowance, Pay Matrix, NPS/UPS and 8th CPC assertions link to official primary sources in the draft.
- The worked salary example is illustrative: Basic ₹25,500; DA 63%; X-city HRA 30%; Level 4 higher-city TA ₹3,600 plus DA; NPS employee share 10% of Basic + DA. It does not include tax or all possible recoveries and is not a guaranteed take-home amount.
- Recheck all time-sensitive rates and the latest Department of Expenditure and 8th CPC notices immediately before deployment.

## CMS implementation

1. Find and edit the existing CMS record at the preserved URL; do not create a second salary page.
2. Apply the supplied title and meta description only after checking CMS field limits and existing social metadata.
3. Keep one visible H1. Render the full article, tables, FAQs, links, and table of contents in initial HTML; generate TOC anchors from actual headings and verify each anchor.
4. Preserve the current author identity and original publication date. Set `dateModified` only when this substantive update is actually deployed.
5. Keep one self-referencing canonical to the existing URL. Do not change robots, sitemap membership, or indexation settings without validating the site's current configuration and page quality.
6. The shown image supplied with the request may be used as the featured image after confirming the CMS asset is available. Suggested alt: “Candidate reviewing a government salary statement beside a calculator, currency notes and service symbols.” Use a 1200×630 crop for social metadata if the source allows it; retain image rights and optimize file size.
7. Verify every proposed internal route before release. Suggested contextual destinations: `/jobs`, `/blogs/check-government-job-eligibility-age-qualification`, `/blogs/how-to-apply-government-jobs-india`, `/blogs/government-job-selection-process-india`, `/blogs/what-happens-during-probation-in-a-government-job-can-you-lose-the-job`, `/blogs/railway-jobs-rrb-rrc-apprenticeship-differences`, `/blogs/choose-government-exam-after-graduation`, and `/blogs/age-limit-government-jobs-2026`. Keep only routes that resolve to relevant live pages; avoid padding the page with links.
8. Match structured data to the final visible text, author and dates. Use BlogPosting and BreadcrumbList as appropriate; include FAQPage only if these exact FAQs remain visible. Do not duplicate sitewide Organization or WebSite markup.
9. Before marking this complete, check rendered desktop/mobile page, HTTP response, title/description, single H1, canonical, robots, TOC, tables, links, image alt, structured data, and sitemap. Verify the deployed URL directly; indexing is not guaranteed.

## Visual brief

Use the user-provided image as an editorial featured image: a candidate comparing a payslip with salary components. Avoid suggesting that the currency, uniform, or building identifies an official agency. Keep text overlays out of the image. Alt text: “Candidate reviewing a government salary statement beside a calculator, currency notes and service symbols.”
