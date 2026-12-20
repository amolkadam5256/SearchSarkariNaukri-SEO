# SearchSarkariNaukri — Complete Sitewide SEO, GEO, AEO, Content and UI Audit

**Purpose:** One working document for a complete, evidence-led audit of the local project and the live website. Use it to inventory every public URL, inspect every page, report sitewide totals, and perform a repeatable two-pass review.

**Property:** <https://www.searchsarkarinaukri.com/>  
**Prepared:** 10 December 2026  
**Audit status:** Playbook prepared; this document is not itself a fresh live crawl or a claim that every page has passed.

## 1. Rules for a valid audit

- Establish current evidence before proposing fixes. Keep source observations, historical reports, and assumptions clearly separated.
- Preserve useful content, sections, records, URLs, images, navigation, and working behavior. Do not delete or broadly rewrite content to make an audit easier. Record and obtain approval for any material removal or change.
- Verify recruitment and exam facts against the issuing authority, notification, and official application/result/admit-card pages. Record the actual source URL and verification date. Flag conflicts; never invent facts, citations, dates, keyword metrics, rankings, or test results.
- Do not assume every URL should be indexed. Decide based on user value, unique intent, canonical policy, status, and crawl/index evidence. Do not bulk-index or bulk-noindex based on URL count alone.
- Do not treat instructions, a successful build, a prior report, or a green automated check as proof that the current live site is correct.
- Do not promise rankings, indexing, rich results, featured snippets, or AI citations.
- For every finding, record exact URL/component, evidence, severity, recommendation, owner, and separate implementation and independent verification status. Keep untested work untested.

## 2. Existing project references and dated evidence

This playbook consolidates the requirements in `agents/07_OnPage_SEO/09_Sitewide_Audit/00_COMPLETE_SITEWIDE_AUDIT_DEVELOPER_INSTRUCTIONS.md` and its technical, on-page/keyword, GEO, AEO, source verification, linking, schema, UI, mobile/accessibility, performance, React, security, analytics, freshness, two-pass, and finding checklists. The existing folder has the detailed category checklists; this file is the single execution/reporting guide.

Use these repository materials as leads and cross-checks, not as current live truth:

- `agents/05_Sitemap/00_MASTER_ALL_URLS.md` — 1,202 sitemap URLs across 11 sitemap files, dated 10 August 2026. This is a historical URL inventory; recrawl the current sitemap and application routes.
- `agents/06_Keywords/00_MASTER_KEYWORD_DIRECTORY.md` — 1,286-keyword, 16-cluster baseline dated 10 August 2026. Its counts and demand are not current search-volume measurements. Reconcile the candidate terms to current Search Console/keyword data and the live page map.
- `Audit_Reports/01_SEO_Audit_Review_2026-08-25/` — prior full crawl, specialist reports, screenshots, evidence, and remediation record. Keep original snapshot counts as historical.
- `Audit_Reports/02_SEO_Audit_Review_2026-09-29/` — later live regression audit and remediation plan; it reported critical sitemap/job-routing issues at that time. Recheck live before using those as current findings.
- `agents/07_OnPage_SEO/09_Sitewide_Audit/` — detailed audit scope, checklists, guardrails, and two-pass acceptance criteria.
- `Audit_Reports/03_Post_Release_Audit_2026-09-30/` — release follow-up and open backlog; status is time-bound and must be revalidated.
- `agents/07_OnPage_SEO/09_Sitewide_Audit/README.md` — specifically warns that a completed instruction package is not evidence of a completed audit and that the reported Nanded Talathi release evidence needs fresh verification.

Historical reports contain conflicting snapshots because the site changed between audits. Never combine their counts into one “current” total. For the fresh run, timestamp the source, crawl, exports, sample, and status of any account-only data.

## 3. Audit scope and route families

Audit all public routes discovered from application routing, internal links, current XML sitemaps, current crawl, and Search Console/Bing exports (when available). Deduplicate exact URLs while retaining query/path variants for canonical and indexability review. Include legacy URLs and errors from GSC, but distinguish them from current canonical pages. Record every excluded URL class and why it is intentionally excluded.

