# PestHalt — Build Status

**Site:** PestHalt · nationwide pest control referral site · target domain **pesthalt.us** (not yet purchased)
**Repo:** github.com/bobee1/PestControlUSA · **Owner/operator:** Anjam Javed
**Phone (temporary):** (800) 555-0199 → replace with the real toll-free number before launch
**Last updated:** 2026-11-26 (Build 46)

## Previous step — Build 45: city pages batch 43 ✅
- Westminster, San Leandro, Santa Barbara (CA), Clifton NJ, Waukegan and Champaign IL, Bloomington MN, Greenville NC, Newton MA, Santa Fe NM.

## Current step — Build 46: city pages batch 44 ✅ complete
- **Cities live:** Lawrence MA, Springdale AR, Troy MI, Citrus Heights, Manteca, Whittier (CA), Ogden UT, Deerfield Beach FL, Temple TX, Danbury CT.
- **Keyword highlights (Semrush US):** pest control Citrus Heights 170 (KD 2); pest control Lawrence MA 140 (KD 8); pest control Whittier 170 (KD 8); pest control Ogden Utah 260 (KD 14); pest control Ogden 590 (KD 23); pest control Temple TX 390 (KD 23). About 1,160 Semrush units left.
- **City-specific topics:** Massachusetts landlord pest duties (Lawrence), darkling beetles from poultry farms (Springdale), spongy moth caterpillars (Troy), yellowjackets in lawns (Citrus Heights), black widows in newer homes (Manteca), ticks near the Puente Hills (Whittier), earwigs (Ogden), no-see-ums at the beach (Deerfield Beach), squirrels in attics (Temple), deer ticks around Candlewood Lake (Danbury).
- **Checks:** 515 pages, 0 issues; batch uniqueness 65–78%; responsive 360/768/1280 clean.

## Coming next — Build 47: city pages batch 45 (10 cities)
- Proposed: Town 'n' Country FL, Mission and Bryan TX, Hawthorne, Livermore, Lake Forest and San Ramon (CA), Medford OR, Sioux City IA, Franklin TN.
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
