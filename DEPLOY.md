# DEPLOY — moco-crust

Built 2026-12-22 on card t_1c9bed0f (dispatch 00:49 PST; build+sweep done in attempt 1, closeout + send seat finished in the 12-22 retry). Banked; t1 send seat parked to 2026-12-22 07:30 EST (recipient-local window).

- Shop: MoCo Crust — NY-inspired pizza, 1907 Seminary Rd (Montgomery Hills), Silver Spring MD. Opens 2026-12-28 in the former Meleket space; owners = the Lime & Cilantro partners (Danny Chavez + Fathi Sarsouri) per MoCo Show 2026-12-21 + Source of the Spring. Pre-open: no hours/phone/prices published — omitted from site copy.
- Repo: github.com/gnaritas/moco-crust (public, main; HEAD 1ab9045 = sweep fixes: gallery 2x2 after hero, sage AA 4.77:1, centered form, short labels, table-request helper)
- Railway: workspace "Ramon Leon's Projects", project onsmalltalk-fleet-5 `d26b7ebe-7e42-4325-90b8-0d5a9c8479ff`, service `moco-crust` `8f43e0f2-89df-4b3a-96f6-561b904692ea`
- Service domain: https://moco-crust-demo.up.railway.app (domain id f5ddfb3e-161f-4d4b-8b1c-13bb089fa33e)
- Pitch/demo URL: https://moco-crust.onsmalltalk.com via wildcard-router (map.json entry commit 5bf371c, router serving — proven by live 200 + title + gallery curl walk 2026-12-22 02:5x PST)
- Deploys: 5a19d966 (gallery) → 58d78fc9 → 669e9edc → **f702d355 SUCCESS final** (12-22 10:43:56Z, built right after sweep-fix commit 1ab9045; running container `listening 8080 moco-crust` at 10:44:27Z proves final artifact)
- BREVO_API_KEY seeded 2026-12-22 (attempt-1 run); proven live: form POST /contact → 303 /thanks with CONTACT log line and zero MAILERR. Relay goes straight to the owner inbox (enjoy@limencilantro.com) per sibling convention (arch-and-river); pre-pitch probe bodies are labeled system tests.
- railpack.json provider=node pin in place (public/ dir would otherwise Caddy-hijack); node served proofs on the FINAL container: healthz 200 {"ok":true}, x-robots-tag header, /open?t= 200 image/gif 43B, utm GET logs CLICK line, 404 + sitemap 200.
- Funnel canon: OPEN/CLICK/CONTACT JSON lines, URLSearchParams token parse, bare console.log (live-verified in container logs 12-22 with probe tokens; owner-touch tokens t1+).
- noindex, nofollow on all pages (demo era). On payment: strip meta + x-robots-tag, re-pin canonical/og/sitemap/robots to moco-crust.onsmalltalk.com, redeploy.
- Owner domain: mococrust.com (registered per Verisign RDAP; Porkbun 302 → l.ink "A Brand New Domain!" park, re-verified 2026-12-22) — parked placeholder = pitch angle; connect at delivery if owner wants (Porkbun-native collab per PRODUCTION_OPS §10 / PAYMENT.md §Sales terms).
- Verify gates: _verify.py PASS (9 pages, 0 fail 0 warn, origin -demo host; identity_clean/noindex/NAP-footer/sitemap-vs-origin all green) + live curl walk 2026-12-22 (9 pages 200 + titles + content-type, gallery assets 4/4 200 image/jpeg).
- Render sweep (attempt 1): 9 pages × desktop 1280px + mobile 390px full-page shots in shots/ (+ sheet montages); defect pass fixed in 1ab9045, final sweep green on the deployed artifact.
- Photos: 4 own IG @mococrust photos (receipt photos/photos_receipt.json, source=instagram; canonical copy projects/websites/photos/moco-crust/); gallery gph-sec 2x2 after hero; signage/name attribution matched.
- Map/route: wildcard-router map.json entry `moco-crust -> https://moco-crust-demo.up.railway.app` (commit 5bf371c, pushed, router live-serving).
- tz: America/New_York seeded (shop_tz 1907 Seminary Road, Silver Spring, MD 20910). tz_gate check exit 3 at 05:57 EST (correctly out of window); park stamp 2026-12-22T07:30:00-05:00.
- Send: _pitch_moco-crust.send.py (top-level, exotic-eats-dumas 12-22 lineage) — --check-only all legs green 12-22 03:0x PST (109 core words, 2 links, token moco-crust-t1, founder bundle live, utm lands home, registry clean, owner stem parked no-NAP). Ladder dates computed by script at send: t2/t3/t4 = +5/+10/+15 business days (US holidays 12-25, 1-1, 1-18, 2-15).
- lane.db: deploys + services rows present; export + verify 5x IDENTICAL rc=0 (2026-12-22, this card).
- Pilot: OMITTED (v7 single-subject era; pilot ENDED 2026-12-03).
