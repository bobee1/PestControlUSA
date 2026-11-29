# PestHalt — Build Status

**Site:** PestHalt · nationwide pest control referral site · target domain **pesthalt.us** (not yet purchased)
**Repo:** github.com/bobee1/PestControlUSA · **Owner/operator:** Anjam Javed
**Phone (temporary):** (800) 555-0199 → replace with the real toll-free number before launch
**Last updated:** 2026-11-28 (Build 59)

## Previous step — Build 59: batch 55 + quality pass 11 + top-up ✅
- New: Pasco WA, Milpitas CA, Carmichael CA, Chino Hills CA, Flower Mound TX.
- 2 hand-written FAQs for the 40 batch 42–45 cities; 0 look-alikes.
- New extra sections lifted South Jordan, Grand Rapids and Rancho Cordova to about 67%.
- 580 pages (504 city). 459 cities have 6 FAQs. Uniqueness average 72%, lowest 63% (Lansing). Audit: 0 issues.

## Next step — Build 60
- Next 5 cities by population (Pleasanton CA, Cedar Park TX, Bellflower CA, Loveland CO, Racine WI).
- Hand-written FAQs for batch 46–49 cities.
- Extra local sections for Lansing, Aurora CO and Springfield MO.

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