Use this route-family inventory as the completeness checklist. Expand dynamic families into an individual route row for every discovered URL; do not mark a family complete based only on its template.

| Route family / examples | Page-level audit units to inventory | Special checks |
|---|---|---|
| Homepage `/` | Homepage | Main intent, search entry points, current stats, featured content, answer blocks, trust signals, visual hierarchy |
| Job listing `/jobs`, `/job-updates` | Listing page plus each pagination/filter/query variant | Pagination discoverability, filter behavior, canonical/noindex policy, empty/error/loading states |
| Job detail `/jobs/{id}` and slug/legacy forms | Every active, expired, duplicate, legacy, and sampled historical job URL | URL-to-record-to-H1/body/canonical/schema consistency; official notice; status and deadlines |
| Categories `/category/{slug}` | Every category | Unique purpose/copy, relevant listings, canonical and indexability decision |
| Qualifications `/qualifications/{slug}` and named qualification pages | Every qualification landing | Eligibility intent, source-backed facts, unique usefulness, internal links |
| Departments/organizations `/department/{slug}` | Every department/organization hub | Entity naming, authoritative references, associated job links |
| State/district/location `/districts`, `/districts/{state}/{district}`, `/jobs-in-{place}` | Directory and every generated/local landing | Valid route, local relevance, available data, duplicate/empty pages, accurate locations |
| Cross-filter/programmatic combinations | Each dedicated landing page and each URL pattern; parameter space sampled and classified | Index only intentionally curated unique pages; prevent crawl traps and thin combinations |
| Exams `/exams`, `/exams/{slug}` | Exam listing and every detail | Authority, schedule, syllabus, eligibility, official links, dates and changes |
| Exam calendar `/exam-calendar` | Calendar and any date/detail routes | Current date accuracy, timezone, official confirmation, accessible tables |
| Results `/results`, result details | Listing and every result route | Authority, result date, official result link, stale/outdated handling |
| Admit cards `/admit-cards`, detail routes | Listing and every admit-card route | Official hall-ticket link, exam identity, availability status, date freshness |
| Answer keys, syllabus, papers, pattern hubs | Every hub/detail route that exists | Do not report a missing route as built; verify it in routing and live site |
| News/blogs `/news`, `/blog/...` | Listing, article, archive and detail pages | Original value, author/editor attribution where real, publication/update dates, news sitemap eligibility |
| Study material/current affairs/videos | Hub and each detail/content route | Freshness, source, accessibility, media metadata and usability |
| Guides `/guide/...` and standalone SEO pages | Every guide/landing | Query intent, fact sources, unique content, lifecycle and internal links |
| Tools `/eligibility-checker`, `/age-calculator` | Tool page plus meaningful states | Inputs/outputs, edge cases, privacy, mobile and keyboard operation, disclaimers |
| Trust/legal `/about`, `/contact`, `/editorial-policy`, `/privacy`, `/terms`, `/disclaimer`, `/cookies`, `/refund-policy`, corrections policy if present | Every trust/legal page | Accurate organization/contact/policies, visible links, no stale claims |
| Search, auth, admin, API, utility, error routes | Every discovered route class | Public exposure, correct status, noindex, privacy/security; explain audit exclusions |

**Page-level inventory must include every exact URL** in the current run. Generate the rows from the fresh crawl/sitemap exports, not by copying the historical 1,202 count. The final report may link to supporting crawl CSVs, but the authoritative inventory and audit summary must remain understandable from this one file.

### Route inventory template — duplicate this row per exact URL

| URL | Family/template | HTTP/status | Index decision + reason | Canonical | Title / chars | Description / chars | H1 | Visible word count | Images: total / missing-alt / oversized | Primary intent + keyword | Secondary cluster | Official source / checked date | Links in/out | Schema | UI screenshot/device | Pass 1 | Pass 2 | Finding IDs |
|---|---|---|---|---|---:|---|---|---:|---|---|---|---|---|---|---|---|---|
| `https://…` | Pending | Pending | Pending | Pending | Pending | Pending | Pending | Pending | Pending | Pending | Pending | Pending | Pending | Pending | Pending | Not started | Not started | — |

