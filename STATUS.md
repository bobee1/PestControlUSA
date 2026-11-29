# PestHalt — Build Status

**Site:** PestHalt · nationwide pest control referral site · target domain **pesthalt.us** (not yet purchased)
**Repo:** github.com/bobee1/PestControlUSA · **Owner/operator:** Anjam Javed
**Phone (temporary):** (800) 555-0199 → replace with the real toll-free number before launch
**Last updated:** 2026-11-28 (Build 60)

## Previous step — Build 60: batch 56 + final FAQ pass + top-up ✅
- New: Pleasanton CA, Cedar Park TX, Bellflower CA, Loveland CO, Racine WI.
- Extra hand-written FAQs for the last 10 cities (batch 46): FAQ pass complete, all 509 city pages covered.
- Fixed an outdated mosquito district name on the Norwalk and South Gate pages.
- New extra sections lifted Lansing, Aurora CO and Springfield MO to 66–67%.
- 585 pages (509 city). Uniqueness average 72%, lowest 63.5% (Lehi). Audit: 0 issues.

## Next step — Build 61
- Next 5 cities by population (Hammond IN, Woodbury MN, Alameda CA, Wyoming MI, Rapid City SD).
- Extra local sections for Lehi, Boynton Beach and Sioux Falls.
- With the FAQ pass done, consider resuming larger city batches or starting the blog (read the blog rules doc first).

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
