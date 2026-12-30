#!/bin/bash
# Verify SEO/GEO fixes for searchsarkarinaukri.com (read-only). Usage: bash verify_fixes.sh [base_url]
B="${1:-https://www.searchsarkarinaukri.com}"
UA="Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
pass=0; fail=0
ok(){ echo "PASS  $1  $2"; pass=$((pass+1)); }
no(){ echo "FAIL  $1  $2"; fail=$((fail+1)); }
get(){ curl -s -A "$UA" "$B$1" > "$T/p.html"; }
robots(){ grep -oE 'name="robots" content="[^"]*"' "$T/p.html" | head -1 | sed 's/.*content="//; s/"//'; }

# SSN-01 JobPosting: known affected range + 3 newest jobs
curl -s "$B/sitemap-jobs.xml" | grep -oE '<loc>[^<]+' | sed 's/<loc>//' > "$T/jobs.txt"
newest=$(awk -F'--' '{print $NF" "$0}' "$T/jobs.txt" | sort -rn | head -3 | cut -d' ' -f2)
miss=0; n=0; for u in "$B/jobs/nalco-nalco-2026--11115" "$B/jobs/south-western-railway-south-western-railway-2026--11116" "$B/jobs/fssai-fssai-2026--11105" $newest; do
  n=$((n+1)); curl -s -A "$UA" "$u" | grep -q '"JobPosting"' || { miss=$((miss+1)); echo "      missing: $u"; }; done
[ $miss -eq 0 ] && ok SSN-01 "$n sampled jobs have JobPosting" || no SSN-01 "$miss of $n sampled jobs have no JobPosting"

# SSN-02 old Bombay HC URL must not redirect to another job
r=$(curl -s -o /dev/null -w '%{http_code} %{redirect_url}' -A "$UA" "$B/jobs/bombay-high-court-bhc-2026-recruitment-drive-2-gardener-helper-vacancies-announced--4268")
case "$r" in 410*|404*) ok SSN-02 "$r";; *bombay*) ok SSN-02 "$r";; *) no SSN-02 "$r";; esac

# SSN-03 department hubs indexable + in sitemap
for h in maharashtra-police mpsc; do get "/department/$h"; rb=$(robots)
  [[ "$rb" == index* ]] && ok SSN-03 "/department/$h robots=$rb" || no SSN-03 "/department/$h robots=$rb"; done
curl -s "$B/sitemap-departments.xml" | grep -q maharashtra-police && ok SSN-03 "police hub in sitemap" || no SSN-03 "police hub not in sitemap"

# SSN-04 duplicate pairs: newer must redirect
for pair in 11111:10828 11029:10742 10993:10841 10839:9117 10586:8756 10574:9270; do new=${pair%%:*}
  u=$(grep -- "--$new\$" "$T/jobs.txt" | head -1)
  [ -z "$u" ] && { ok SSN-04 "--$new no longer in sitemap"; continue; }
  c=$(curl -s -o /dev/null -w '%{http_code}' -A "$UA" "$u"); [ "$c" = 301 ] && ok SSN-04 "--$new redirects" || no SSN-04 "--$new still $c and in sitemap"; done

# SSN-05 Marathi job page lang
get "/jobs/nalco-nalco-2026--11115"; l=$(grep -oE '<html[^>]*lang="[^"]*"' "$T/p.html" | grep -oE 'lang="[^"]*"')
[[ "$l" == *mr* ]] && ok SSN-05 "$l" || no SSN-05 "Marathi job page has $l"

# SSN-06 new hub pages exist and are indexable
for p in /exams/talathi /department/zilla-parishad; do c=$(curl -s -o "$T/p.html" -w '%{http_code}' -A "$UA" "$B$p"); rb=$(robots)
  [ "$c" = 200 ] && [[ "$rb" == index* ]] && ok SSN-06 "$p" || no SSN-06 "$p status=$c robots=$rb"; done

# SSN-09 repeated-word / generic slugs in sitemap
n=$(grep -cE '/jobs/([a-z0-9]+)-\1-|/jobs/(government-)?job--' "$T/jobs.txt"); [ "$n" -eq 0 ] && ok SSN-09 "0 bad slugs" || no SSN-09 "$n bad slugs in sitemap"

# SSN-12 year in homepage title
get "/"; y=$(date +%Y); t=$(grep -oE '<title[^>]*>[^<]*' "$T/p.html" | head -1 | sed 's/<title[^>]*>//')
[[ "$t" == *"$y"* || "$t" == *"$((y+1))"* ]] && ok SSN-12 "title year ok: $t" || no SSN-12 "title: $t"

# SSN-13 department entity @id
get "/department/maharashtra-police"; grep -q 'department/maharashtra-police#org' "$T/p.html" && ok SSN-13 "department entity has @id" || no SSN-13 "department entity has no @id"

# SSN-14 /index.html and blog page 2
c=$(curl -s -o /dev/null -w '%{http_code}' -A "$UA" "$B/index.html"); [ "$c" = 301 ] && ok SSN-14 "/index.html 301" || no SSN-14 "/index.html returns $c"
get "/blogs?page=2"; grep -q 'canonical" href="[^"]*page=2' "$T/p.html" && ok SSN-14 "blog page 2 self canonical" || no SSN-14 "blog page 2 canonical not ?page=2"

# SSN-11 sample sitemap job URLs must not be noindex
bad=0; for u in $(head -40 "$T/jobs.txt"); do curl -s -A "$UA" "$u" | grep -q 'content="noindex' && bad=$((bad+1)); done
[ $bad -eq 0 ] && ok SSN-11 "40 sampled sitemap jobs indexable" || no SSN-11 "$bad of 40 sampled sitemap jobs are noindex"

# SSN-16 SearchAction removed
get "/"; grep -q SearchAction "$T/p.html" && no SSN-16 "SearchAction still present" || ok SSN-16 "no SearchAction"

# SSN-17 manifest link
grep -q 'rel="manifest"' "$T/p.html" && ok SSN-17 "manifest linked" || no SSN-17 "no manifest link"

# SSN-18 llms.txt hubs
n=$(curl -s "$B/llms.txt" | grep -ci maharashtra); [ "$n" -ge 3 ] && ok SSN-18 "llms.txt lists $n Maharashtra links" || no SSN-18 "llms.txt Maharashtra links: $n"

echo; echo "Total: $pass PASS, $fail FAIL  ($B, $(date '+%Y-%m-%d %H:%M'))"
echo "Not testable from outside: SSN-07 (GA4 DebugView), SSN-08 (CTR after 28 days), SSN-10 (sample 20 jobs), SSN-15 (Search Console export)."
