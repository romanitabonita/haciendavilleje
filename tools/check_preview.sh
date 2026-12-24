#!/bin/sh
# NL.11 check: every page in tools/pages.json returns HTTP 200 from the given base URL.
BASE="${1:-https://haciendavilleje.vercel.app}"
fail=0
for p in $(python3 -c "import json;d=json.load(open('tools/pages.json'));ps=d['pages'] if isinstance(d,dict) else d;print(' '.join(x['path'] for x in ps))"); do
  code=$(curl -s -o /dev/null -w "%{http_code}" -m 30 "$BASE$p")
  [ "$code" = "200" ] || { echo "FAIL $code $p"; fail=1; }
done
code=$(curl -s -o /dev/null -w "%{http_code}" -m 30 "$BASE/en/"); case "$code" in 301|302|307|308) ;; *) echo "FAIL $code /en/ (expected redirect)"; fail=1;; esac
[ $fail = 0 ] && echo "PASS all pages 200 at $BASE"
exit $fail
