# PestHalt — Build Status

**Site:** PestHalt · nationwide pest control referral site · target domain **pesthalt.us** (not yet purchased)
**Repo:** github.com/bobee1/PestControlUSA · **Owner/operator:** Anjam Javed
**Phone (temporary):** (800) 555-0199 → replace with the real toll-free number before launch
**Last updated:** 2026-11-26 (Build 47)

## Previous step — Build 46: city pages batch 44 ✅
- Lawrence MA, Springdale AR, Troy MI, Citrus Heights, Manteca, Whittier (CA), Ogden UT, Deerfield Beach FL, Temple TX, Danbury CT.

## Current step — Build 47: city pages batch 45 ✅ complete
- **Cities live:** Town 'n' Country FL, Mission and Bryan TX, Hawthorne, Livermore, Lake Forest, San Ramon (CA), Medford OR, Sioux City IA, Franklin TN.
- **Keyword highlights (Semrush US):** pest control San Ramon 140 (KD 7); pest control Livermore 210 (KD 10); pest control Franklin TN 260 (KD 10); pest control Lake Forest CA 70 (KD 12); pest control Sioux City 210 (KD 17); pest control Medford Oregon 590 (KD 22). About 980 Semrush units left.
- **City-specific topics:** Florida carpenter ants (Town 'n' Country), roof rats in citrus (Mission), pests under pier-and-beam homes (Bryan), termite fumigation in apartment buildings (Hawthorne), barn owls for rodent control (Livermore), woodrats near Whiting Ranch (Lake Forest), pests in newer Dougherty Valley homes (San Ramon), Bear Creek and irrigation mosquitoes (Medford), Loess Hills ticks (Sioux City), termite inspections for historic homes (Franklin).
- **Checks:** 525 pages, 0 issues; batch uniqueness 67–76%; responsive 360/768/1280 clean.

## Coming next — Build 48: city pages batch 46 (10 cities)
- Proposed: Auburn and Kennewick WA, Baytown TX, Brooklyn Park MN, Newport Beach and Buena Park CA, Westland and Farmington Hills MI, Cicero IL, Warwick RI.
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
