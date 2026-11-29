# PestHalt — Build Status

**Site:** PestHalt · nationwide pest control referral site · target domain **pesthalt.us** (not yet purchased)
**Repo:** github.com/bobee1/PestControlUSA · **Owner/operator:** Anjam Javed
**Phone (temporary):** (800) 555-0199 → replace with the real toll-free number before launch
**Last updated:** 2026-11-28 (Build 58)

## Previous step — Build 58: batch 54 + quality pass 10 + top-up ✅
- New: Georgetown TX, Bloomington IN, Auburn AL, Bloomington IL, Kendall FL.
- 2 hand-written FAQs for the 40 batch 38–41 cities; 1 look-alike rewritten before publishing.
- New `extra` local sections (content/extras.py) lifted Alhambra to 66%, Springfield IL to 65%, Nashua to 71%.
- 575 pages (499 city). 419 cities have 6 FAQs. Uniqueness average 72%, lowest 62% (South Jordan, Grand Rapids). Audit: 0 issues.

## Next step — Build 59
- Next 5 cities by population (Pasco WA, Milpitas CA, Carmichael CA, Chino Hills CA, Flower Mound TX).
- Hand-written FAQs for batch 42–45 cities.
- Extra local sections for South Jordan, Grand Rapids and Rancho Cordova.

## Later builds
- Remaining city batches until all 1,866 places are live; then towns under 25,000 if wanted.
- Blog hub + posts following the Blog Post Criteria doc.
- City × service pages for top metros where Semrush shows volume.

## Deploy (Cloudflare Pages, Git-connected)
- Build command: *(none)* · **Build output directory: `public`** · Functions directory: `functions` (auto-detected at repo root)
- Environment variables: `RESEND_API_KEY`, `LEAD_TO_EMAIL`, `LEAD_FROM_EMAIL`
- To rebuild locally after edits: `python3 tools/build.py && python3 tools/audit.py`

## Open decisions for the owner
1. Confirm pesthalt.us is free and buy it (or pick the backup).
2. Real phone number to replace (800) 555-0199.
3. ~~City scope~~ decided: 25,000+ population first (1,866 places).
4. Email address for the site (none shown until approved).
