# PestHalt — Build Status

**Site:** PestHalt · nationwide pest control referral site · target domain **pesthalt.us** (not yet purchased)
**Repo:** github.com/bobee1/PestControlUSA · **Owner/operator:** Anjam Javed
**Phone (temporary):** (800) 555-0199 → replace with the real toll-free number before launch
**Last updated:** 2026-11-26 (Build 45)

## Previous step — Build 44: city pages batch 42 ✅
- Chino, Indio, Hemet, Merced (CA), Alafaya FL, Lawton OK, Avondale AZ, Germantown MD, Trenton NJ, Fort Smith AR.

## Current step — Build 45: city pages batch 43 ✅ complete
- **Cities live:** Westminster, San Leandro, Santa Barbara (CA), Clifton NJ, Waukegan and Champaign IL, Bloomington MN, Greenville NC, Newton MA, Santa Fe NM. Site passes 500 pages.
- **Keyword highlights (Semrush US):** pest control Westminster CA 50 (KD 5); pest control Clifton NJ 170 (KD 7); pest control Bloomington MN 70 (KD 10); pest control Greenville NC 590 (KD 13); pest control Newton MA 170 (KD 17); pest control Santa Fe 590 (KD 27). About 1,370 Semrush units left.
- **City-specific topics:** Little Saigon restaurant pest control (Westminster), skunks under homes (San Leandro), roof rats under clay tile roofs (Santa Barbara), house centipedes (Clifton), lakefront spiders and midges (Waukegan), Campustown roaches (Champaign), deer ticks in the Minnesota River Valley (Bloomington), fire ant broadcast baiting (Greenville NC), mice in balloon-framed walls (Newton), pests in pueblo-style roofs and vigas (Santa Fe).
- **Checks:** 505 pages, 0 issues; batch uniqueness 67–80%; responsive 360/768/1280 clean.

## Coming next — Build 46: city pages batch 44 (10 cities)
- Proposed: Lawrence MA, Springdale AR, Troy MI, Citrus Heights, Manteca and Whittier (CA), Ogden UT, Deerfield Beach FL, Temple TX, Danbury CT.
- Scope rule (owner, 2026-11-27): all 50 states (Alaska and Hawaii stay) plus Washington, DC; no overseas territories.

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