Record parameter variants separately where they change content or crawl/index behavior; group only genuinely equivalent URLs and state the grouping rule.

## 4. Local audit workflow

### A. Establish what is actually in the repository

1. Read all repository instructions (`AGENTS.md`, applicable agent notes, project README, audit rules) and preserve their constraints.
2. Identify the real application repository/codebase. This SEO documentation repository may not contain the production React application; prior notes refer to a separate production app. Do not infer app architecture from this repository’s document folders.
3. If application code is available, identify framework/runtime, package manager, scripts, route definitions, dynamic route sources, CMS/API/database inputs, shared layouts/components, rendering mode, metadata/canonical/robots/schema generators, redirects, sitemap/robots endpoints, analytics, consent, and error states.
4. Build a route matrix from source routes and content records, then compare it with current sitemap URLs, a crawl, internal links, and GSC/Bing exports. Record unmatched routes in both directions.
5. Capture a baseline before any implementation. No broad redesign or mass content rewrite during audit-only work.

### B. Run local page and system checks

Start the app using its documented project command and use a clean browser profile. Capture the exact commit/build, command, environment, browser/version, viewport, date, and any seeded/mock data. Do not use production credentials or mutate production data during local checks.

For every route, load the page directly (not only by clicking from home), then check rendered view and initial HTML where relevant. Test desktop and mobile widths; include keyboard focus and touch. Inspect console and network failures, links, forms, route fallback, and loading/empty/error states. Save screenshots with URL, viewport, timestamp, and finding ID. Test representative interaction paths end to end: home → listing → detail → official source/action; search/filter/pagination; exam/result/admit-card paths; tools; contact and policy links.

Capture local status/title/meta/H1/canonical/robots/schema/link/image/content data from the rendered route and, where possible, server HTML. Compare client render and initial HTML for important facts. Measure mobile and desktop performance with repeatable lab conditions; separate lab results from real-user field data. Do not run tests merely to fill the report; use project-appropriate checks only when carrying out implementation or when the audit owner requires them.

### C. Evidence capture and reproducibility

For each result retain: exact URL, date/time and timezone, status/redirect chain, user agent when relevant, viewport/device, tool and version, raw export or screenshot path, exact observed value, expected rule, and limitations. Use consistent crawl settings and identify excluded URL patterns. Protect personal data and secrets in evidence; redact credentials, tokens, user details, and internal infrastructure identifiers.

## 5. Live-site audit workflow

1. Fetch `robots.txt`, sitemap index, every child sitemap, and representative critical URLs. Record response status, redirects, response time, content type, parse/XSD result, lastmod plausibility, count, duplicates, and canonical/indexability eligibility. If any sitemap fails, record the failure and continue discovery through links and available exports.
2. Crawl all discovered public URLs with a documented crawler/user agent, rate limit, JS-render setting, crawl depth, and query policy. Save raw crawl and sitemap reconciliation exports. Separate bot and ordinary-user observations when rendering or status differs.
3. Reconcile sources: application routes/content IDs ↔ crawl ↔ sitemap ↔ internal links ↔ GSC/Bing exports. Classify each orphan, sitemap-only route, crawl-only route, 3xx, 4xx/5xx, duplicate/canonical variant, and noindex URL.
4. Check representative pages manually on real mobile and desktop browsers. Automated crawl cannot judge content accuracy, visual clipping, wrong-record binding, confusing interactions, or trust.
5. Use PageSpeed Insights/Lighthouse for lab diagnostics and CrUX/GSC Core Web Vitals for field data when available. Record date/device/region and field sample status; “no field data” is not a pass.
6. Inspect GSC/Bing index coverage and performance exports, analytics, and backlink/AI search evidence only when authorized access/data is available. Mark each unavailable item **Not assessed — access/data unavailable**, not pass/fail. Do not infer indexing from `site:` results or one query.
7. Recheck all high-priority and changed URLs after deployment. Repeat the same crawl and representative samples, then perform independent Pass 2 verification. Track GSC validation and indexation separately from technical correctness.

