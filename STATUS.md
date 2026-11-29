# PestHalt — Build Status

**Site:** PestHalt · nationwide pest control referral site · target domain **pesthalt.us** (not yet purchased)
**Repo:** github.com/bobee1/PestControlUSA · **Owner/operator:** Anjam Javed
**Phone (temporary):** (800) 555-0199 → replace with the real toll-free number before launch
**Last updated:** 2026-11-28 (Build 61)

## Previous step — Build 61: batch 57 + top-up ✅
- New: Hammond IN, Woodbury MN, Alameda CA, Wyoming MI, Rapid City SD.
- New extra sections lifted Lehi, Boynton Beach and Sioux Falls to 67–69%.
- 590 pages (514 city). Uniqueness average 72%, lowest 63.4% (Wyoming state page). Audit: 0 issues.

## Next step — Build 62
- Next 5 cities by population (Schaumburg IL, Castle Rock CO, Evanston IL, Doral FL, Cheektowaga NY).
- Extra sections for the Wyoming and Oklahoma state pages and Sparks NV.
- Open question for the owner: larger city batches (about 10 per build) or start the blog.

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
