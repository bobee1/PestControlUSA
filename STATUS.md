# PestHalt — Build Status

**Site:** PestHalt · nationwide pest control referral site · target domain **pesthalt.us** (not yet purchased)
**Repo:** github.com/bobee1/PestControlUSA · **Owner/operator:** Anjam Javed
**Phone (temporary):** (800) 555-0199 → replace with the real toll-free number before launch
**Last updated:** 2026-11-28 (Build 64)

## Previous step — Build 64: batch 60 (10 cities) + top-up ✅
- New: Bolingbrook IL, Ellicott City MD, Bowling Green KY, Jacksonville NC, New Britain CT, Kalamazoo MI, Redlands CA, Dale City VA, Glen Burnie MD, Gulfport MS. All 1,442–1,542 words (median 1,475).
- New sections lifted Sioux City to 68% and Minneapolis and Manchester NH to 69%.
- 620 pages (544 city). Uniqueness average 72%, lowest 63.7% (Danbury). Audit: 0 issues.

## Next step — Build 65
- Next 10 cities by population (Mount Vernon NY, Lakeville MN, Turlock CA, Rocklin CA, Framingham MA, Wesley Chapel FL, Noblesville IN, Tamarac FL, Centreville VA, Harlingen TX).
- Extra sections for Danbury CT, Iowa City IA and Springfield MO.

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
