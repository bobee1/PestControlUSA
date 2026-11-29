# PestHalt — Build Status

**Site:** PestHalt · nationwide pest control referral site · target domain **pesthalt.us** (not yet purchased)
**Repo:** github.com/bobee1/PestControlUSA · **Owner/operator:** Anjam Javed
**Phone (temporary):** (800) 555-0199 → replace with the real toll-free number before launch
**Last updated:** 2026-11-28 (Build 62)

## Previous step — Build 62: batch 58 (10 cities) + top-up ✅
- Owner approved 10-city batches with no cut to page length or quality.
- New: Schaumburg IL, Castle Rock CO, Evanston IL, Doral FL, Cheektowaga NY, Arlington Heights IL, Rochester Hills MI, Southfield MI, Pittsburg CA, Redmond WA. All 1,449–1,541 words (site median 1,473).
- New sections lifted the Wyoming and Oklahoma state pages to 67% and Sparks NV to 69%.
- 600 pages (524 city). Uniqueness average 72%, lowest 64.1% (Brockton). Audit: 0 issues.

## Next step — Build 63
- Next 10 cities by population (Missoula MT, Apple Valley CA, Mansfield TX, Pawtucket RI, Iowa City IA, Missouri City TX, Broomfield CO, Appleton WI, Bismarck ND, Lauderhill FL).
- Extra sections for Brockton MA, Carrollton TX and Lakewood CO.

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
