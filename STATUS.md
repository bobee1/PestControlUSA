# PestHalt — Build Status

**Site:** PestHalt · nationwide pest control referral site · target domain **pesthalt.us** (not yet purchased)
**Repo:** github.com/bobee1/PestControlUSA · **Owner/operator:** Anjam Javed
**Phone (temporary):** (800) 555-0199 → replace with the real toll-free number before launch
**Last updated:** 2026-11-30 (Build 65 + Semrush catch-up)

## Previous step — Build 65: batch 61 (10 cities) + top-up ✅
- New: Mount Vernon NY, Lakeville MN, Turlock CA, Rocklin CA, Framingham MA, Wesley Chapel FL, Noblesville IN, Tamarac FL, Centreville VA, Harlingen TX. All 1,492–1,576 words (median 1,477).
- New sections lifted Danbury to 68.2%, Iowa City to 68.1% and Springfield MO to 67.0%.
- 630 pages (554 city). Uniqueness average 72%, lowest 63.9% (Fishers). Audit: 0 issues.

## Semrush catch-up ✅ complete (2026-11-30)
- All 95 pages built without Semrush data are now checked and their target keywords set (21 on 2026-11-29, 74 on 2026-11-30). Details in the register.
- Template: when a city's best keyword uses the full state name (e.g. "Hammond Indiana"), the page text now uses "City, State".
- On-page pass: "exterminator" wording in intro and meta for Pharr, Lake Charles, Bismarck, Waldorf, Lakeville MN, Pasco and Centreville; Woodbridge, VA added to Dale City.
- Semrush balance after the run: 47,290 units. New batches go back to a Semrush check per city.

## Next step — Build 66
- Next 10 cities by population (Poinciana FL, Marysville WA, Saint Joseph MO, Lake Elsinore CA, Camden NJ, Johnson City TN, Rogers AR, Blaine MN, Wilmington DE, Dothan AL).
- Extra sections for Fishers IN, Yonkers NY and Cranston RI.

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
