# PestHalt — Build Status

**Site:** PestHalt · nationwide pest control referral site · target domain **pesthalt.us** (not yet purchased)
**Repo:** github.com/bobee1/PestControlUSA · **Owner/operator:** Anjam Javed
**Phone (temporary):** (800) 555-0199 → replace with the real toll-free number before launch
**Last updated:** 2026-11-28 (Build 50)

## Previous step — Build 50: quality pass 2 ✅
- 2 hand-written FAQs for the 50 batch 5–9 cities (90 of 459 cities now have 6 FAQs).
- Two facts corrected while writing (Norfolk vector control agency, Las Vegas roof rat history).
- City page median 1,126 words. Uniqueness average 73%, lowest 62%. Audit: 535 pages, 0 issues.

## Next step — Build 51
- 5 new cities: Longview TX, Cranston RI, Waldorf MD, Silver Spring MD, Layton UT.
- Hand-written FAQs for batch 10–13 cities.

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