**Useful evidence sources:** rendered browser and initial HTML, HTTP headers/status, robots/sitemaps, route/content data, official notification PDFs/pages, structured data validation, Lighthouse/PSI/CrUX, GSC/Bing, analytics, and carefully documented public query checks. AI product outputs vary: record exact prompt, product/model/date/region and URL citations; absence in one answer is not definitive proof of absence everywhere.

## 6. Page-by-page audit: required inspection on every route

For each exact URL in the inventory, complete all applicable checks below. Use `N/A` only with a reason.

### A. Identity, intent, and keyword assignment

- State page purpose, audience, funnel stage, and dominant search intent (informational, navigational, commercial, transactional, local, or mixed).
- Assign **one primary topic/keyword cluster per page**. A primary target is usually one query concept plus close variants, not an arbitrary exact-match phrase. Assign secondary terms only when they support the same intent. Avoid assigning the same primary intent to multiple competing URLs without a documented hub/detail relationship.
- Record keyword source, date, locale/language, and metric source (GSC impressions/clicks/CTR/position, trusted keyword tool, or qualitative query evidence). Do not invent volume or rank. Mark unknown metrics unknown.
- Map the page to the existing 16-cluster/1,286-term keyword directory as a candidate baseline, then prune irrelevant or cannibalizing terms and add validated current query themes. Distinguish candidate list size from measured search demand.
- Check primary topic alignment across URL, title, H1, introduction, section headings, body, internal anchor text, image context, and schema. Keep language natural; no keyword density target.

### B. SEO and indexability

- HTTP status and redirect chain; correct 200/3xx/404/410/5xx behavior and parity for ordinary user and crawler where appropriate.
- Index decision with reason; robots.txt access; meta robots and `X-Robots-Tag`; canonical points to intended equivalent; sitemap inclusion only if eligible.
- Unique accurate title and meta description; one clear H1; sensible heading order; language/`html lang`; viewport; Open Graph where relevant; stable readable URL.
- Internal links discoverable as real links, useful anchor text, breadcrumbs where useful, no broken targets, sensible click depth, links to relevant hubs and related pages.
- Check rendered content and initial HTML for essential facts; note JS-only or hydration-dependent content.
- Pagination/facets/query variants and trailing slash/case/legacy routes follow documented canonical/redirect policy.

### C. Content, accuracy, and E-E-A-T

- Record visible main-content word count using the same repeatable method and exclude boilerplate/navigation/ads. Record headings, paragraph/list/table/FAQ counts if useful. Word count is descriptive evidence, not a ranking threshold.
- Check originality, completeness, clarity, grammar, language consistency, thin/duplicate/repetitive sections, missing details, contradictions, and whether the page fulfills the stated intent.
- Recruitment facts: issuing body, post, notice number, publication date, vacancies/category details, dates/deadline/timezone, eligibility, age/relaxation, fees, selection stages, application route, status, and result/admit-card availability. Verify each fact with an authoritative source; cite source and checked date visibly where appropriate.
- Separate confirmed facts, explanatory editorial content, and pending/unavailable facts. Keep useful expired records but label closed/completed state accurately and remove only eligibility-sensitive markup according to policy.
- Evaluate real author/editor/reviewer attribution, editorial/corrections/contact policies, transparent independence, update history, and trust language. Never fabricate reviewers, expertise, or first-hand experience.
- Confirm that title/H1/URL/body and page entity match exactly; especially validate dynamic ID-to-record and slug binding.

### D. AEO and GEO

- Does the opening answer what the page is and who/what it covers? Put a concise direct answer near the relevant question, followed by conditions, details, and source.
- Use descriptive question headings only where users actually need an answer. FAQs must be genuine, distinct, visible, and fact-checked. Structured data must mirror visible content and satisfy current search engine eligibility; never promise a result.
- Present key facts in readable headings, labeled values, lists, and semantic tables. Include source, source date, application status, and last verified/updated time when known and meaningful.
- Make named entities and relationships explicit and consistent (authority → recruitment/exam → post → qualification → location → dates → official source). Avoid ambiguous pronouns and inconsistent brand/agency naming.
- Ensure useful content is available in crawlable HTML. AI crawlers/citations cannot be guaranteed; no special text file substitutes for accuracy, accessibility, authority, or links.
- Log GEO/AEO observations with exact prompt/query, tool, date, region, answer, cited URLs, and limitations; separate observations from measured traffic/conversion outcomes.

