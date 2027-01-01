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

## Next step — Build 68 (10 pages, one page at a time)
- Cities (next 10 by official 2020 Census population): Decatur IL, Saint Charles MO, Maple Grove MN, Union City CA, Walnut Creek CA, Yuba City CA, North Richland Hills TX, Eastvale CA, Gaithersburg MD, Albany GA. Semrush paused by owner, so standard keywords unless he says otherwise.
- Extra local sections for the least unique pages: Fort Collins CO (64%), Auburn AL and New Rochelle NY (about 65%); Lafayette IN (68.8%) can join them.
- Next service sub-pages from the Semrush plan: bed bug heat treatment, bat removal, squirrel removal.
- Semrush backfill for Build 67 cities (about 40 units per city) once the owner allows it.

## Done 2027-01-01 — Build 67 complete (652 pages, 0 audit issues, average uniqueness 71.5%)
- 10 city pages: San Tan Valley AZ, Dublin CA, Baldwin Park CA, Bayonne NJ, Redondo Beach CA, Waukesha WI, Casas Adobes AZ, Lafayette IN, Camarillo CA, Passaic NJ (1,627-1,700 words; 68.8-81.4% unique).
- Template fixes: single-ZIP wording ("ZIP code 94568", 33 pages); census-designated places say "community" instead of "city" (34 pages, Honolulu kept as city).
- San Tan Valley marked as a town (incorporated Sept 17, 2025). ZIP data added for San Tan Valley, Baldwin Park, Lafayette IN (47909) and Camarillo (93011).
- Scope: 574 of 1,841 cities built, 1,266 to go.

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
