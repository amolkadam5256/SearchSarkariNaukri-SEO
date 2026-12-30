# GEO-07. GA4 has 0 key events; AI referrals not tracked as leads

**Priority:** High · **Module:** Lead attribution · **Owner:** Developer + Amol · **Status:** Open · **Retest:** after deploy

## Evidence (30 Dec 2026)
GA4 (2–29 Dec): 4,807 sessions, 171 from "AI Assistant", **0 key events**. Search Console is not linked to GA4.

## Why it matters
Without key events you can't show AI-generated leads or the value of SEO/GEO work (roadmap KPI "AI-generated leads").

## Exact fix (code level)
1. Developer: push GTM/gtag events: `apply_click` (official apply link), `notification_download` (PDF), `whatsapp_join`, `job_alert_signup`, with params `job_id`, `department`, `language`.
2. Amol: GA4 Admin → Events → mark these four as **key events**. Admin → Product links → link Search Console (www property).
3. Report: GA4 Data API `sessionSource` contains chatgpt / perplexity / gemini / copilot → AI-referral sessions and key events (the script does this).

## Acceptance test
GA4 DebugView shows the 4 events; the next API report shows key events > 0 and an "AI referral sources" table.

## Rollback
Revert the template/route change; no data is deleted.