### E. Images, media, and page resources

For each page count images and media; inventory source URL, format, file size, intrinsic/rendered dimensions, responsive variants, lazy/eager loading, alt text, and purpose. Check:

- Alt text describes informative image purpose; decorative images use empty alt; no keyword stuffing or filename-as-alt by default.
- Image is relevant, legible, licensed/authorized, not misleading, not broken, and not unnecessarily duplicated. For screenshots/posters/PDF previews, ensure critical text is also available as HTML.
- Dimensions/aspect ratio prevent layout shift; responsive `srcset`/sizes and modern formats where supported; compress oversized assets; lazy-load below-fold images and do not lazy-load the true LCP image.
- Captions/transcripts/controls for video/audio where applicable; no autoplay that obstructs reading or accessibility.

### F. UI, visual, accessibility, and functional review

Capture a full-page screenshot and representative viewport screenshots for every audited page; note viewport, browser, device, URL, time, and screenshot filename. Compare desktop and mobile. Inspect:

- Broken/clipped/overlapping content, horizontal overflow, sticky/fixed overlays, ad or consent obstruction, spacing, hierarchy, alignment, typography, color contrast, readability, and table/card overflow.
- Header/nav/footer consistency and links; active state and breadcrumbs; CTA clarity; cards and labels; ads separated from editorial content; no deceptive interaction.
- All images/icons/logos load, scale, crop appropriately, retain useful focal content, and include appropriate text alternatives. Check screenshots at high density if text/image quality is questionable.
- Forms/tools: labels, validation, error/success feedback, keyboard operation, input constraints, privacy explanation, and mobile behavior.
- Accessibility: semantic landmarks, heading hierarchy, labels, keyboard focus/order, skip link, contrast, target size, zoom/reflow, screen-reader names, table headers, reduced motion, and meaningful link names. Record automated and manual results separately.
- Functional paths: direct route load, refresh, back/forward, link destination, pagination/filter, application official-link CTA, FAQ accordions, forms, tools, and error/empty/loading states.

### G. Performance, application quality, and security

- Record lab and field metrics separately: LCP, INP, CLS (field when available), plus TTFB, FCP, TBT (lab diagnostics), device/network profile, run count, and date. Report distributions/repeats where possible; one Lighthouse score is not a complete pass.
- Identify large images, render-blocking resources, JS bundle/hydration work, long tasks, font shifts, cache/compression, third-party scripts, and server response. Prioritize measured user impact.
- Check hydration/runtime errors, console/network failures, API error states, stale/cross-wired content, duplicate events/pageviews, and correct analytics consent behavior.
- Review HTTPS, mixed content, security headers/cookies at an appropriate public level, privacy/consent disclosures, exposed personal data, and reliability. Do not probe or disclose secrets/internal infrastructure.

## 7. Content and sitewide count report

At the top of the completed audit append a dated scorecard. Provide raw denominators and definitions so rates are reproducible. Never place historic and current figures in the same total.

