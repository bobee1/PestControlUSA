# Pestorix — Build Status

**Site:** Pestorix · nationwide pest control referral site · domain **pestorix.us** (bought on Spaceship 2026-12-13; renamed from PestHalt)
**Repo:** github.com/bobee1/PestControlUSA · **Owner/operator:** Anjam Javed
**Phone (temporary):** (800) 555-0199 → replace with the real toll-free number before launch
**Last updated:** 2026-12-13 (Build 66 + rebrand to Pestorix)

## Previous step — Build 66: batch 62 (10 cities) + top-up ✅
- New: Poinciana FL, Marysville WA, St. Joseph MO, Lake Elsinore CA, Camden NJ, Johnson City TN, Rogers AR, Blaine MN, Wilmington DE, Dothan AL. All 1,470–1,559 words (median 1,479). Semrush checked per city (390 units).
- New sections lifted Fishers to 65.7%, Yonkers to 67.5% and Cranston to 65.3%.
- 640 pages (564 city). Uniqueness average 72%, lowest 64.3% (Bloomington IL). Audit: 0 issues.

## Semrush catch-up ✅ complete (2026-11-30)
- All 95 pages built without Semrush data are now checked and their target keywords set (21 on 2026-11-29, 74 on 2026-11-30). Details in the register.
- Template: when a city's best keyword uses the full state name (e.g. "Hammond Indiana"), the page text now uses "City, State".
- On-page pass: "exterminator" wording in intro and meta for Pharr, Lake Charles, Bismarck, Waldorf, Lakeville MN, Pasco and Centreville; Woodbridge, VA added to Dale City.
- Semrush balance after the run: 47,290 units. New batches go back to a Semrush check per city.

## Next step — Build 67 (in progress, one page at a time)
- Done: 9/10 San Tan Valley AZ, Dublin CA, Baldwin Park CA, Bayonne NJ, Redondo Beach CA, Waukesha WI, Casas Adobes AZ, Lafayette IN, Camarillo CA (2027-01-01). Next page: Passaic NJ.
- Pages: 651 built, 0 audit issues.
- Next 10 cities by official 2020 Census population: San Tan Valley AZ, Dublin CA, Baldwin Park CA, Bayonne NJ, Redondo Beach CA, Waukesha WI, Casas Adobes AZ, Lafayette IN, Camarillo CA, Passaic NJ. Semrush paused by owner, so standard keywords unless he says otherwise.
- Extra sections for Fort Collins CO, Auburn AL and New Rochelle NY (lowest, 64-65%).
- Next service sub-pages from the Semrush plan: bed bug heat treatment, bat removal, squirrel removal.

## Done 2026-12-31
- Mouse Exterminator and Rat Exterminator sub-pages under Rodent Control (642 pages).
- Official 2020 Census counts and 2024 estimates on all city and state pages; scope now 1,841 cities of 25,000+ (564 built, 1,276 to go).
- Centreville VA ZIP codes added.

## Later builds
- Remaining city batches until all 1,866 places are live; then towns under 25,000 if wanted.
- Blog hub + posts following the Blog Post Criteria doc.
- City × service pages for top metros where Semrush shows volume.

## Deploy (Cloudflare Pages, Git-connected) — LIVE
- Google Analytics 4: G-C42XHEZG4V (set as GA_ID in tools/core.py; tracks phone_call_click). Search Console + Bing Webmaster: set up, sitemap submitted.
- Live at https://pestorix.us (custom domain on project pestorix; test address https://pestorix.pages.dev is noindex via _headers X-Robots-Tag)
- Build command: *(none)* · **Build output directory: `public`** · Functions directory: `functions` (auto-detected at repo root)
- Environment variables: `RESEND_API_KEY`, `LEAD_TO_EMAIL`, `LEAD_FROM_EMAIL`
- To rebuild locally after edits: `python3 tools/build.py && python3 tools/audit.py`

## Open decisions for the owner
1. ~~Domain~~ done: pestorix.us bought on Spaceship; connect it to Cloudflare Pages.
2. Real phone number to replace (800) 555-0199.
3. ~~City scope~~ decided: 25,000+ population first (1,866 places).
4. Email address for the site (none shown until approved).
