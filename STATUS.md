# PestHalt — Build Status

**Site:** PestHalt · nationwide pest control referral site · target domain **pesthalt.us** (not yet purchased)
**Repo:** github.com/bobee1/PestControlUSA · **Owner/operator:** Anjam Javed
**Phone (temporary):** (800) 555-0199 → replace with the real toll-free number before launch
**Last updated:** 2026-11-26 (Build 48)

## Previous step — Build 47: city pages batch 45 ✅
- Town 'n' Country FL, Mission and Bryan TX, Hawthorne, Livermore, Lake Forest, San Ramon (CA), Medford OR, Sioux City IA, Franklin TN.

## Current step — Build 48: city pages batch 46 ✅ complete
- **Cities live:** Auburn and Kennewick WA, Baytown TX, Brooklyn Park MN, Newport Beach and Buena Park CA, Westland and Farmington Hills MI, Cicero IL, Warwick RI.
- **Keyword highlights (Semrush US):** pest control Auburn WA 110 (KD 8); pest control Buena Park 140 (KD 9); pest control Farmington Hills 210 (KD 9); exterminator Kennewick 320 (KD 12); pest control Newport Beach 390 (KD 13); pest control Kennewick 480 (KD 21). About 800 Semrush units left.
- **City-specific topics:** Norway rats along the Green River (Auburn), northern scorpions (Kennewick), tawny crazy ants (Baytown), boxelder bugs (Brooklyn Park), rats on docks and boats (Newport Beach), brown-banded cockroaches (Buena Park), European hornets (Westland), carpenter ants in wooded lots (Farmington Hills), roaches in two-flats (Cicero), mice in converted beach cottages (Warwick).
- **Checks:** 535 pages, 0 issues; batch uniqueness 69–76%; responsive 360/768/1280 clean.

## Coming next — Build 49: city pages batch 47 (10 cities)
- Proposed: Longview TX, Cranston RI, Waldorf and Silver Spring MD, Layton UT, Largo, Pine Hills and The Villages FL, Redwood City and Mountain View CA.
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
