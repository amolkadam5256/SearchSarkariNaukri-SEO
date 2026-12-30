# 12 · Developer handoff

Everything sent to the developer (or their AI coding assistant) goes here, as one dated folder: `YYYY-MM-DD_Topic/`.

Each pack has the same files, so a developer or an AI can use it without extra context:

| File | Purpose |
|---|---|
| `README.md` | Site context, current numbers, rules, every task in full (evidence, why, fix, code, "Done when") |
| `DEVELOPER_TODO.md` | Week-by-week checklist with tick boxes |
| `AI_AGENT_BRIEF.md` | Instructions for an AI coding assistant |
| `tasks.json` / `tasks.csv` | Same tasks, machine-readable and a status tracker |
| `verify_fixes.sh` | PASS/FAIL tests against the live site |

Rules: site content only, with no agency or personal names, emails, keys or server details. Task IDs carry on the `SSN-NN` series. SEO, GEO and UI scope only.

Current open pack (18 tasks, 30 Dec 2026): [`../../Developer_Handoff_2026-12-30/`](../../Developer_Handoff_2026-12-30/README.md). Add new tasks there while it is open, or start a new dated folder here.
