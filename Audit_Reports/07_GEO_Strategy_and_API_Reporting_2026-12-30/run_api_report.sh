#!/bin/bash
# SSN: Search Console + GA4 report via official APIs (read-only). Key stays outside git.
DIR="$(cd "$(dirname "$0")" && pwd)"
KEY="$HOME/.config/growthik/ssn-sa.json"
[ -f "$KEY" ] || { echo "No key at $KEY. See 06_API_Setup_SSN.md"; exit 1; }
python3 "$HOME/.claude/skills/growthik-seo-geo-audit/scripts/gsc_ga4_report.py" \
  --site "https://www.searchsarkarinaukri.com/" --ga4 546903874 --key "$KEY" \
  --brand "search sarkari,searchsarkari,sarkarinaukri.com,searchsarkarinaukari" \
  --out "$DIR/../../agents/02_Reports_GSC_GA4/api" --days 28
