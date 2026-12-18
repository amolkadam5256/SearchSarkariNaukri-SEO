# Results page · SEO, UX and developer implementation plan

**SearchSarkariNaukri • 18 December 2026 • Planning only • Proposed 90-day rollout**

[Audit](#3-existing-page-audit) · [Copy](#8-final-page-content) · [Interface](#9-complete-uiux-specification) · [Data](#12-database-and-dynamic-content) · [Roadmap](#18-implementation-roadmap) · [Launch](#20-final-launch-checklist)

[Developer instructions and 20 section tickets](README.md) · [Developer handoff](00_DEVELOPER_MASTER_PROMPT.md) · [Implementation tracker](10_TASK_TRACKER.md)

## 1. Executive summary

Keep [the Results directory](https://www.searchsarkarinaukri.com/results) and its existing numeric detail URLs. First reconcile the 38 links in the rendered page with the 30 in initial HTML. Then verify what each announcement covers. A candidate looking for a final selection list needs to distinguish it from a preliminary shortlist before opening the link.

Build the first improved journey around Maharashtra and MPSC. Let students search by exam, identify the right cycle and stage, reach the exact authority notice and find their next step. Expand to other authorities as source coverage and demand justify it. No production changes are authorized by this document.

## 2. Project objectives

|Outcome|How to judge it|
|---|---|
|Trustworthy declarations|Every published declaration traces to a reviewed notice, matching cycle and stage. Every revision identifies what changed.|
|Fast discovery|A student can reach the correct notice from the directory without signing in, including by keyboard and on a narrow screen.|
|Organic discovery|Compare non-brand clicks, impressions and CTR by page type and device against the pre-release baseline. Check seasonality before attributing changes.|
|Useful return visits|Measure verified notice visits, next-stage engagement and repeat visits separately from channel clicks.|

P0 blocks release of affected content. P1 belongs in the first usable release. P2 follows evidence of demand and editorial capacity. All designs below are proposals unless explicitly observed.

## 3. Existing page audit

Evidence collected from public GET responses for [Results](https://www.searchsarkarinaukri.com/results), [132](https://www.searchsarkarinaukri.com/results/132), [13](https://www.searchsarkarinaukri.com/results/13), [robots](https://www.searchsarkarinaukri.com/robots.txt), [sitemap index](https://www.searchsarkarinaukri.com/sitemap.xml) and [results sitemap](https://www.searchsarkarinaukri.com/sitemap-results.xml). Compared initial markup with headless Chrome DOM and first-screen captures at requested window sizes 1440×900 and 390×900. Counts describe the snapshot. No candidate login, consent choice, channel signup or authority declaration was tested. Narrow desktop Chrome needs confirmation on real phones.

|Current implementation|Problem or uncertainty|Action and reason|Priority|
|---|---|---|---|
|HTTP 200, prerendered main inside #root, module scripts and separate Results bundle. Initial Home › Results trail and latest list give way to interactive cards.|30 distinct numeric detail URLs initially, 38 rendered, 38 numeric sitemap entries. IDs 18, 42, 45, 115, 127, 129, 134, 135 absent initially.|Use one published query and identical page boundaries across renders. Make all records reachable via anchors to eliminate dependence on hydration.|P0|
|Desktop logo, Marathi navigation, login and EN/मर controls above English Results copy. Footer links include policy, contact and tools.|Mixed language and breadcrumb visibility after hydration need checking.|Persist selected locale, keep Results active and retain the visible trail, resource and policy links for orientation.|P1|
|Title “Sarkari Result 2026 — Government Exam Results”. H1 “Government Exam Results 2026 — Latest Sarkari Results”. Intro names commissions, banks and railways.|Relevant scope, little guidance on choosing a stage.|Keep core terms, add cycle and stage guidance above search. See §7.|P1|
|Page reports 38 tracked, 38 out, zero awaited and 38 source links. Last update shown as 06 Dec 2026.|A link count cannot establish verification. The date alone cannot prove missing notices.|Recheck feeds since 6 Dec. Split declaration, content change and last review. Count distinct current announcements.|P0|
|Search input includes UPSC, MPSC and SSC CGL examples. Count and Admit Cards link above grid. No dedicated facet or sort controls seen.|Matching rules, empty state and older-year discovery untested.|Search all published records, support aliases, stage, state and sorting. Preserve back navigation.|P1|
|Three desktop columns, pale green card headers, OUT badge, relative age, declared date, source domain, View details and Open text.|Open is ambiguous. A green check beside a domain may suggest the specific document was verified.|Name each action by destination. Use text badges, exact dates and evidence levels.|P0|
|Some UPSC links point to notices, an SSC link to a PDF and SBI/MPSC examples to homepages.|A homepage adds steps and may leave candidates guessing.|Prefer a reviewed deep link. Label fallback “Authority website” with a navigation path. Never label it a download.|P0|
|Rajyaseva 2025 IDs 112, 97, 9 and 2026 IDs 111, 52, 23. SBI CBO 116 and 55.|Similar names could be different stages, corrections or duplicates.|Compare notice references before merging. Preserve stage history and inbound links.|P0|
|132 and 13 returned 200 with self-canonicals and indexable directives. SBI example includes related SBI updates and recruitment. IBPS example covers 2025.|Detail pages and older records already exist. Uniform depth and historical discovery unknown.|Extend existing template, connect adjacent cycles and maintain numeric routes.|P1|
|Category summaries, Maharashtra jobs, districts and calendar links present. No dedicated state directory, revision feed or result timetable seen.|State jobs do not answer a state result query.|Add scoped navigation and sourced calendar rows. Keep national exams separate.|P1|
|Existing checking guide, next steps, source policy, related updates and FAQ. Initial JSON-LD has seven questions versus six in supplied notes.|Question count and visible answers may drift. Channel links reported in brief need destination checks.|Generate visible answers and optional markup from one source. Verify opt-in destinations before display.|P1|
|Narrow capture cuts off right-hand text and shows consent panel over the lower card area. Desktop hero leaves wide unused space.|Chrome minimum window width can affect screenshots. Actual overflow unconfirmed.|Measure viewport and scroll width on devices. Wrap header, actions and consent choices. Keep focused controls visible.|P0 if reproduced|
|Self-canonical, index/follow, social metadata, Organization, WebSite, SearchAction, BreadcrumbList, ItemList and FAQPage present. Initial graph has 22 ListItem nodes including breadcrumbs.|List coverage differs from visible inventory. SearchAction target untested.|Validate each entity separately against visible content. Reuse existing head renderer and sitemap generator.|P1|

## 4. Problem and opportunity analysis

1. **Editorial risk comes first.** Export every ID with title, cycle, notice reference, stage, destination, response, last review, editor and disposition. Resolve each to keep, correct, supersede, merge or hold. Verify the surviving page before redirecting anything.
2. **Discovery depends on rendering.** Trace the initial 30-row boundary through the prerender query, client fetch, caches and sitemap. Compare ordered IDs on the same snapshot before assuming a hard-coded limit.
3. **Maharashtra is the first test.** Group MPSC, Police Bharti, Talathi, Zilla Parishad, forest, health, municipal and teacher recruitment by actual jurisdiction. Show district or unit only when the notice specifies it.
4. **Measure before expansion.** The workspace contains SEO research and historical indexing briefs including results-13 and results-14. Recheck those URLs in Search Console. Historical classifications cannot establish today's index status.

## 5. Keyword research

Reviewed the supplied terms and [local results research](../../06_Keywords/13_Results_Cutoff_MeritList_Universe.md). Its broad /exams assignment conflicts with the existing results directory. Reserve /exams for preparation and eligibility. Exclude Bangladesh education-board terms, ambiguous school results and unsupported SMS methods. Investigate “India Result 2026” separately for intent.

**Validation pending for every phrase.** No authenticated Keyword Planner ranges or current query-by-page Search Console export were available. Priority reflects user need. No volume, difficulty or ranking is inferred.

1. Export Search Console Web performance for India, last 90 complete days, prior equivalent period and year-over-year where available. Filter canonical paths with `^https://www\.searchsarkarinaukri\.com/results(/|$)`. Export sitewide matching queries too so competing pages remain visible. Split mobile/desktop and branded/non-branded.
2. In Keyword Planner run separate India and Maharashtra searches in English, Hindi and Marathi. Record month, location, language, variants and seasonal ranges. Keep paid competition separate from organic difficulty. Cross-check seasonal spikes in Trends, autocomplete wording and optional Ahrefs/Semrush gaps.
3. Store keyword, source, date, market, volume range, organic difficulty source, intent, current URL, clicks, impressions, CTR, position, competing URLs, chosen owner and publication status. Leave unknowns blank. Review actual search results for ambiguous terms before committing pages.
4. Review overlapping query/page pairs monthly. If two pages satisfy the same intent, strengthen the better-supported owner and consolidate exact duplicates. Keep distinct stages where the user task differs.

## 6. Keyword-to-URL mapping

D(exam) means the existing canonical record for the requested cycle and stage, or the new detail pattern in §11. G means the existing checking guide after confirming its published URL. Fragments denote sections. All examples are query ideas. Year terms do not assert publication.

|Group and queries|Intent|Owner and section|Priority|Validate volume|
|---|---|---|---|---|
|Primary · Sarkari Result 2026, Sarkari Results 2026, latest Sarkari Result|Current directory|/results title and H1|P1|Yes|
|Secondary · government exam results 2026, latest government results, government job result|Browse notices|/results intro and latest|P1|Yes|
|Broad · Sarkari Result, Sarkari Naukri Result, all India Sarkari Result, govt result|National lookup|/results listing|P1|Yes|
|Freshness · Sarkari Result 2026 latest update today, government results today|Recent change|/results#latest|P1|Yes|
|Exam · MPSC result 2026, MPSC Group B result, MPSC Group C result, MPSC Rajyaseva result PDF|Commission then specific file|/results/mpsc directory, D(each named exam) documents|P1|Yes|
|State · Maharashtra Sarkari Result 2026, Maharashtra government exam result, UP Sarkari Result, Bihar, Rajasthan, MP, Gujarat, Delhi, Haryana, Jharkhand, West Bengal government results|Regional browse|/results/{state} jurisdiction list|P1 MH, P2 others|Yes|
|Maharashtra · Talathi result, ZP Bharti result, Maharashtra Zilla Parishad result, Forest Guard result, Gram Sevak result|Unit shortlist|D(each recruitment) district selector, Maharashtra hub for broad terms|P1|Yes|
|Banking · banking results, IBPS PO result 2026, SBI Clerk scorecard, RBI Grade B result, NABARD Grade A result|Bank or login|/results/banking, D(exam) scorecard|P1|Yes|
|Railway · railway result zone wise 2026, RRB NTPC result, RRB Group D result, RRB ALP result|Board lookup|/results/railway board list, D(exam) regional notices|P1|Yes|
|UPSC · UPSC result 2026, UPSC CSE result, UPSC mains result|Commission or written stage|/results/upsc, D(CSE) stage timeline|P1|Yes|
|SSC · SSC result, SSC CGL final merit list 2026, SSC GD result, CHSL, MTS, CPO results|Find list|/results/ssc, D(exam) merit list|P1|Yes|
|Police · Police Bharti result, Maharashtra Police result 2026, constable and SI results|Unit and test|/results/police, D(recruitment) unit links|P1|Yes|
|Teaching · CTET result, MAHA TET result, UPTET result, KVS cutoff marks, NVS result|Score or threshold|/results/teaching, D(exam) marks|P2|Yes|
|Defence · NDA result, CDS result, Army, Navy and Air Force Agniveer results|Service and cycle|/results/defence, D(exam) service list|P2|Yes|
|Hindi · सरकारी रिजल्ट 2026, आज का सरकारी रिजल्ट, सरकारी नौकरी रिजल्ट|Latest|/hi/results latest|P2|Yes|
|Hindi · एसएससी रिजल्ट, रेलवे रिजल्ट, यूपीएससी रिजल्ट|Authority|/hi/results/{ssc,railway,upsc} listings|P2|Yes|
|Marathi · महाराष्ट्र निकाल 2026, सरकारी नोकरी निकाल, MPSC निकाल 2026|State or commission|/mr/results/maharashtra or /mr/results/mpsc|P1|Yes|
|Marathi · पोलीस भरती निकाल, तलाठी भरती निकाल, MPSC राज्यसेवा निकाल|Specific notice|Marathi D(exam) official links|P1|Yes|
|Long tail · Sarkari Result PDF download, name wise check, roll number wise, government exam result merit list|Checking method|G lookup and PDF sections|P1|Yes|
|Long tail · government exam cut off marks 2026, Sarkari Result final selection list, provisional vs final result|Interpret outcome|D(exam) thresholds and selection, G for definitions|P1|Yes|

Screen remaining local clusters including postal GDS, insurance, state PSCs, health and technical agencies through the same gates. Keep current-year lookup on the hub and explicit historical browsing on archives.

## 7. SEO metadata

|Field|Launch copy or rule|
|---|---|
|Title|Sarkari Result 2026 – Latest Government Exam Results & Merit Lists|
|Description|Find government exam results for MPSC, UPSC, SSC, banking and railways. Check the exam stage, open official notices and find scorecards or merit lists when available.|
|Canonical|https://www.searchsarkarinaukri.com/results|
|Robots|Keep index, follow and existing preview allowances on approved public pages.|
|Social|Mirror title, description and canonical in Open Graph and Twitter cards. Use the approved site share image with absolute URL and meaningful alternative text.|
|Hub title|{Authority or state} Results {coverage year} – Exam Notices and Merit Lists|
|Detail title|{Exam} {cycle} {stage} Result – {verified status}|
|Detail description|Check the {stage} update for {exam} {cycle} from {authority}. {Available action sentence}|
|Archive|Government Exam Results Archive – {year}. Browse notices issued in {year} by authority and exam stage.|

Only use the year when coverage supports it. At rollover review the title, H1, intro, archive links and social previews together. Retain historical cycle years. Omit unavailable benefits. Test uniqueness after token expansion.


## 8. Final page content

Use this English copy with the numbered layout in §9. Braces identify runtime fields. Never expose unresolved tokens. Omit optional modules without useful records.

|No.|Heading or label|Candidate-facing copy|
|---|---|---|
|1|Home › Results|Home links to the homepage. Results is the current page.|
|2|Latest Sarkari Result 2026 – Government Exam Results|Find results for MPSC, UPSC, SSC, banking, railway and state recruitment exams. Check the recruitment year and exam stage before opening the official notice.|
|3|Find your exam result|Search by exam, authority or recruitment year. Placeholder “Try MPSC Group B, SSC CGL or SBI Clerk”. Button “Search”. Hint “Enter your roll number only on the official website.”|
|4|Popular exams|Browse MPSC, UPSC, SSC, Banking, Railway or Police results.|
|5|Results at a glance|{tracked} updates tracked · {released} declared · {pending} awaited · {sourced} with official notices. Last updated {changed date}.|
|6|Latest declared results|Open a notice to see which candidates qualify for the next stage. Tabs “Latest”, “Updated today”, “This week”.|
|7|Narrow your results|Choose the recruitment year shown in the advertisement. It may differ from the year the result was announced.|
|8|All exam results|Showing {start}–{end} of {total} updates. “View details” · “Official notice” · “Previous” · “Next”.|
|9|Results by examination|Choose a commission or exam category to see its latest notices and earlier results.|
|10|Results by state and union territory|Choose the state or territory that issued the recruitment notice. For national exams, browse by examination.|
|11|Awaited results|These exams have taken place. We show an expected result date only when the authority provides one.|
|12|Recently updated and revised results|Check what changed before using an earlier shortlist or scorecard. “Read the correction” · “See previous notice”.|
|13|Merit lists and cut-off marks|Choose your exam stage and category. A shortlist may invite you to another test or document verification. Check the final notice for selection details.|
|14|Result calendar|Compare exam dates with announced result dates. Dates marked “Expected” can change. “View exam calendar”.|
|15|How to check your result|Match the advertisement number, year and stage. Open the official notice. For a PDF, use Find to search for your full roll number, including leading zeros. For a scorecard, sign in on the authority’s website. Save a copy and read the instructions below the list.|
|16|What to do after your result|Check the next deadline and venue. Download any call letter, prepare the documents listed in the notice and watch for changes to the schedule.|
|17|Related government exam resources|Check your answer key, find your next admit card or review upcoming exam dates.|
|18|Get exam updates|Follow recruitment notices on WhatsApp or Telegram. You can check every public result here without joining. “View WhatsApp channel” · “View Telegram channel”.|
|19|Questions about exam results|Find help with scorecards, corrections and selection lists.|
|20|Continue browsing|All jobs · Exams · Admit cards · Answer keys · Exam calendar · Previous results · Back to top.|

**Verification panel after step 16 — How we check result information**

We list the recruiting authority and link to its notice when available. “Last checked” shows when an editor reviewed that source. If a notice changes, follow the latest instructions from the authority. Search Sarkari Naukri does not collect payment to show results. If a link fails, [report it](/contact) with the exam name and year. Leave out your password, roll number and personal documents.

Publish the review statement only once the workflow in §12 is operating. Confirm the payment statement against current policy.

### FAQ copy

|Question|Answer|
|---|---|
|What is a Sarkari result?|It is an update from a government recruitment or examination authority. It can be a shortlist, scorecard or selection list.|
|How often does this page change?|The update date changes when a listing is added or corrected. Each reviewed notice has its own check date.|
|Where can I find Maharashtra results?|Choose Maharashtra and then select MPSC, Police Bharti or the recruiting department. Check your district or unit where listed.|
|Can I search by name?|Some authorities publish names. If the list uses roll numbers only, use the number on your admit card.|
|Why can’t I find my roll number in the PDF?|Check the stage, region and full number. Scanned documents may require a manual check. Read all relevant lists before drawing a conclusion.|
|Is a shortlist the final result?|Only a notice identifying final selection confirms that stage. A provisional list can still require verification.|
|Where are my marks?|Use the authority’s scorecard link when it opens. A public shortlist may contain no individual marks.|
|What if no cut-off is shown?|The authority may publish thresholds separately. Check the notice for your category and stage.|
|Which notice should I use after a revision?|Read the latest correction and check which parts of the earlier notice it replaces.|
|What if the official link fails?|Open the authority’s results section and look for the notice reference. Report the broken link to us.|
|When will an awaited result be declared?|Use the date in the authority’s announcement. If no date is given, the calendar shows “Date not announced”.|

## 9. Complete UI/UX specification

### Wireframe and responsive behavior

Retain the site header and footer. Use a centered 1160 px maximum container, 16 px mobile gutters, 16 px body text, clear focus rings and at least 44 px action targets. Below 768 px use one column. From 768 to 1023 px keep the filter drawer and allow two cards where they fit. At 1024 px and above use a 260 px filter rail and flexible listing. Test with long Marathi labels and 200% zoom. Keep the first notice close to search by collapsing secondary controls.

|§8|Purpose and desktop layout|Mobile and interaction|Source and search value|
|---|---|---|---|
|1|Breadcrumb nav before H1|Wrap, preserve Home link|Route tree gives hierarchy|
|2|Compact H1 and two-line summary|Fluid heading, no banner art|Editorial config establishes scope|
|3|Labelled search form, submit and clear|Full width, keyboard Search, close suggestions on Escape|Published exam aliases resolve specific queries|
|4|One row of shortcuts|Wrap first few, “More exams” expands|Approved hubs get anchors, others apply filters|
|5|Four inline totals with date|Two-by-two summary or expandable totals|Same public snapshot provides context|
|6|Three compact newest notices|First visible, expand remaining two|Official release order answers recent intent|
|7|Sticky facets and sort above list|Filters button shows active count, Apply closes drawer|Available taxonomy narrows results without new index pages|
|8|Stacked cards, count and link pagination|Single card column, actions wrap|Published records link to canonical pages|
|9|Grouped H3 links with sample exams|Expandable groups with real links|Curated authority hubs support discovery|
|10|Alphabetical state grid, Maharashtra prominent|Searchable list with clear action|Jurisdiction mapping links regional hubs|
|11|Exam, stage, last check, expected window|Compact rows, details link|Reviewed pending records support timing queries|
|12|Timeline with old and new notice links|Show change summary first, expand history|Version log clarifies corrections|
|13|Document list grouped by exam|File type beside descriptive link|Verified attachments answer PDF queries|
|14|Table with caption, linked exam, exam date, expected date, actual date, status|Labelled stacked rows, month selector|Authority dates connect exam calendar|
|15|Ordered instructions and guide link|Readable steps with visible text|Reviewed guide answers checking intent|
|16|Stage-specific checklist and verification panel|Stack deadline, action and report link|Notice rules and editorial policy reinforce provenance|
|17|Three primary contextual links|Wrap secondary resources under More|Route registry links related tasks|
|18|Two secondary channel buttons and optional Follow|No interstitial, disclose external navigation|Approved destinations support repeat use|
|19|Native details and summary per question|Keyboard toggle, retain answers in HTML|Editorial answers cover long-tail needs|
|20|Navigation landmarks, language and policy links|Grouped links, return to top|Site route registry preserves crawl paths|

### Search, filters and states

- Query the full public dataset before pagination. Normalize Unicode, whitespace and case. Maintain reviewed aliases such as MPSC and Maharashtra Public Service Commission. Rank exact exam and year, prefix, then token matches. Offer up to six results after two characters and 250 ms. Abort stale calls. Suggestions such as “MPSC → MPSC Group B” or “SSC → SSC CGL” select a known exam. Show year and stage only from real records.
- Accessible combobox with listbox, active descendant, arrow keys, Enter and Escape. Submit works without suggestions. Keep free text in memory or history state, strip personal input from analytics and logs. Use an ordinary server form fallback with a private POST body for free text.
- Desktop rail order **State/UT → Authority → Category → Recruitment year → Status → Stage**. Provide All for each, OR within a facet and AND between facets. Sort by newest declaration, oldest declaration or recently updated. Default to relevance during search. Unknown dates last, stable ID tie-breaker. Reset page on change. Preserve selected chips and scroll on Back.
- Mobile dialog traps focus, closes on Escape, restores trigger focus and retains prior values on cancel. Buttons “Clear filters” and “Show {count} results”. Announce count changes politely. Prevent sticky elements or consent panels obscuring focused controls.
- Use Asia/Kolkata boundaries for today and Monday-to-date. Latest uses declaration date. Updated uses substantive edits. Show revisions with their own change date. Keep latest strip outside the full count and collapse it during filtering.
- Loading “Finding results…” with reserved space. Empty “No results match these filters. Try another year or clear filters.” Offer reset. Missing data “No notices are available for this selection.” Error “We couldn’t load results. Try again.” Retain controls and offer Retry. Keep dated cached rows labelled when available. Never convert a request failure to zero results.

### Card contract

```text
{exam name} · {cycle} · {stage}                    {status}
{authority} · {jurisdiction or unit}
Declared {date} · Last checked {review time IST}
{change summary only when revised}
View result details     Official notice ({domain})     Result PDF ({size if known})
```

Example pending card uses “MPSC Rajyaseva · {cycle} · {stage}”, “Awaited”, “Date not announced” and “View exam notice”. Example corrected card uses “SSC CGL · {cycle} · {stage}”, “Revised · {revision date}” and “Compare notices”. Both are layout examples. Never seed them into production. Link the title independently. Avoid nested interactive elements. Show status in text alongside colour. Hide nonexistent actions.

Category headings **UPSC Results** (CSE, NDA, CDS, IES, CMS), **SSC Results** (CGL, CHSL, GD, MTS, CPO), **MPSC Results** (Rajyaseva, Group B/C), **Banking Results** (SBI, IBPS, RBI), **Railway Results** (NTPC, Group D, ALP), **Police Results** (constable, SI), **Teaching Results**, **Defence Results**, **State PSC Results**, **Forest and Health Department Results**. Assess university and entrance exams separately for scope. Support all 28 states and eight union territories in taxonomy, exposing only populated destinations.

## 10. Individual result page template

Breadcrumb Home › Results › {approved hub} › {exam and cycle}. Skip unpublished parents. One H1 “{Exam} {cycle} {stage} Result”. Follow with status, source, visible last check and a short statement of who the notice covers. For a reviewed declaration use “{Authority} published the {stage} list for {exam} on {date}. Check {unit or list scope} before searching for your roll number.” For pending use “The {stage} examination has taken place. We have not confirmed a result notice as of {checked time}.”

|H2 in reading order|Required rendering logic|
|---|---|
|Latest update and official links|Show notice ID and date, direct authority notice, PDF and scorecard login as distinct actions. Describe access restrictions and any closing time.|
|Important dates|Exam, notice issue, declaration, revision, scorecard window and next deadline each get separate labels. Preserve date-only precision.|
|How to check your result|Use verified navigation steps, required credential types and PDF search instructions. Never embed login or store credentials.|
|Merit list and cut-off marks|Group files by post, unit and category. Preserve published General, OBC, SC, ST, EWS or other labels exactly. Include scale, stage and source page. Separate waiting, verification and final lists.|
|Selection process and next step|Show the official sequence with current stage highlighted. Include vacancies only when relevant and sourced. Explain interview, physical test, verification, medical or joining instructions only where required.|
|Related notices|Link matching exam, job, admit card, answer key, prior cycle and next stage by IDs.|
|Questions about this exam|Answer real questions about this notice. Suppress boilerplate and empty panels.|
|Official references and update history|Authority, notice number, title, URL, issue date, checked time, reviewer, dated change summary and superseded links.|

### Nine template fixtures for staging

Append {cycle} and {verified stage} to each name. Each row defines a lead instruction, supporting section and FAQ to answer from the notice. No announcement is implied.

|Exam|Lead copy|Distinct evidence and question|
|---|---|---|
|MPSC Rajyaseva|Match the advertisement number before choosing the prelims or mains list.|Separate written and final files. Which list determines eligibility for the next stage?|
|MPSC Group B|Select the post shown on your application.|Post codes and common versus post-specific lists. Does this notice cover my post?|
|SSC CGL|Choose the tier and check the list heading before searching.|Tier, post group and applicable thresholds. Which list contains my post preference?|
|SSC GD|Read the force and area labels on the shortlist.|Published region and physical-test instructions. Where is the next call letter issued?|
|UPSC CSE|Check whether the notice covers the written examination or final recommendation.|Roll-number and name lists when supplied. Does this notice require a further application?|
|SBI Clerk|Match the recruitment reference and circle before opening the scorecard.|Circle, phase and access window. When does scorecard access close?|
|IBPS PO|Check the recruitment cycle printed on the scorecard.|Phase, allotment and reserve list separately. Is this a provisional allotment?|
|RRB NTPC|Choose the railway board and notification number from your application.|Board-specific documents and level. Which board issued this shortlist?|
|Maharashtra Police Bharti|Choose your recruitment unit and check the test type.|District or unit, physical and written lists. Where are document checks scheduled?|


## 11. URL architecture

All paths use the existing HTTPS www origin. “Public” below means 200, indexable, absolute self-canonical, linked from a relevant parent and included once in the appropriate sitemap. Publication requires reviewed sources, unique utility, an assigned editor, functional links and no competing owner. Examples reserve patterns only.

|Path|Intent and publication gate|Links|Index, canonical and sitemap|
|---|---|---|---|
|/results|Current national directory with working listing|Home, exams, all approved hubs|Public|
|/results/2026 and /results/{year}|Historical notices by declaration year with month navigation and useful coverage. Hold 2026 until it serves distinct archive intent.|Hub, adjacent years and details|Public once differentiated, otherwise leave uncreated|
|/results/mpsc, /results/upsc, /results/ssc|Commission lookup with stage definitions, notice navigation and reviewed authority-specific instructions|Directory, matching exams and records|Public per qualifying hub|
|/results/banking, /results/railway|Cross-authority comparison with bank, region or board selector|Directory, authorities and details|Public if distinct inventory and guidance|
|/results/maharashtra and /results/{state}|State recruitment with department, unit and local instructions|State jobs, districts, authorities, details|Public after jurisdiction review|
|/results/{id}|Existing exact notice, e.g. /results/132|Listing, related notices, exam|Preserve public owner where useful|
|/results/ssc-cgl-result-2026|New cycle overview only if no equivalent owner and several stages need consolidation|Exam, stages and previous cycle|Public if unique, otherwise link the existing owner|
|/results/mpsc-rajyaseva-mains-result-2026|Independent stage with its own notice, instructions and durable demand|Cycle and adjacent stages|Default to cycle section. Public only after separate review|
|/results/ssc-cgl-cut-off-2026, /results/mpsc-rajyaseva-merit-list-2026|Official tables or multiple explained lists with independent value|Detail anchors, prior-year comparisons|Keep as #cut-off or #merit-list until substantial. Public if split|
|/results?page=2|Next discovery page with stable slice|Previous and next anchors|Indexable self-canonical, exclude from sitemap by choice|
|/results?state=mh&stage=mains or search response|Utility subset|Controls and clean detail links|noindex, crawlable, omit canonical for distinct subsets, exclude from sitemap|
|/mr/results, /hi/results and translated details|Full reviewed equivalent including help, statuses and source labels|Locale switch and localized parents|Public with self-canonical and reciprocal language alternates|

**Route collision check.** Existing numeric IDs may eventually equal 2026. Audit route precedence and reserved identifiers before enabling year paths. If any ambiguity exists, adopt /results/year/{year} for all archives. Keep numeric detail IDs intact. Resolve registered hub names before free slugs. Freeze slugs after publication. No status, current date or changing headline in the path.

## 12. Database and dynamic content

The workspace exposed SEO material and public rendered output. No production result models, migration history, API contract or database access were identified. The following is a logical mapping for review, not executable DDL.

**Discovery gate** — In the application repository trace the Results route through prerender, client fetch, admin editor, jobs/exams associations, caches, feeds, notification workers, head generator and sitemap. Inspect field types, existing IDs, URL uniqueness, status values, time zones, soft deletion and references. Export a read-only snapshot and test restoring it in staging. Record existing field → required concept → transform → consumer → owner. Prefer existing fields and views. Review nullable additions, backfill, indexing cost and rollback before schema work.

|Logical entity|Suggested fields|Relationships and constraints|
|---|---|---|
|Authority|id, name, aliases, official_hosts, results_index_url|One to many exams. Review delegated hosts individually.|
|Exam|id, exam_name, exam_slug, authority_id, category_ids, aliases|Stable exam identity with many cycles. Store reviewed names by locale.|
|Cycle|id, exam_id, recruitment_year, cycle_label, advertisement_no, state_codes, district_ids, unit, post_code, job_id|Use actual reference and cycle label across years. National scope explicit.|
|Stage|id, cycle_id, stage_code, display_name, sequence, exam_date, next_stage_id|Order within cycle. Prevent circular references.|
|Announcement|id, stage_id, notice_ref, result_status, list_type, announcement_date, result_date, expected_from, expected_to, next_stage, deadline, published_at, updated_at, verified_at, reviewer_id|One stage may have several lists. Separate notice issue from declaration, site publication and verification.|
|Source or file|id, announcement_id, kind, url, title, domain, checked_at, response_status, media_type, size, source_page, expires_at|Kinds include authority home, official_source_url, official_pdf_url, scorecard_url, merit_list_url and cutoff_url. Store multiple regional files as rows.|
|Threshold|announcement_id, source_id, category_label, region, post, value_text, scale, notes|Preserve published precision and qualification rules. Missing never becomes zero.|
|Revision|id, announcement_id, previous_version_id, source_id, change_summary, changed_at, editor_id|Append-only reviewed versions. One current version per notice. Preserve earlier documents with superseded warning.|
|Related resource|announcement_id, relation_type, target_id|Resolve related_exam_id, job, answer key, admit card, guides and previous cycles through valid foreign keys.|
|Publication|owner_type, owner_id, locale, path, seo_title, meta_description, canonical_path, is_indexable, is_featured, visibility, content_changed_at|Unique normalized path. Require reviewed public owner for indexing. Featuring cannot change declaration order or dates.|

### Publication and reconciliation rules

- Keep editorial state (draft, reviewed, published, held, withdrawn) separate from announcement status (awaited, declared, revised) and list type (provisional, final, reserve, verification). Expected is a sourced date qualifier on awaited notices. A revised final list can display both labels. Do not infer final selection from a written result.
- Require evidence of exam completion plus a dated check for awaited entries. Require an authority notice, scope, editor and verification time for a declaration. If the declaration date is unknown, show “Declaration date unavailable” and exclude it from date-based highlights. Remove expired forecasts pending recheck.
- Validate HTTPS destination and final redirect host against approved sources. Check document content, exam, stage, cycle, unit and issue date manually. A successful response alone is insufficient. Avoid expiring session links. Label unavailable files, route to verified notice instructions and queue review.
- Compare authority + advertisement + cycle + stage + unit/post + notice reference + list type before merging. Missing references trigger human review. Match unchanged imports idempotently. For corrections link the earlier notice, retain history and exclude replaced versions from totals. Record every old path, surviving ID and reason.
- Store timestamps in UTC and display IST. Keep civil dates as dates. Use maximum meaningful listing change for the directory update. A routine recheck changes verified_at only. Review active sources daily and on correction alerts. Queue broken or stale links for the assigned editor.
- Use a shared read model for server and client. Fetch counts, facets and rows against one version. Invalidate detail, affected hubs, archive, sitemap and social caches on publication. Compare output before enabling new reads. Roll back via feature flag and retain the old mapping until reconciled.

Illustrative query against a proposed read view. Bind filters through the application query builder and whitelist sort choices.

```sql
SELECT canonical_path, exam_name, cycle_label, stage_name,
       result_status, result_date, verified_at, COUNT(*) OVER () AS matches
FROM published_current_results
WHERE locale = :locale
  AND (:authority_id IS NULL OR authority_id = :authority_id)
ORDER BY CASE WHEN result_date IS NULL THEN 1 ELSE 0 END,
         result_date DESC, id DESC
LIMIT :page_size OFFSET :offset;
```

Return zero explicitly on empty matches. Count distinct current announcements before joining files. Declared totals include revised declarations once. Count sourced records only when a reviewed notice exists. A homepage alone does not qualify.

## 13. Technical SEO

1. **Rendering.** Preserve the prerender system if it can emit up-to-date HTML. Include H1, summary, breadcrumb, heading for each substantive section, H3 for exam groups, visible notice anchors and pagination before JavaScript. Hydration must preserve order, metadata and locale. Test normal GET and rendered output against the same publication version.
2. **Pagination.** Start with 20 records per page as a test setting. For 38 fixtures expect 20 and 18. Use real href links, unique page titles with page number, self-canonicals and 301 page=1 to the clean path. Return 404 for out-of-range pages. Preserve access to every detail even without JavaScript. See [Google pagination guidance](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading).
3. **Duplicates.** Normalize host, trailing slash and case in one hop where appropriate. Strip tracking from canonical URLs. Redirect exact aliases to their owner. Exclude sorted and filtered variants from crawlable navigation and sitemaps. Allow crawlers to see noindex. Avoid conflicting header and HTML rules. See [canonical guidance](https://developers.google.com/search/docs/crawling-indexing/canonicalization).
4. **Sitemaps.** Reuse sitemap-results.xml and inspect static sitemap overlap. Include approved public owners only with real substantive lastmod. Validate XML, status, canonical and robots before submitting the index. Preserve useful expired records with a historical label. Return a helpful 404 or 410 for removed records without replacement, 503 on temporary outages. Never redirect unrelated pages to the directory.
5. **Structured data.** Reuse stable publisher and site IDs from existing markup. Maintain Organization and WebSite identities on home. Reference those IDs from CollectionPage if consistent. Check SearchAction resolves to working search or remove it. Use a single BreadcrumbList matching visible navigation. Generate ItemList from the primary visible slice only, using canonical URLs and contiguous positions. Do not include hidden records or repeat featured cards. Reserve Article for genuinely authored guides with visible author, publication and change dates. Use NewsArticle only for genuine reporting. No JobPosting on result notices. Keep FAQ text accessible. If FAQPage is retained, ensure exact parity and make no rich-result assumption.

Example for a visible two-level trail, following [Google breadcrumb documentation](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb). Merge with the existing graph.

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {"@type":"ListItem","position":1,"name":"Home","item":"https://www.searchsarkarinaukri.com/"},
    {"@type":"ListItem","position":2,"name":"Results","item":"https://www.searchsarkarinaukri.com/results"}
  ]
}
```

6. **Performance.** Avoid hero images and blocking widgets. Split optional calendar and follow code, reserve layout space, set image dimensions, provide responsive modern formats and meaningful alt text or empty alt for decoration. Lazy-load below-fold media. Measure three cold mobile lab runs per template before and after. Inspect field data separately at the 75th percentile by device over 28 days. Target LCP ≤2.5 s, INP ≤200 ms and CLS ≤0.1 per [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals). Record insufficient field data explicitly.
7. **Localization.** Use html lang, full translations and reciprocal en-IN, mr-IN and hi-IN links only among equivalent published pages. Keep a language selector, avoid forced redirects and retain original official document titles alongside translations.

## 14. Internal linking

Paths observed in rendered navigation are candidates, not proof of destination health. Crawl before release. Resolve deep links by record ID and suppress missing matches. For each new result add a reciprocal link from the corresponding exam and recruitment page.

|Anchor|Destination|Placement|
|---|---|---|
|Latest government jobs|/jobs|Footer and next opportunities|
|Browse state government jobs|/state-government-jobs and /jobs-in-maharashtra|State module|
|Find district recruitment|/districts|Unit-specific results|
|Review exam pattern and syllabus|/exams or /exams/mpsc-rajyaseva|Matching detail|
|Get your next admit card|/admit-cards|Next stage|
|Check the answer key|/answer-keys|Related cycle notices|
|See upcoming exam dates|/exam-calendar|Result calendar|
|Read daily current affairs|/current-affairs|Preparation|
|Try a daily quiz|/quiz or /daily-assessment after matching product labels|Preparation|
|Browse study material|/digital-library|Preparation|
|Check job eligibility|/eligibility-checker|Next recruitment|
|Calculate your age for an application|/age-calculator|Eligibility context|
|Explore career guidance|/career-guidance|After selection or further preparation|
|How to check a result and read a merit list|/blogs → verified published guide URL|Checking instructions|
|Read our editorial policy|/editorial-policy|Verification panel|

## 15. Content strategy

Start with the [existing guide package](../00_NewBlog/ALL_BLOGS/21_check-government-exam-results-merit-list/01_BLOG.md). Locate its live owner before creating another guide. Each assignment includes an official example, review date, named editor, next action, hub backlink and update trigger. Skip publication when evidence is missing.

|Window|Priority and owner|Deliverable and review trigger|
|---|---|---|
|Weeks 1–2|P0 results editor|Audit records and refresh checking instructions, roll-number search, PDF download and scanned-file help after portal changes.|
|Weeks 3–4|P1 Maharashtra editor|MPSC result steps and Police Bharti unit guide with reviewed Marathi versions. Recheck new advertisements.|
|Weeks 5–6|P1 exam editor|SSC category cut-offs, provisional versus final lists and UPSC post-prelims steps. Update when stage instructions change.|
|Weeks 7–8|P1 banking and rail editors|SBI Clerk scorecard and RRB board lookup. Recheck login windows and regional routes.|
|Weeks 9–10|P2 guides editor|Document verification checklist, selection process and prior-year comparisons with clear limits. Refresh each cycle.|
|Weeks 11–13|P2 language and SEO leads|Hindi checking guide, Marathi corrections and high-demand archive gaps. Expand only after query and source review.|

Each Monday review Maharashtra sources, midweek cover national notices, Friday recheck links and weekend review unresolved questions. Corrections take priority any day. Publish a roundup only when it adds useful context.

**Notification journey.** After the result action offer Save exam, Follow authority or View channel. Explain scope and frequency, confirm explicit opt-in and provide unfollow. Keep public notices accessible without an account. Use existing preferences only after confirming the product contract. Offer calendar, practice quiz, mock tests where available and library links below next steps. No forced popups or countdowns.

For WhatsApp and Telegram verify the channel owner and URL. Use “{Exam} · {cycle} · {stage} — {verified change}. Read instructions {canonical URL}. Official notice {source URL}.” Correct earlier messages when notices change. Use the same verified facts for optional Instagram, Facebook or short video explainers. Never share candidate identifiers.

## 16. Competitor analysis

Public text snapshots reviewed on the audit date. No ranking, market share or mobile speed comparison is inferred.

|Dimension|[MySarkariNaukri](https://www.mysarkarinaukri.com/sarkari-result)|[FreeJobAlert](https://www.freejobalert.com/SARKARIRESULT/)|Decision|
|---|---|---|---|
|Architecture and search|Dedicated results landing with broad site search|Combined results, forms and admit-card portal with job search|Keep search scoped to results and label it clearly.|
|Listing and usefulness|Linked headlines with summaries mentioning cut-offs or next stages|Compact linked updates with exam and stage names|Show stage and next action without expanding every card.|
|Categories and states|SSC, railways, banking and State Jobs navigation|Category and state jobs navigation, regional notices|Separate actual result jurisdiction from job discovery. State-result depth remains unverified.|
|Detail and internal links|Exam headline links and answer-key and syllabus navigation|Article links and parallel admit-card and answer-key navigation|Connect exact cycles. Sample detail fetches failed, so depth and file quality remain unknown.|
|Mobile and interaction|Search field observed, behavior untested|Search field observed, behavior untested|Benchmark on the same phone using time to locate an MPSC notice, taps, wrong turns and consent obstacles.|

Do not assume competitor stage filters from the supplied notes. Validate search behavior and each destination in a later hands-on review. The practical opportunity is a clear Maharashtra unit selector, reviewed Marathi instructions and explicit correction history.


## 17. Analytics

A GA measurement identifier, tag loader and consent controls were visible. Property ownership, consent enforcement, existing event delivery, Search Console verification and reporting access remain unverified. Audit the existing data layer before adding listeners. Capture a baseline before phase 1 changes.

|Proposed GA4 event|Fire once when|Allowed event-specific parameters|
|---|---|---|
|result_search|Search submitted or suggestion selected|method, matched_exam_id, count_bucket|
|result_filter|A committed selection changes|facet, controlled_value, action, count_bucket|
|result_sort|Sort applied|sort_key|
|result_card_click|Internal detail activated|result_id, placement, position|
|official_source_click|Non-PDF authority link activated|result_id, source_kind, approved_domain|
|result_pdf_click|Official PDF link activated|result_id, document_kind, approved_domain|
|exam_follow|Preference successfully saved|exam_id, scope|
|result_alert_signup|Subscription confirmed by owned system|channel, scope|
|whatsapp_join_click, telegram_join_click|Corresponding outbound action|placement, exam_id if known|
|quiz_start|Practice session actually begins|origin, exam_id|

Use controlled locale and page_type values. Do not send raw search input, credentials, candidate IDs, signed links or contact details. Inspect automatic page_location, site search, outbound and file events for leakage and duplicate counts. Respect consent choices. Count official actions as the union of the two exclusive source events. A PDF click cannot establish a successful download. A channel click cannot establish a signup.

**Reporting contract**

- Daily engineering report covers failed source checks, empty searches, zero-event anomalies, sitemap drift and correction backlog. Assign failures to the record or template owner.
- Weekly Search Console report covers clicks, impressions, CTR (clicks divided by impressions), average position, query, landing page, device and branded split. Compare submitted versus indexed URLs, exclusions, crawled but unindexed and selected canonical on sampled URLs. Track hub, authority, state, detail, archive and locale separately.
- Weekly GA4 funnel covers directory sessions → search/filter → detail → official action, plus direct detail entrances and direct card-to-authority exits. Calculate success as eligible sessions with an official action divided by eligible result sessions. Report alert confirmations, outbound clicks and returning users separately.
- At days 30, 60 and 90 compare equivalent periods and flag recruitment spikes. Investigate high-impression low-CTR pages within comparable devices and positions. Inspect mismatched titles, search intent and competing URLs before rewriting. Keep a dated change log.

## 18. Implementation roadmap

Proposed sequencing starts after application access. Design event contracts and baseline measurement early. Test each slice in staging before release. Dates are planning windows, not commitments.

### Phase 1 · Existing page cleanup · Days 1–15

|ID|Owner and task|Priority|Depends on|Output|Acceptance|Test|
|---|---|---|---|---|---|---|
|A1|SEO and engineering inventory routes, data, tags and performance|P0|Read access|Snapshot, redirect ledger and baseline|All sources reconciled or gaps assigned|Diff HTML, rendered anchors, sitemap, database and GSC exports|
|A2|Editor verify links, dates, identity and revisions|P0|A1|Reviewed record ledger|Each row has decision and evidence|Open each notice, cross-check named ID clusters with second editor|
|A3|Backend unify publication query and totals|P0|A2|Shared read model|No silent omission or duplicate|Compare ordered IDs and counts across cold and warm caches|
|A4|Frontend correct metadata, dates, search labels and basic card actions|P1|A2–A3|Updated current template|No misleading status or link|Inspect source, rendered head and pending/declared examples|

### Phase 2 · UI/UX redesign · Days 16–30

|ID|Owner and task|Priority|Depends on|Output|Acceptance|Test|
|---|---|---|---|---|---|---|
|B1|Design and frontend build hero, shortcuts, totals and latest|P1|A4|Responsive first screen|Search and first notice easy to reach|Check 320–1440 px and long translations|
|B2|Search engineer build aliases, facets, sorting and pagination|P1|A3|Searchable directory|Count reflects complete filtered set|Combine year, state and stage, reset and navigate Back|
|B3|Frontend build card, drawer and failure states|P0|B1–B2|Accessible listing|All actions keyboard reachable|Simulate timeout, empty query, consent overlay and zoom|
|B4|Frontend build category, state, revision, pending and calendar components|P1|B3|Conditional modules|Only sourced dates and valid links|Test zero pending, revised final and expired forecast|

### Phase 3 · SEO architecture · Days 31–50

|ID|Owner and task|Priority|Depends on|Output|Acceptance|Test|
|---|---|---|---|---|---|---|
|C1|Backend preserve detail routes and implement template|P0|A2–A3|Existing owners plus new route registry|No numeric collision or lost content|Replay URL ledger and nine staging fixtures|
|C2|SEO build MPSC and Maharashtra pilots then UPSC, SSC, banking and railway where qualified|P1|B4, C1|Reviewed hubs and contextual links|Distinct intent and reciprocal links|Crawl from home and inspect empty state suppression|
|C3|Engineering align canonical, directives, structured data and XML|P0|C1–C2|Validated publication graph|Only eligible owners submitted|Parse XML, crawl alternate paths, compare schema to DOM|
|C4|Engineering apply approved duplicate redirects|P0|A2, C3|Versioned routing map|Every retired equivalent reaches correct 200 in one hop|Run old URL list with redirects disabled then enabled|

### Phase 4 · Content expansion · Days 51–70

|ID|Owner and task|Priority|Depends on|Output|Acceptance|Test|
|---|---|---|---|---|---|---|
|D1|Editors update guides, FAQs and selection instructions|P1|C1|Reviewed copy|Answers match notice and existing guide owner|Follow steps as candidate and check links|
|D2|Data editor add cut-offs, merit lists and archives|P1|C3|Sourced documents and archive|Every value traceable, no duplicate year path|Compare samples against source page and prior cycles|
|D3|Language leads review Marathi and Hindi pilots|P2|D1|Localized equivalents|No mixed controls or stale translations|Native review, switch locale and check reciprocal alternates|
|D4|Product add channel links and optional follow controls|P2|B3, D1|Consent-based journey|Public access remains open|Test as guest, opt in and unfollow in staging|

### Phase 5 · Analytics and quality assurance · Days 71–90

|ID|Owner and task|Priority|Depends on|Output|Acceptance|Test|
|---|---|---|---|---|---|---|
|E1|Analytics implement and reconcile event matrix|P1|A1, B3, enabled D tasks|Debug evidence and dashboard|One event per intended action, no private values|Inspect consent variants, network and GA4 DebugView|
|E2|QA run regression, accessibility, crawl and performance suite|P0|C4, enabled D tasks, E1|Signed test report|No open release blockers|Execute §19 against staging and compare baseline|
|E3|Release lead stage rollout and inspect indexing|P0|E2, release authorization|Release log and rollback evidence|Approved routes accessible with intended directives|Run §20, sample URL Inspection and watch coverage|
|E4|SEO and product review outcomes|P2|E3 and sufficient data|Prioritized follow-up list|Each action linked to measured issue|Compare cohorts and annotate release and exam dates|

## 19. Developer acceptance criteria

Record build, dataset version, device, expected result, actual result, evidence and owner for each test. These are future checks. None imply a completed deployment.

|Test|Procedure|Required outcome|
|---|---|---|
|URL integrity|Replay every existing indexed, linked and sitemap URL including 13, 14 and 132. Include invalid IDs and reserved years.|Useful existing pages stay 200 or have exact one-hop replacements. Invalid paths return genuine error codes.|
|Render parity|Compare clean HTML anchors, browser DOM and public snapshot across all pages. Separately compare eligible sitemap set.|No missing, repeated or unexpected owners. Reconcile all eight initially missing IDs individually.|
|Record identity|Stage same-name exams in two cycles, distinct stages, one correction and repeated import.|No cross-cycle merge, duplicate count or erased history. Revised final keeps both labels.|
|Source quality|Review every public destination, redirect, PDF type and notice scope. Test homepage fallback and expired scorecard.|No false download, invented date, fabricated result or unverified declared record.|
|Search|Use MPSC, full commission name, SSC CGL, mixed case, extra spaces, Marathi and absent terms. Delay an earlier request.|Expected fixtures returned, latest query wins and no private query reaches analytics.|
|Facets and pagination|Combine authority, stage and year. Apply conflicting filters, clear, sort, follow pagination and restore Back.|Correct intersection, stable ordering, count, empty message and restored state.|
|Calendar|Test midnight IST, Monday boundary, missing date, postponed forecast and revised notice.|Accurate buckets with no automatic declaration.|
|Responsive access|Check 320, 360, 390, 768, 1024 and 1440 px, iOS Safari, Android Chrome, desktop keyboard, screen reader and zoom. Test all 20 sections.|No unintended horizontal scroll, obscured focus, inaccessible dialog or clipped consent choice.|
|Metadata|Inspect raw HTML and hydrated DOM for hub, detail, archive, locale, filtered and error routes.|One intended title, H1 and canonical where applicable. Correct robots and language.|
|Schema|Run Schema Markup Validator and Google Rich Results Test for supported types. Compare IDs, positions and answers.|No syntax errors, duplicate graphs or hidden claims. Document unsupported types separately.|
|Crawl|Fetch robots, sitemap index and children. Crawl from home without JavaScript and check internal destinations.|No broken internal links, orphan public details, redirect chains, noindex sitemap entries or uncontrolled facet URLs.|
|Resilience|Test slow response, offline retry, no JavaScript, failed source and service outage.|Discovery links survive enhancement failure. Errors never masquerade as empty results.|
|Measurement|Compare cold lab runs and later field data. Test event matrix with decline, analytics-only and accepted settings.|Baseline and regressions recorded, consent respected, no duplicate conversions.|

## 20. Final launch checklist

### Before release

- [ ] Engineering maps actual application dependencies and validates a restorable backup, previous build and feature flags.
- [ ] Editor signs each record disposition, source, badge, deadline, correction and translation. Remove all sample data and unresolved tokens.
- [ ] SEO approves keyword owners, existing URL ledger, redirect targets, robots, canonical, pagination, schema and sitemap diff.
- [ ] QA attaches §19 results including mobile captures, accessibility, broken-link report, performance comparison and analytics checks.
- [ ] Release lead records unresolved items and disables unapproved optional features. No P0 defects remain.

### Release window and follow-up

- [ ] After separate implementation and release approval, enable a small reviewed set first. Fetch the directory, an existing numeric URL, new hub, prior year and invalid URL. Confirm consistent content for users and crawlers.
- [ ] Confirm live caching, status codes, official links and event delivery. Submit the validated sitemap through the verified Search Console property and inspect representative URLs.
- [ ] Within 24 hours check errors, wrong notices, consent issues and missing records. At seven days review discovery, exclusions, Google-selected canonicals and failed searches. At 28 days check field performance where available. Continue monthly outcome reviews.
- [ ] If a wrong declaration appears, hold the record, correct the source, purge affected caches and publish a correction. If routing, indexing, consent or rendering breaks broadly, disable the affected feature, restore the previous renderer and route configuration, regenerate affected sitemaps and rerun smoke tests. Preserve verified editorial corrections and revision history.

**Handoff boundary.** This file is the implementation specification. Source inspection, authenticated research, production record verification, device tests and release execution remain implementation work.

