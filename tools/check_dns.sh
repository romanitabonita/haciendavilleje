#!/bin/bash
# Check haciendavilleje.com DNS. Usage: tools/check_dns.sh [nameserver]  (default ns1.vercel-dns.com; use "public" after the switch)
NS=${1:-ns1.vercel-dns.com}; D=haciendavilleje.com; AT=""; [ "$NS" != public ] && AT="@$NS"
fail=0
want() { local name=$1 type=$2 pat=$3; local got; got=$(dig +short $AT "$name" "$type"); if echo "$got" | grep -q -- "$pat"; then echo "ok    $type $name"; else echo "FAIL  $type $name (got: ${got:-nothing})"; fail=1; fi; }
want $D MX "mx1.improvmx.com"
want $D MX "mx2.improvmx.com"
want $D TXT "v=spf1 include:spf.improvmx.com"
want $D TXT "google-site-verification=1MC4"
want $D TXT "google-site-verification=_f-6"
want _dmarc.$D TXT "v=DMARC1"
want resend._domainkey.$D TXT "p=MIGfMA"
want send.$D CNAME "mta.net"
want rsend.$D CNAME "mta.net"
want $D A "."
want www.$D A "."
[ $fail = 0 ] && echo "PASS all records at ${NS}" || { echo "FAIL some records at ${NS}"; exit 1; }
