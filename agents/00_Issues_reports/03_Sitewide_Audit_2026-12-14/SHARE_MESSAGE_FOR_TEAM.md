# Share messages — Sitewide Audit 14 Dec 2026 (SEO & UI)

Folder link (after merge to main, replace `seo-audit-2026-12-14` with `main`):
https://github.com/amolkadam5256/SearchSarkariNaukri-SEO/tree/seo-audit-2026-12-14/agents/00_Issues_reports/03_Sitewide_Audit_2026-12-14

---

## 1. Email / Slack message — developer + content team

**Subject:** SearchSarkariNaukri — SEO & UI fix plan from the 14 Dec 2026 sitewide audit (37 items)

Hi team,

The full sitewide audit of www.searchsarkarinaukri.com (14 Dec 2026) is complete. 9,915 URLs were checked, 1,095 pages were tested in a browser on desktop and phone, and 30 pages were fact-checked against official notices.

I have turned every SEO and UI finding into its own step-by-step fix file:
https://github.com/amolkadam5256/SearchSarkariNaukri-SEO/tree/seo-audit-2026-12-14/agents/00_Issues_reports/03_Sitewide_Audit_2026-12-14

Start with `00_MASTER_INDEX.md`. Each file has the problem, where it happens, root cause, fix steps, acceptance tests and a sign-off table. Please update `FIX_TRACKER.csv` as you go.

**Scope:** 37 SEO & UI findings — 3 Critical, 12 High, 15 Medium, 7 Low.

**Please start with these (Week 1–2):**
1. AUD-002 — Department pages show other employers' jobs (e.g. /department/lic lists police jobs). Temporarily noindex /department/lic and /department/ssc today.
2. AUD-003 — Wrong eligibility on /exams/ibps-po-clerk (Clerk max age is 28) and /exams/upsc-nda-na (needs Physics, Chemistry and Maths).
3. AUD-005 — Any URL with ?utm_source / fbclid / gclid returns 404 — we are losing ChatGPT, Facebook and Google Ads visitors.
4. AUD-006 / 007 — Current-affairs articles return 404 to Google; /current-affairs shows Google a different page from users.
5. AUD-008 / 009 — News sitemap points to the wrong records; ~3,900 thin aggregated /news pages are indexable (noindex them).
6. AUD-004 / 015 — Digital library copyright issue and policy pages (owner/legal decision needed).

**Owners**
- Developer: technical SEO, sitemaps, templates, rendering, UI and accessibility items.
- Content team: job/exam/admit-card/result facts, sources and "last verified" dates.
- SEO team: index/noindex decisions, keyword mapping, Search Console exports.

**Rules for every fix**
- Get approval before changing the live site.
- Test on a private copy → release with a backup → recheck the original problem on the live site → short evidence note.
- Do not change existing URLs (use 301 or the duplicate flow).
- Facts only from the official notice — never from aggregator sites.
- Prefer unpublish/noindex over deleting content.

There are also 8 backend / security items. I will send those to the developer privately — please do not discuss them in public channels or tickets.

Please reply with an estimate for the Week 1–2 items by <date>.

Thanks,
Amol Kadam
Growthik Media

---

## 2. Short WhatsApp version

Hi team 👋 The 14 Dec SearchSarkariNaukri sitewide audit is done. 37 SEO & UI fixes, one step-by-step file each:
https://github.com/amolkadam5256/SearchSarkariNaukri-SEO/tree/seo-audit-2026-12-14/agents/00_Issues_reports/03_Sitewide_Audit_2026-12-14

Start with 00_MASTER_INDEX.md. Top priority this week:
1) Department pages showing wrong jobs (AUD-002)
2) Wrong exam eligibility – IBPS Clerk, NDA (AUD-003)
3) Tracking-link URLs giving 404 (AUD-005)
4) Current-affairs 404 + news sitemap/news noindex (AUD-006 to 009)

Please update FIX_TRACKER.csv as you finish items. Backend/security items I'll share privately with the developer. 🙏

---

## 3. Private note to the developer (send directly, not in a group or repo)

Hi <developer name>, separate from the SEO list, the audit found 8 backend/security items (AUD-001, 017, 018, 019, 035, 036, 041, 042). AUD-001, 018 and 019 are urgent — please treat them before other work. I'll share the audit's developer-only note and the details with you directly. Please don't put them in GitHub issues or group chats until they are fixed.