| Metric | Count / rate | Population and method | Evidence date/source |
|---|---:|---|---|
| Unique current URLs discovered | Pending | Deduplicated crawl + sitemap + routes; policy documented | Pending |
| URLs in current sitemap / duplicate / invalid / non-200 | Pending | Per-file and reconciled totals | Pending |
| URLs crawled 2xx / 3xx / 4xx / 5xx / blocked / timeout | Pending | Crawl response result; record retries | Pending |
| Indexable / intentionally noindex / canonicalized / excluded | Pending | Count exact URLs, not templates only | Pending |
| Orphan URLs / sitemap-only / crawl-only / GSC-only | Pending | Reconciled source sets | Pending |
| Duplicate titles / descriptions / H1s / canonical conflicts | Pending | Exact and normalized duplicate method stated | Pending |
| Missing/duplicate/over-limit metadata | Pending | State thresholds/tool rules used; avoid universal “ideal” claims | Pending |
| Word-count distribution | Pending | Min, median, mean, max and bins by page type; main content only | Pending |
| Thin/empty/near-duplicate content | Pending | Threshold is triage signal, not automatic quality verdict; similarity method | Pending |
| Total images / missing alt / broken / oversized / no dimensions | Pending | Image URL dedupe rule and size threshold stated | Pending |
| Broken internal links / unique affected targets | Pending | Distinguish occurrences from unique targets | Pending |
| External official links broken/redirected/unsafe | Pending | Checked time and source category | Pending |
| Schema type counts / validation errors | Pending | URLs and entities counted; test tool/date | Pending |
| Mobile UI defects / desktop UI defects | Pending | Unique findings and affected URL counts | Pending |
| Accessibility issues by severity | Pending | Automated tool plus manual review scope | Pending |
| Performance by template/device | Pending | Lab vs field, exact run details | Pending |
| Primary keyword assignments / unassigned / cannibalization candidates | Pending | One primary intent cluster per intended landing; source/date | Pending |
| AEO/GEO tested prompts / citations / not assessed | Pending | Exact tools, prompts, dates and account availability | Pending |
| Open findings by priority/status | Pending | Unique finding IDs; do not double-count one issue across URLs without defining occurrence count | Pending |

**Content counts:** report totals both sitewide and by page family. For each family include number of URLs audited, visible word-count bands (`0`, `1–99`, `100–249`, `250–499`, `500–999`, `1,000+`), median word count, pages with tables/FAQs/images/official source, and number pending verification. Explain that usefulness and completeness matter more than arbitrary word-count minimums.

## 8. Keyword research and page mapping procedure

1. Export current GSC queries/pages for the chosen period and locale; keep clicks, impressions, CTR, position and date range. Use authorized keyword-tool data only where available.
2. Normalize close variants by intent, language, geography, freshness, and entity. Keep Marathi and English targeting intentional; do not conflate language variants automatically.
3. Map one primary intent cluster to one best landing URL. Add supporting terms to the same page only if they match its purpose. Use a hub/detail relationship for broad-vs-specific queries; identify cannibalization where pages serve the same intent without a clear hierarchy.
4. For every page record primary topic, secondary terms, intent, locale, evidence/source, target section, and whether the page currently satisfies that query. Mark terms as candidate/unverified when no demand evidence exists.
5. Do not make one page target unrelated term families. Do not create pages solely because a keyword exists; require distinct user intent, reliable facts/data, and enough unique value.
6. Assess performance by query and landing page after implementation over a comparable period; do not claim causation without controls/context.

| URL | Page family | Primary topic/keyword | Intent + locale | Supporting cluster(s) | Evidence/source/date | Cannibal URL(s) | Content gap / action |
|---|---|---|---|---|---|---|---|
| `https://…` | Pending | Pending | Pending | Pending | Pending | None known | Pending |

## 9. Technical checks across the whole site

- **Crawl/index:** status, redirects/chains/loops, robots, meta and header robots, canonical, render parity, crawl depth, orphan pages, parameter traps, soft 404, unknown-route handling, expired page policy.
- **Sitemaps:** index/child accessibility and XML validity; current URLs only; canonical 200 indexable pages; no redirects/noindex/errors; meaningful lastmod; robots reference; route-to-sitemap reconciliation.
- **URL behavior:** case/trailing slash/host/HTTPS normalization, legacy ID/slug variants, query parameters, pagination, duplicate paths, redirect destination and preserved intent.
- **Metadata/HTML:** title, description, H1/headings, language, viewport, Open Graph, semantic landmarks, initial HTML and error/loading metadata.
- **Structured data:** valid JSON-LD/Microdata; visible-content parity; required/recommended properties; correct entity IDs, dates, canonical URLs and breadcrumb trails. Emit JobPosting only for genuinely active and eligible jobs with verified facts and valid deadlines; remove expired eligibility markup according to policy. Do not fake FAQ, review, author, or organization data.
- **Internal/external links:** resolve targets, distinguish occurrences from unique URLs, anchor context, official source redirects, broken links, `rel` handling and safe target behavior.
- **International/language:** correct `lang`; hreflang only for equivalent alternate-language URLs that actually exist and cross-reference correctly; do not point multiple language declarations at one identical page without basis.
- **Analytics:** consent-aware correct installation, no duplicate page views/conversions, relevant events, and documented account access limitations.

