#!/bin/bash
# Local funnel-shape smoke test for moco-crust server.js
cd "$(dirname "$0")"
export PORT=8092 BREVO_API_KEY=
node server.js > /tmp/mcc_local.log 2>&1 &
SRV=$!
sleep 0.9
echo "== healthz"; curl -s localhost:8092/healthz; echo
echo "== / title"; curl -s localhost:8092/ | grep -o '<title>[^<]*' | head -1
echo "== /menu title"; curl -s localhost:8092/menu | grep -o '<title>[^<]*' | head -1
echo "== utm GET"; curl -s -o /dev/null -w '%{http_code}\n' 'localhost:8092/?utm_content=smoke-utm'
echo "== /open"; curl -s -o /dev/null -w 'code=%{http_code} type=%{content_type} size=%{size_download}\n' 'localhost:8092/open?t=local-smoke'
echo "== index.html 301"; curl -s -o /dev/null -w '%{http_code} -> %{redirect_url}\n' localhost:8092/index.html
echo "== style.css"; curl -s -o /dev/null -w 'code=%{http_code} type=%{content_type}\n' localhost:8092/style.css
echo "== shop img (pre-inject: 404 expected)"; curl -s -o /dev/null -w 'code=%{http_code} type=%{content_type} size=%{size_download}\n' localhost:8092/assets/shop/moco-crust-1.jpg
echo "== x-robots header"; curl -s -I localhost:8092/ | grep -i x-robots
echo "== 404 body code"; curl -s -o /dev/null -w '%{http_code}\n' localhost:8092/nope
echo "== POST contact (no key -> 502 + CONTACT logged)"; curl -s -o /dev/null -w '%{http_code}\n' -X POST localhost:8092/contact --data-urlencode 'name=Smoke Test' --data-urlencode 'email=smoke@example.com' --data-urlencode 'message=Local shape probe.' --data-urlencode 'purpose=Table request' --data-urlencode 'date=2027-01-15' --data-urlencode 'time=Noon' --data-urlencode 'party=4'
echo "== POST contact missing fields -> 400"; curl -s -o /dev/null -w '%{http_code}\n' -X POST localhost:8092/contact --data-urlencode 'name=OnlyName'
echo "== funnel log lines"
grep -E '^(OPEN|CLICK|CONTACT|MAILERR|listening) ' /tmp/mcc_local.log
sleep 0.2
kill $SRV 2>/dev/null
wait $SRV 2>/dev/null
echo "SMOKE-DONE"