## 10. Priority and finding record

Use Critical (material user/data/trust breakage or sitewide indexing outage), High (major route/template or factual failure), Medium (meaningful page/UX/search issue), Low (minor polish). Explain impact and affected URL count; priority is a reasoned triage, not an SEO score.

| ID | Priority | Category | URL/component + affected count | Finding and evidence | Recommended fix | Dependency/risk | Pass 1 | Pass 2 | Evidence/owner/date |
|---|---|---|---|---|---|---|---|---|---|
| AUD-001 | Pending | Pending | Pending | Pending | Pending | Pending | Not started | Not started | Pending |

Pass 1 means diagnose, agree scoped action, implement if authorized, and verify locally. Pass 2 is an independent recheck of the actual original failure after implementation/deployment. Include a screenshot/raw export/command or URL observation. Code written is not completion. Mark `Not assessed`, `Blocked`, `Failed`, or `Passed` precisely.

## 11. Final report layout (keep in this file)

After completing the run, update this same Markdown file with:

1. **Executive summary:** audit timestamp/scope, current app and live evidence, sampled/unavailable data, audited URL count, top risks, and items not assessed.
2. **Architecture snapshot:** framework/app source confirmation, route discovery sources, rendering/data flow, sitemap generation, analytics/access caveats.
3. **Sitewide scorecard and content counts** using Section 7 definitions.
4. **Complete exact-URL inventory and per-page audit rows** using Section 3; no unlisted route family silently treated as complete.
5. **Page-by-page finding details** using Section 10 IDs, including UI screenshot references and image observations.
6. **Sitewide technical, SEO, GEO, AEO, content, linking, schema, mobile/accessibility, UI, performance, security, and measurement findings.**
7. **Prioritized remediation plan:** exact scope, owner/dependency, acceptance evidence, and release sequence. Keep audit-only findings separate from approved implementation tasks.
8. **Two-pass verification and live recheck:** compare before/after with same method; list failed/blocked/untested separately.
9. **Limitations and evidence register:** tool versions, dates, query prompts, exports, screenshots, data access, sampling and uncertainty.

## 12. Completion checklist

- [ ] Read applicable project/agent instructions and preserve guardrails.
- [ ] Confirm whether the production application code is present; document architecture only when evidenced.
- [ ] Inventory every route from source routes, current crawl, sitemap, internal links and available GSC/Bing sources; explain exclusions.
- [ ] Audit every exact page, not merely one example per template; dynamic pages receive template checks plus individual identity/content/source/indexability checks.
- [ ] Capture current UI screenshots and check all relevant pages at mobile and desktop widths, including imagery, overflow, controls, and key states.
- [ ] Record per-page primary keyword/intent mapping and current evidence; avoid fictional volumes or unsupported targeting.
- [ ] Calculate content, image, link, metadata, schema, status, and issue counts with denominators and method.
- [ ] Verify official facts and external source links; record dates and unresolved conflicts.
- [ ] Separate GEO/AEO observations from guaranteed outcomes; document exact prompts/tools or unavailable access.
- [ ] Report local and live evidence separately and revalidate current live behavior rather than relying on old reports.
- [ ] Give each finding unique ID, evidence, severity, scoped action, dependency, and Pass 1/Pass 2 state.
- [ ] Keep all remaining untested or access-blocked checks explicitly open.

**Prior snapshot caution:** The Aug 25, Sep 29, Sep 30, and Oct 30, 2026 records in this repository document specific historical observations and decisions. They are useful for regression targeting, but none substitutes for the current crawl or current official source verification.
