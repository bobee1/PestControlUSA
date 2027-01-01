# Pestorix — Record Register (formerly PestHalt)

Every build step is logged here: what was done before, what is being done now, and what comes next.

| # | Date | Step | Status | Details |
|---|------|------|--------|---------|
| 0 | 2026-11-16 | Planning | Done | Nationwide pest control build plan: Semrush market data, state tiers, URL architecture, monetization, rollout |
| 1.1 | 2026-11-26 | Intake & brand | Done | Brand **PestHalt**, domain **pesthalt.us** (backup bughalt.us); own call routing; temporary toll-free (800) 555-0199; legal pages name Anjam Javed; copy uses referral framing because pest control is state-licensed work |
| 1.2 | 2026-11-26 | Keyword research | Done | Semrush US (Nov 2026): primary keyword per page chosen for volume and low KD (see keyword map below) |
| 1.3 | 2026-11-26 | Source verification | Done | EPA (IPM, termites, bed bugs, mosquito), CDC (rodent seal-up / clean-up), NPIC, UF/IFAS, MSU Extension confirmed via search |
| 1.4 | 2026-11-26 | Images | Done | 25 Pexels candidates downloaded and visually checked; 22 converted to WebP (600w/1200w); 3 branded photos removed; 3 SVG illustrations created |
| 1.5 | 2026-11-26 | Generator + design system | Done | `tools/core.py` (layout, CSS, schema, sitemap, headers), `tools/build.py`; palette: forest green + amber; system fonts; inline CSS, 1.6 KB deferred JS |
| 1.6 | 2026-11-26 | Home page | Done | H1 "Pest Control Near You, in All 50 States"; 13 service cards; how it works; areas served; cost factors; warning signs; 8 FAQs; Organization/WebSite/HomeAndConstructionBusiness/WebPage/FAQPage schema |
| 1.7 | 2026-11-26 | Services hub + 13 service pages | Done | Each: quick answer, what's included, signs table, steps, competitor-gap sections, cost factors, DIY vs pro, licensing notes, local note, FAQ, sources, related services, state pills; WebPage+Service+FAQPage+BreadcrumbList schema |
| 1.8 | 2026-11-26 | Locations hub | Done | All 50 states + DC grouped by Census region with common pests; anchors per state (become links in Build 2) |
| 1.9 | 2026-11-26 | Trust & legal pages | Done | About, Contact (form + TCPA consent text), Disclaimer, Editorial policy, Privacy (CCPA/CPRA + state privacy laws, TCPA, COPPA, breach notice), Terms, Accessibility (WCAG 2.1 AA), 404 |
| 1.10 | 2026-11-26 | Contact form backend | Done | `functions/api/lead.js` (Cloudflare Pages Function → Resend), honeypot, validation |
| 1.11 | 2026-11-26 | Audit | Done | `tools/audit.py`: 24 pages, 0 issues; responsive 360/768/1280 OK; no console errors |
| 1.12 | 2026-11-26 | Push | Done | Committed to github.com/bobee1/PestControlUSA (main) |
| 2.1 | 2026-11-26 | City scope + dataset | Done | Owner chose cities 25,000+ first. Built `tools/data/places_25k.csv` (1,855 places: 1,553 incorporated, 300 CDPs, + Washington DC 689,545 added manually) from 2020 Census data (bdurand/us_geo mirror) |
| 2.2 | 2026-11-26 | State content | Done | Unique text for 50 states + DC: intro, local factors, 4–5 problem rows, tips, licensing agency, FAQ; season calendar per state; extra housing paragraph for 11 smaller states |
| 2.3 | 2026-11-26 | State pages | Done | 51 pages at /locations/{state}/ with city tables, WebPage + Service (areaServed State, containsPlace) + FAQPage + BreadcrumbList schema |
| 2.4 | 2026-11-26 | Glossary | Done | /glossary/ with 55 terms, DefinedTermSet schema, auto-links (max 4 per page) from service and state pages |
| 2.5 | 2026-11-26 | Navigation + links | Done | Locations dropdown (51 states), footer glossary, service pills → state pages, home areas → state pages, hub cards → state pages |
| 2.6 | 2026-11-26 | Audit | Done | 76 pages, 0 issues; location uniqueness lowest 62%, avg 73%; responsive + console checks OK |
| 2.7 | 2026-11-26 | Push | Done | Committed to main |
| 3.1 | 2026-11-26 | Batch 1 selection | Done | Owner asked for short, high-quality batches. 10 cities: Houston, San Antonio, Dallas, Austin, Fort Worth, Jacksonville, Miami, Tampa, Orlando, St. Petersburg |
| 3.2 | 2026-11-26 | City research | Done | Semrush city keywords (e.g. pest control Houston 3,600/mo, pest control Austin 2,400 KD 26, rodent control Miami 1,000 KD 18, termite treatment Tampa 720); 2020 ZCTA ZIP codes saved to `tools/data/city_zips_batch1.json` |
| 3.3 | 2026-11-26 | City content | Done | `tools/content/cities_b1.py`: neighborhoods, history, problems, topic section, calendar, tips, FAQs per city |
| 3.4 | 2026-11-26 | City builder + linking | Done | `tools/content/citypages.py`; nearby 25k+ places within 35 mi; state tables link cities; service pages link 3–5 cities each with varied anchors |
| 3.5 | 2026-11-26 | Audit | Done | 86 pages, 0 issues; city uniqueness 88–91%; every city 3+ in-text inbound links |
| 3.6 | 2026-11-26 | Push | Done | Committed to main |
| 4.1 | 2026-11-26 | Batch 2 research | Done | Semrush keywords for 10 cities (40 terms); ZIP codes for all 25k+ places saved to `tools/data/city_zips.json` |
| 4.2 | 2026-11-26 | Batch 2 content | Done | `tools/content/cities_b2.py`: El Paso, Arlington, Corpus Christi, Plano, Hialeah, Fort Lauderdale, Phoenix, Tucson, Mesa, Scottsdale |
| 4.3 | 2026-11-26 | Linking | Done | Service pages link up to 6 city guides each (keyword-matched first); new audit check enforces 3+ in-text inbound links per city |
| 4.4 | 2026-11-26 | Audit | Done | 96 pages, 0 issues; city uniqueness 82–91%; responsive and console checks clean |
| 4.5 | 2026-11-26 | Push | Done | Committed to main |
| 5.1 | 2026-11-26 | Batch 3 research | Done | Semrush keywords for 10 California cities (40 terms); ZIP codes from `tools/data/city_zips.json` (7–102 per city) |
| 5.2 | 2026-11-26 | Batch 3 content | Done | `tools/content/cities_b3.py`: LA, San Diego, San Jose, San Francisco, Fresno, Sacramento, Long Beach, Oakland, Bakersfield, Anaheim |
| 5.3 | 2026-11-26 | Linking upgrade | Done | City pages link the 3 nearest same-state city guides in-text; fixes cities without nearby guides |
| 5.4 | 2026-11-26 | Audit | Done | 106 pages, 0 issues; CA city uniqueness 82–87%; responsive and console checks clean |
| 5.5 | 2026-11-26 | Push | Done | Committed to main |
| 6.1 | 2026-11-26 | Dataset fix | Done | Found consolidated city-counties missing from the census mirror (Nashville, Louisville, Indianapolis, Augusta, Columbus GA, Athens GA, Butte) plus blank populations (Methuen, Watertown, Penn Hills, Mount Lebanon). Added with 2020 Census counts; dataset now 1,866 places; ZIPs added where available |
| 6.2 | 2026-11-26 | Batch 4 research | Done | Semrush keywords for 10 Southeast cities (40 terms) |
| 6.3 | 2026-11-26 | Batch 4 content | Done | `tools/content/cities_b4.py`: Atlanta, Charlotte, Raleigh, Nashville, Memphis, New Orleans, Baton Rouge, Birmingham, Charleston SC, Savannah |
| 6.4 | 2026-11-26 | Linking upgrade | Done | Cross-state nearest-guide fallback for states with fewer than 3 city guides (fixed Birmingham, Charleston) |
| 6.5 | 2026-11-26 | Audit | Done | 116 pages, 0 issues; city uniqueness 80–85%; responsive and console checks clean |
| 6.6 | 2026-11-26 | Push | Done | Committed to main |
| 7.1 | 2026-11-26 | Batch 5 research | Done | Semrush keywords for 10 cities (40 terms); ZIP codes 18–57 per city |
| 7.2 | 2026-11-26 | Batch 5 content | Done | `tools/content/cities_b5.py`: Chicago, Indianapolis, Columbus OH, Kansas City, St. Louis, Louisville, Oklahoma City, Tulsa, Denver, Las Vegas |
| 7.3 | 2026-11-26 | Linking guarantee | Done | `plan_guides()` precomputes city guide links and tops up any city with fewer than 3 in-text inbound links |
| 7.4 | 2026-11-26 | Audit | Done | 126 pages, 0 issues; responsive and console checks clean |
| 7.5 | 2026-11-26 | Push | Done | Committed to main |
| 8.1 | 2026-11-26 | Batch 6 scope | Done | Washington DC replaced with Jersey City (DC state page already serves as the city page) |
| 8.2 | 2026-11-26 | Batch 6 research | Done | Semrush keywords for 10 cities (40 terms); ZIP codes 7–181 per city |
| 8.3 | 2026-11-26 | Batch 6 content | Done | `tools/content/cities_b6.py`: NYC, Philadelphia, Boston, Baltimore, Pittsburgh, Newark, Jersey City, Providence, Virginia Beach, Richmond |
| 8.4 | 2026-11-26 | Link planner fix | Done | Planner uses each page's actual 10-closest nearby list; fixed Dallas inbound count |
| 8.5 | 2026-11-26 | Audit | Done | 136 pages, 0 issues; South Dakota state page 61% uniqueness flagged as watch item |
| 8.6 | 2026-11-26 | Push | Done | Committed to main |
| 9.1 | 2026-11-26 | Batch 7 data check | Done | Dataset names "Boise City" and "Urban Honolulu" (CDP) shown as Boise and Honolulu; ZIPs 8–27 per city |
| 9.2 | 2026-11-26 | Batch 7 research | Done | Semrush keywords for 10 cities (40 terms) |
| 9.3 | 2026-11-26 | Batch 7 content | Done | `tools/content/cities_b7.py`: Seattle, Portland, Spokane, Tacoma, Boise, Salt Lake City, Albuquerque, Colorado Springs, Anchorage, Honolulu |
| 9.4 | 2026-11-26 | Template updates | Done | Display names now used on state pages for every built city; optional `nearby` list fills the nearby-areas paragraph for isolated cities (Anchorage, Spokane); nearby lists now read "A, B and C" |
| 9.5 | 2026-11-26 | Audit | Done | 146 pages, 0 issues; batch uniqueness 82–88%; responsive 360/768/1280 clean |
| 9.6 | 2026-11-26 | Push | Done | Committed to main |
| 10.1 | 2026-11-26 | Batch 8 data check | Done | Dataset name "Saint Paul" shown as St. Paul; ZIPs 11–30 per city |
| 10.2 | 2026-11-26 | Batch 8 research | Done | Semrush keywords for 10 cities (40 terms) |
| 10.3 | 2026-11-26 | Batch 8 content | Done | `tools/content/cities_b8.py`: Detroit, Milwaukee, Minneapolis, St. Paul, Cleveland, Cincinnati, Omaha, Wichita, Madison, Des Moines |
| 10.4 | 2026-11-26 | Audit | Done | 156 pages, 0 issues; batch uniqueness 77–86%; responsive 360/768/1280 clean |
| 10.5 | 2026-11-26 | Push | Done | Committed to main |
| 11.1 | 2026-11-26 | Batch 9 data check | Done | Dataset name "Lexington-Fayette Urban County" shown as Lexington; Norfolk and Chesapeake use independent-city county text; ZIPs 6–15 per city |
| 11.2 | 2026-11-26 | Batch 9 research | Done | Semrush keywords for 10 cities (40 terms) |
| 11.3 | 2026-11-26 | Batch 9 content | Done | `tools/content/cities_b9.py`: Lexington, Knoxville, Chattanooga, Greensboro, Durham, Winston-Salem, Norfolk, Chesapeake, Tallahassee, Cape Coral |
| 11.4 | 2026-11-26 | Template fix | Done | Nearby paragraph reads "also cover the rest of {county}" when no nearby towns exist; nearby lists added for Knoxville, Chattanooga, Tallahassee |
| 11.5 | 2026-11-26 | Audit | Done | 166 pages, 0 issues; batch uniqueness 76–87%; responsive 360/768/1280 clean |
| 11.6 | 2026-11-26 | Push | Done | Committed to main |
| 12.1 | 2026-11-26 | Batch 10 data check | Done | All 10 names match the dataset; ZIPs 3–14 per city |
| 12.2 | 2026-11-26 | Batch 10 research | Done | Semrush keywords for 10 cities (40 terms) |
| 12.3 | 2026-11-26 | Batch 10 content | Done | `tools/content/cities_b10.py`: Laredo, Lubbock, Amarillo, Brownsville, McAllen, Garland, Irving, Grand Prairie, Frisco, McKinney; topics chosen to avoid overlap with earlier Texas pages (no new scorpion topics) |
| 12.4 | 2026-11-26 | Nearby lists | Done | Smaller towns added for Laredo, Lubbock, Amarillo, Brownsville |
| 12.5 | 2026-11-26 | Audit | Done | 176 pages, 0 issues; batch uniqueness 78–84%; responsive 360/768/1280 clean |
| 12.6 | 2026-11-26 | Push | Done | Committed to main |
| 13.1 | 2026-11-26 | Batch 11 data check | Done | All 10 names match the dataset; ZIPs 3–11 per city |
| 13.2 | 2026-11-26 | Batch 11 research | Done | Semrush keywords for 10 cities (40 terms) |
| 13.3 | 2026-11-26 | Batch 11 content | Done | `tools/content/cities_b11.py`: Riverside, San Bernardino, Fontana, Moreno Valley, Santa Ana, Irvine, Chula Vista, Stockton, Modesto, Fremont; topics chosen to avoid overlap with Build 3 California pages |
| 13.4 | 2026-11-26 | Audit | Done | 186 pages, 0 issues; batch uniqueness 80–84%; responsive 360/768/1280 clean |
| 13.5 | 2026-11-26 | Push | Done | Committed to main |
| 14.1 | 2026-11-26 | Batch 12 data check | Done | All 10 names match the dataset; ZIPs 4–13 per city |
| 14.2 | 2026-11-26 | Batch 12 research | Done | Semrush keywords for 10 cities (40 terms) |
| 14.3 | 2026-11-26 | Batch 12 content | Done | `tools/content/cities_b12.py`: Chandler, Gilbert, Glendale AZ, Peoria AZ, Henderson, North Las Vegas, Reno, Aurora, Fort Collins, Lakewood CO; no new scorpion topics |
| 14.4 | 2026-11-26 | Audit | Done | 196 pages, 0 issues; batch uniqueness 76–82%; Nevada state page now 64% (watch); responsive clean |
| 14.5 | 2026-11-26 | Push | Done | Committed to main |
| 15.1 | 2026-11-26 | Batch 13 data check | Done | Dataset name "Port Saint Lucie" shown as Port St. Lucie; ZIPs 2–10 per city |
| 15.2 | 2026-11-26 | Batch 13 research | Done | Semrush keywords for 10 cities (40 terms) |
| 15.3 | 2026-11-26 | Batch 13 content | Done | `tools/content/cities_b13.py`: Port St. Lucie, Pembroke Pines, Hollywood, Miramar, Coral Springs, West Palm Beach, Clearwater, Lakeland, Gainesville, Palm Bay; topics chosen to avoid overlap with the 12 earlier Florida pages |
| 15.4 | 2026-11-26 | Audit | Done | 206 pages, 0 issues; batch uniqueness 77–83%; Florida state page 83%; responsive clean |
| 15.5 | 2026-11-26 | Push | Done | Committed to main |
| 16.1 | 2026-11-26 | State page uniqueness pass | Done | New `tools/content/states_extra.py`: an extra state-specific section for the 13 lowest states (SD, KS, NH, WY, WV, ND, NV, OK, KY, NE, RI, MT, NM); all state pages now 66%+ (were 61–66%) |
| 16.2 | 2026-11-26 | Batch 14 research | Done | Semrush keywords for 10 cities (40 terms); all names match the dataset |
| 16.3 | 2026-11-26 | Batch 14 content | Done | `tools/content/cities_b14.py`: Fort Wayne, Toledo, Akron, Grand Rapids, Lincoln, Sioux Falls, Overland Park, Springfield MO, Rochester MN, Cedar Rapids; South Dakota gets its first city guide |
| 16.4 | 2026-11-26 | Audit | Done | 216 pages, 0 issues; batch uniqueness 74–81%; responsive clean |
| 16.5 | 2026-11-26 | Push | Done | Committed to main |
| 17.1 | 2026-11-26 | Batch 15 data check | Done | Connecticut rows use 2022 planning regions; pages use the historic counties (Hartford, New Haven, Fairfield) for county text and schema |
| 17.2 | 2026-11-26 | Batch 15 research | Done | Semrush keywords for 10 cities (40 terms) |
| 17.3 | 2026-11-26 | Batch 15 content | Done | `tools/content/cities_b15.py`: Buffalo, Rochester NY, Syracuse, Yonkers, Worcester, Springfield MA, Hartford, New Haven, Bridgeport, Allentown |
| 17.4 | 2026-11-26 | Same-name fix | Done | Rochester (MN/NY) and Springfield (MO/MA) produced identical service paragraphs; the paragraph now names the state ("Licensed {State} providers serving…") on every city page |
| 17.5 | 2026-11-26 | Audit | Done | 226 pages, 0 issues; batch uniqueness 68–83% (same-name pairs lowest); responsive clean |
| 17.6 | 2026-11-26 | Push | Done | Committed to main |
| 18.1 | 2026-11-26 | Dataset fix | Done | Removed a duplicate Columbus, GA row (manual Build 6 entry, GEOID 1319007) that duplicated the Census row 1319000; Georgia table now lists Columbus once |
| 18.2 | 2026-11-26 | Batch 16 research | Done | Semrush keywords for 10 cities (40 terms) |
| 18.3 | 2026-11-26 | Batch 16 content | Done | `tools/content/cities_b16.py`: Columbia SC, Greenville SC, Augusta, Columbus GA, Huntsville, Montgomery, Mobile, Jackson MS, Little Rock, Shreveport; base names checked (Fort Benning and Fort Gordon restored in 2025) |
| 18.4 | 2026-11-26 | Audit | Done | 236 pages, 0 issues; batch uniqueness 73–81%; responsive clean |
| 18.5 | 2026-11-26 | Push | Done | Committed to main |
| 19.1 | 2026-11-26 | Batch 17 data check | Done | Arlington VA is a CDP (Arlington County); Alexandria, Newport News and Hampton use independent-city county text |
| 19.2 | 2026-11-26 | Batch 17 research | Done | Semrush keywords for 10 cities (40 terms) |
| 19.3 | 2026-11-26 | Batch 17 content | Done | `tools/content/cities_b17.py`: Alexandria, Arlington VA, Newport News, Hampton, Cary, Fayetteville NC, Wilmington NC, High Point, Clarksville, Murfreesboro |
| 19.4 | 2026-11-26 | Audit | Done | 246 pages, 0 issues; batch uniqueness 68–80% (Arlington VA lowest, shares a name with Arlington TX); responsive clean |
| 19.5 | 2026-11-26 | Push | Done | Committed to main |
| 20.1 | 2026-11-26 | Batch 18 research | Done | Semrush keywords for 10 cities (40 terms); all names match the dataset |
| 20.2 | 2026-11-26 | Batch 18 content | Done | `tools/content/cities_b18.py`: Vancouver WA, Bellevue, Kent, Everett, Renton, Spokane Valley, Salem, Eugene, Gresham, Hillsboro; topics avoid overlap with Seattle, Portland, Spokane and Tacoma |
| 20.3 | 2026-11-26 | Audit | Done | 256 pages, 0 issues; batch uniqueness 70–81%; Oregon state page 68%; responsive clean |
| 20.4 | 2026-11-26 | Push | Done | Committed to main |
| 21.1 | 2026-11-26 | Batch 19 research | Done | Semrush keywords for 10 cities (40 terms); all names match the dataset |
| 21.2 | 2026-11-26 | Batch 19 content | Done | `tools/content/cities_b19.py`: Santa Clarita, Glendale CA, Huntington Beach, Garden Grove, Oxnard, Ontario CA, Rancho Cucamonga, Oceanside, Elk Grove, Santa Rosa; topics avoid the 20 earlier California pages |
| 21.3 | 2026-11-26 | Audit | Done | 266 pages, 0 issues; batch uniqueness 72–81%; California state page 86%; responsive clean |
| 21.4 | 2026-11-26 | Push | Done | Committed to main |
| 22.1 | 2026-11-27 | Batch 20 research | Done | Semrush keywords for 10 cities (40 terms); all names match the dataset |
| 22.2 | 2026-11-27 | Batch 20 content | Done | `tools/content/cities_b20.py`: Pasadena TX, Killeen, Denton, Waco, Round Rock, Carrollton, Midland, Odessa, Abilene, Beaumont; Fort Hood name restored in 2025 |
| 22.3 | 2026-11-27 | Nearby lists | Done | Smaller towns added for Abilene, Waco, Beaumont, Midland |
| 22.4 | 2026-11-27 | Audit | Done | 276 pages, 0 issues; batch uniqueness 73–81%; Texas state page 79%; responsive clean |
| 22.5 | 2026-11-27 | Push | Done | Committed to main |
| 23.1 | 2026-11-27 | Batch 21 data check | Done | Dataset name "Saint George" shown as St. George; Las Cruces county uses Doña Ana wiki override |
| 23.2 | 2026-11-27 | Batch 21 research | Done | Semrush keywords for 10 cities (40 terms) |
| 23.3 | 2026-11-27 | Batch 21 content | Done | `tools/content/cities_b21.py`: Tempe, Surprise, Goodyear, Yuma, Flagstaff, Las Cruces, Provo, Orem, West Valley City, St. George |
| 23.4 | 2026-11-27 | Nearby lists | Done | Smaller towns added for Flagstaff, Las Cruces, St. George, Yuma |
| 23.5 | 2026-11-27 | Audit | Done | 286 pages, 0 issues; batch uniqueness 71–82%; lowest state Wyoming 65%; responsive clean |
| 23.6 | 2026-11-27 | Push | Done | Committed to main |
| 24.1 | 2026-11-27 | Batch 22 research | Done | Semrush keywords for 10 cities (40 terms); all names match the dataset |
| 24.2 | 2026-11-27 | Batch 22 content | Done | `tools/content/cities_b22.py`: Aurora IL, Naperville, Joliet, Elgin, Rockford, Peoria IL, Springfield IL, Evansville, South Bend, Kansas City KS |
| 24.3 | 2026-11-27 | Same-name fix | Done | When two or more built cities share a name (Springfield x3, Aurora, Peoria, Kansas City, Rochester, Arlington, Glendale, Columbus), body text now reads "Springfield, Illinois"; title, H1 and schema keep "Springfield, IL". Same-name pages rose from 63–69% to 68–77% unique |
| 24.4 | 2026-11-27 | Audit | Done | 296 pages, 0 issues; responsive clean |
| 24.5 | 2026-11-27 | Push | Done | Committed to main |
| 25.1 | 2026-11-27 | Batch 23 research | Done | Semrush keywords for 10 cities (40 terms); all names match the dataset |
| 25.2 | 2026-11-27 | Batch 23 content | Done | `tools/content/cities_b23.py`: Lansing, Ann Arbor, Warren, Sterling Heights, Dearborn, Green Bay, Kenosha, Duluth, Davenport, Independence |
| 25.3 | 2026-11-27 | Overlap fix | Done | Grand Rapids dipped to 64% after more bat pages; reworded Ann Arbor and Rockford bat seasons, tips and FAQs (Grand Rapids back to 66%, Rockford 76%, Ann Arbor 78%) |
| 25.4 | 2026-11-27 | Audit | Done | 306 pages, 0 issues; batch uniqueness 67–81%; responsive clean |
| 25.5 | 2026-11-27 | Push | Done | Committed to main |
| 26.1 | 2026-11-27 | Batch 24 research | Done | Semrush keywords for 10 cities (40 terms); Stamford and Waterbury use historic Fairfield and New Haven counties |
| 26.2 | 2026-11-27 | Batch 24 content | Done | `tools/content/cities_b24.py`: Paterson, Elizabeth, Lowell, Cambridge, New Bedford, Brockton, Stamford, Waterbury, Manchester NH, Portland ME; New Hampshire and Maine get their first city guides |
| 26.3 | 2026-11-27 | Audit | Done | One duplicate FAQ answer (Waterbury/Paterson) reworded; 316 pages, 0 issues; batch uniqueness 72–81%; responsive clean |
| 26.4 | 2026-11-27 | Push | Done | Committed to main |
| 27.1 | 2026-11-27 | Batch 25 research | Done | Semrush keywords for 10 cities (40 terms); all names match the dataset |
| 27.2 | 2026-11-27 | Batch 25 content | Done | `tools/content/cities_b25.py`: Fort Myers, Sarasota, Daytona Beach, Melbourne, Pompano Beach, Boca Raton, Deltona, Palm Coast, Kissimmee, Ocala; topics avoid the 22 earlier Florida pages |
| 27.3 | 2026-11-27 | Link planner fix | Done | Top-up step no longer adds a city to a neighbour's "more guides" list when it is already in that neighbour's nearby list (fixed Fort Myers at 2 in-text inbound links) |
| 27.4 | 2026-11-27 | Audit | Done | 326 pages, 0 issues; batch uniqueness 73–83%; Florida state page 81%; responsive clean |
| 27.5 | 2026-11-27 | Push | Done | Committed to main |
| 28.1 | 2026-11-27 | Batch 26 data check | Done | Dataset name "Macon-Bibb County" shown as Macon; Athens row (consolidated government) confirmed |
| 28.2 | 2026-11-27 | Batch 26 research | Done | Semrush keywords for 10 cities (40 terms) |
| 28.3 | 2026-11-27 | Batch 26 content | Done | `tools/content/cities_b26.py`: Athens, Macon, Sandy Springs, Roswell, Johns Creek, North Charleston, Mount Pleasant, Rock Hill, Concord NC, Tuscaloosa |
| 28.4 | 2026-11-27 | Audit | Done | 336 pages, 0 issues; batch uniqueness 70–79%; South Carolina state page 65% (watch); responsive clean |
| 28.5 | 2026-11-27 | Push | Done | Committed to main |
| 29.1 | 2026-11-27 | State page pass 2 | Done | `states_extra.py`: new sections for SC, PA, MO, IA, ME, VT, IN; a third paragraph for WY, KS, SD, WV, NH. Lowest state page now 66% (was 65%) |
| 29.2 | 2026-11-27 | Batch 27 research | Done | Semrush keywords for 10 Texas cities (40 terms); The Woodlands is a CDP |
| 29.3 | 2026-11-27 | Batch 27 content | Done | `tools/content/cities_b27.py`: Sugar Land, The Woodlands, Pearland, League City, Conroe, New Braunfels, San Marcos, College Station, Tyler, Wichita Falls |
| 29.4 | 2026-11-27 | Audit | Done | 346 pages, 0 issues; batch uniqueness 73–82%; responsive clean |
| 29.5 | 2026-11-27 | Push | Done | Committed to main |
| 30.1 | 2026-11-27 | City pages batch 28 | Done | Dayton, Youngstown, Canton, Parma (OH); Erie, Reading, Scranton, Lancaster, Bethlehem, Harrisburg (PA) |
| 30.2 | 2026-11-27 | Keyword research | Done | Semrush US: pest control Dayton 480 (KD 9), Bethlehem PA 260 (KD 9), Canton Ohio 320 (KD 10), Lancaster PA 1,000 (KD 37) |
| 30.3 | 2026-11-27 | QA | Done | 356 pages, 0 issues; batch uniqueness 67–79%; responsive 360/768/1280 clean |
| 30.4 | 2026-11-27 | Scope change | Done | Owner rule: all 50 states incl. AK and HI, plus DC; no US territories. Removed 11 Puerto Rico places from places_25k.csv (1,854 remain); no PR pages had been built |
| 31.1 | 2026-11-27 | City pages batch 29 | Done | Lancaster, Palmdale, Salinas, Hayward, Corona, Sunnyvale, Roseville, Escondido, Pomona, Torrance (CA) |
| 31.2 | 2026-11-27 | Keyword research | Done | Semrush US: rodent control Torrance 590 (KD 6), pest control Palmdale 210 (KD 7), pest control Hayward 260 (KD 7), exterminator Torrance 590 (KD 11), pest control Torrance 880 (KD 13) |
| 31.3 | 2026-11-27 | QA | Done | 366 pages, 0 issues; batch uniqueness 79–83%; Lancaster PA/CA same-name pages both fine; responsive clean |
| 32.1 | 2026-11-27 | Washington, DC page upgrade | Done | Added DC Health rodent program section (311, public vs private property, commercial excluded), ward-by-ward table (8 wards), row house termites, DOEE licensing and resident-agent rule, 2 new pest rows and 2 tips; uniqueness 88%, ~1,580 words |
| 32.2 | 2026-11-27 | City pages batch 30 | Done | Mesquite TX, Olathe KS, Thornton CO, Metairie LA, Fargo ND, Norman OK, Visalia, Fullerton, Pasadena CA |
| 32.3 | 2026-11-27 | Keyword research | Done | Semrush US: pest control Olathe KS 210 (KD 3), pest control Pasadena CA 320 (KD 9), rodent control Pasadena 480 (KD 9), mosquito control Metairie 110 (KD 10), pest control Fullerton 140 (KD 11), pest control DC 590 (KD 27), rodent control DC 260 (KD 21) |
| 32.4 | 2026-11-27 | QA | Done | 375 pages, 0 issues; batch uniqueness 73–83%; responsive clean |
| 33.1 | 2026-11-27 | City pages batch 31 | Done | Paradise, Enterprise, Spring Valley, Sunrise Manor (NV, unincorporated Clark County towns); Columbia MO, Topeka KS, Meridian ID, Lafayette LA, Billings MT, Lewisville TX |
| 33.2 | 2026-11-27 | Keyword research | Done | Semrush US: pest control Paradise NV 70 (KD 4), roach exterminator Las Vegas 140 (KD 9), exterminator Billings MT 90 (KD 15), scorpion control Las Vegas 210 (KD 16), pest control Lewisville 390 (KD 18), pest control Columbia MO 590 (KD 37) |
| 33.3 | 2026-11-27 | QA | Done | 385 pages, 0 issues (one banned phrase fixed); batch uniqueness 74–79%; responsive clean |
| 34.1 | 2026-11-27 | City pages batch 32 | Done | Orange, Victorville, Santa Clara, Simi Valley, Thousand Oaks, Vallejo, Concord, Clovis, Berkeley, Fairfield (CA) |
| 34.2 | 2026-11-27 | Keyword research | Done | Semrush US: pest control Santa Clara 210 (KD 5), pest control Concord CA 210 (KD 7), pest control Vallejo 170 (KD 8), rodent control Thousand Oaks 110 (KD 9), pest control Berkeley 140 (KD 10), termite inspection Orange County 260 (KD 21) |
| 34.3 | 2026-11-27 | QA | Done | 395 pages, 0 issues; batch uniqueness 73–80%; Concord CA/NC both fine; responsive clean |
| 35.1 | 2026-11-27 | City pages batch 33 | Done | Lehigh Acres, Spring Hill, Brandon (FL); Arvada, Westminster (CO); Richardson TX; West Jordan UT; Broken Arrow OK; Antioch, Carlsbad (CA) |
| 35.2 | 2026-11-27 | Keyword research | Done | Semrush US: exterminator West Jordan 70 (KD 6), pest control Arvada 210 (KD 7), termite inspection Carlsbad 110 (KD 7), pest control Carlsbad 390 (KD 13), pest control Broken Arrow 390 (KD 22), pest control Spring Hill FL 480 (KD 26) |
| 35.3 | 2026-11-27 | Generator fix | Done | Census 'Metro of Kearns/Magna' (UT metro townships) now display as Kearns and Magna in nearby lists and the Utah state table |
| 35.4 | 2026-11-27 | QA | Done | 405 pages, 0 issues; batch uniqueness 68–79%; responsive clean |
| 36.1 | 2026-11-27 | City pages batch 34 | Done | Richmond, East Los Angeles, Downey, Murrieta, Costa Mesa, Temecula, Ventura (CA); Pueblo, Greeley (CO); Miami Gardens FL |
| 36.2 | 2026-11-27 | Keyword research | Done | Semrush US: pest control Richmond CA 50 (KD 6), pest control Pueblo 320 (KD 10), pest control Costa Mesa 720 (KD 11), pest control Greeley CO 170 (KD 13), pest control Miami Gardens 170 (KD 15), pest control Temecula 720 (KD 29) |
| 36.3 | 2026-11-27 | QA | Done | 415 pages, 0 issues; batch uniqueness 71–79%; Richmond CA/VA both fine; Ventura shows as 'Ventura' (official name San Buenaventura); responsive clean |
| 37.1 | 2026-11-27 | City pages batch 35 | Done | Santa Maria, West Covina, El Monte, Menifee, Jurupa Valley (CA); South Fulton GA; Sparks NV; Riverview FL; Allen TX; Centennial CO |
| 37.2 | 2026-11-27 | Keyword research | Done | Semrush US: pest control El Monte 30 (KD 6), pest control Jurupa Valley 70 (KD 6), pest control Menifee 320 (KD 7), termite control West Covina 70 (KD 8), exterminator Allen TX 210 (KD 10), pest control Allen TX 320 (KD 12), pest control Riverview FL 590 (KD 22) |
| 37.3 | 2026-11-27 | QA | Done | 425 pages, 0 issues; batch uniqueness 70–81%; responsive clean |
| 38.1 | 2026-11-28 | City pages batch 36 | Done | Rio Rancho NM, Davie FL, Nampa ID, Boulder CO, Columbia MD, Inglewood, Burbank, El Cajon, Rialto, San Mateo (CA) |
| 38.2 | 2026-11-28 | Keyword research | Done | Semrush US: rodent control El Cajon 110 (KD 4), termite control El Cajon 70 (KD 4), pest control Nampa 480 (KD 10), pest control El Cajon 260 (KD 10), pest control San Mateo 210 (KD 11), rodent control San Mateo 260 (KD 14), pest control Columbia MD 170 (KD 15) |
| 38.3 | 2026-11-28 | QA | Done | 435 pages, 0 issues; batch uniqueness 68–83%; Columbia MD/MO/SC all fine; responsive clean |
| 39.1 | 2026-11-28 | City pages batch 37 | Done | Lee's Summit MO, Edinburg TX, Daly City, Vacaville, Chico (CA), Bend OR, Highlands Ranch CO, Quincy MA, Fishers IN, Albany NY |
| 39.2 | 2026-11-28 | Keyword research | Done | Semrush US: pest control Lee's Summit 170 (KD 5), exterminator Highlands Ranch 110 (KD 5), pest control Daly City 50 (KD 7), pest control Quincy MA 110 (KD 12), pest control Highlands Ranch 210 (KD 13), mosquito control Fishers 110 (KD 15), pest control Albany NY 720 (KD 30) |
| 39.3 | 2026-11-28 | Generator fix | Done | Census ' Town' suffix (Braintree Town, Weymouth Town, etc.) stripped from nearby lists and state tables |
| 39.4 | 2026-11-28 | QA | Done | 445 pages, 0 issues; batch uniqueness 70–79%; responsive clean |
| 40.1 | 2026-11-28 | City pages batch 38 | Done | Lynn MA, Norwalk, Hesperia, Vista (CA), Carmel IN, Buckeye AZ, San Angelo TX, Federal Way WA, Longmont CO, Roanoke VA |
| 40.2 | 2026-11-28 | Keyword research | Done | Semrush US: exterminator Hesperia 90 (KD 8), pest control Federal Way 260 (KD 11), pest control Buckeye AZ 170 (KD 11), pest control Longmont 480 (KD 18), pest control San Angelo 320 (KD 26), pest control Roanoke 320 (KD 29) |
| 40.3 | 2026-11-28 | QA | Done | 455 pages, 0 issues; batch uniqueness 70–80%; responsive clean |
| 41.1 | 2026-11-28 | City pages batch 39 | Done | Beaverton OR, Portsmouth and Suffolk VA, Fayetteville AR, Yakima WA, Sunrise FL, Edmond OK, Lawrence KS, Sandy UT, Asheville NC |
| 41.2 | 2026-11-28 | Keyword research | Done | Semrush US (trimmed list, 220 units): pest control Sandy Utah 70 (KD 5), pest control Beaverton 320 (KD 6), exterminator Suffolk VA 170 (KD 7), pest control Fayetteville AR 320 (KD 10), pest control Portsmouth VA 140 (KD 16), pest control Asheville 720 (KD 35) |
| 41.3 | 2026-11-28 | QA | Done | 465 pages, 0 issues; batch uniqueness 72–80%; Fayetteville AR/NC both fine; responsive clean |
| 42.1 | 2026-11-28 | City pages batch 40 | Done | Arden-Arcade, Tracy, San Marcos, Compton, Redding (CA), Livonia MI, Plantation FL, Atascocita TX, Toms River NJ, Fall River MA |
| 42.2 | 2026-11-28 | Keyword research | Done | Semrush US (200 units): pest control Fall River 90 (KD 10), pest control Tracy 210 (KD 13), pest control Livonia 320 (KD 13), exterminator San Marcos CA 320 (KD 15), pest control San Marcos CA 390 (KD 16), pest control Toms River 320 (KD 30) |
| 42.3 | 2026-11-28 | QA | Done | 475 pages, 0 issues; batch uniqueness 69–79%; San Marcos CA/TX both fine; responsive clean |
| 43.1 | 2026-11-28 | City pages batch 41 | Done | Carson, Mission Viejo, South Gate, Santa Monica (CA), O'Fallon MO, Hoover AL, Bellingham and Kirkland WA, Norwalk CT, Nashua NH |
| 43.2 | 2026-11-28 | Keyword research | Done | Semrush US (180 units): pest control Carson CA 90 (KD 10), pest control Mission Viejo 590 (KD 12), pest control Nashua NH 260 (KD 13), pest control Kirkland 110 (KD 14), pest control Norwalk CT 320 (KD 20), exterminator Santa Monica 720 (KD 21), pest control Santa Monica 880 (KD 25) |
| 43.3 | 2026-11-28 | Generator fix | Done | Census 'Saint' names (Saint Peters, Saint Charles, Saint Louis County) now display as 'St.' in nearby lists, state tables and county cells |
| 43.4 | 2026-11-28 | QA | Done | 485 pages, 0 issues; batch uniqueness 67–81%; Norwalk CT/CA both fine; responsive clean |
| 44.1 | 2026-11-28 | City pages batch 42 | Done | Chino, Indio, Hemet, Merced (CA), Alafaya FL, Lawton OK, Avondale AZ, Germantown MD, Trenton NJ, Fort Smith AR |
| 44.2 | 2026-11-28 | Keyword research | Done | Semrush US (200 units): pest control Germantown MD 390 (KD 6), pest control Hemet 170 (KD 7), pest control Fort Smith 170 (KD 12), pest control Chino 90 (KD 14), pest control Trenton NJ 210 (KD 18), pest control Indio 320 (KD 23), pest control Lawton OK 320 (KD 31) |
| 44.3 | 2026-11-28 | QA | Done | 495 pages, 0 issues; batch uniqueness 69–80%; responsive clean |
| 45.1 | 2026-11-28 | City pages batch 43 | Done | Westminster, San Leandro, Santa Barbara (CA), Clifton NJ, Waukegan and Champaign IL, Bloomington MN, Greenville NC, Newton MA, Santa Fe NM |
| 45.2 | 2026-11-28 | Keyword research | Done | Semrush US (220 units): pest control Westminster CA 50 (KD 5), pest control Clifton NJ 170 (KD 7), pest control Bloomington MN 70 (KD 10), pest control Greenville NC 590 (KD 13), pest control Newton MA 170 (KD 17), pest control Santa Fe 590 (KD 27) |
| 45.3 | 2026-11-28 | QA | Done | 505 pages, 0 issues; batch uniqueness 67–80%; Westminster CA/CO and Greenville NC/SC fine; responsive clean |
| 46.1 | 2026-11-28 | City pages batch 44 | Done | Lawrence MA, Springdale AR, Troy MI, Citrus Heights, Manteca, Whittier (CA), Ogden UT, Deerfield Beach FL, Temple TX, Danbury CT |
| 46.2 | 2026-11-28 | Keyword research | Done | Semrush US (210 units): pest control Citrus Heights 170 (KD 2), pest control Lawrence MA 140 (KD 8), pest control Whittier 170 (KD 8), pest control Ogden Utah 260 (KD 14), pest control Ogden 590 (KD 23), pest control Temple TX 390 (KD 23) |
| 46.3 | 2026-11-28 | QA | Done | 515 pages, 0 issues; batch uniqueness 65–78%; Lawrence MA/KS both fine; responsive clean |
| 47.1 | 2026-11-28 | City pages batch 45 | Done | Town 'n' Country FL, Mission and Bryan TX, Hawthorne, Livermore, Lake Forest, San Ramon (CA), Medford OR, Sioux City IA, Franklin TN |
| 47.2 | 2026-11-28 | Keyword research | Done | Semrush US (180 units): pest control San Ramon 140 (KD 7), pest control Livermore 210 (KD 10), pest control Franklin TN 260 (KD 10), pest control Lake Forest CA 70 (KD 12), pest control Sioux City 210 (KD 17), pest control Medford Oregon 590 (KD 22) |
| 47.3 | 2026-11-28 | QA | Done | 525 pages, 0 issues; batch uniqueness 67–76%; responsive clean |
| 48.1 | 2026-11-28 | City pages batch 46 | Done | Auburn and Kennewick WA, Baytown TX, Brooklyn Park MN, Newport Beach and Buena Park CA, Westland and Farmington Hills MI, Cicero IL, Warwick RI |
| 48.2 | 2026-11-28 | Keyword research | Done | Semrush US (180 units): pest control Auburn WA 110 (KD 8), pest control Buena Park 140 (KD 9), pest control Farmington Hills 210 (KD 9), exterminator Kennewick 320 (KD 12), pest control Newport Beach 390 (KD 13), pest control Baytown 320 (KD 17), pest control Kennewick 480 (KD 21) |
| 48.3 | 2026-11-28 | QA | Done | 535 pages, 0 issues; batch uniqueness 69–76%; responsive clean |
| 49.1 | Done | Quality pass 1: cost section | Live | "What pest control costs in {city}" table on all 459 city pages, rows follow each city's problem services, national ranges from HomeGuide/HomeAdvisor 2025 (content/costs.py), license-check line linking the state guide |
| 49.2 | Done | Quality pass 1: FAQs | Live | 2 new hand-written FAQs for the 40 cities from batches 1–4 (content/faqs2_a.py); those pages now have 6 FAQs |
| 49.3 | Done | Quality pass 1: fact-check | Live | Sampled ~45 dated claims, 15 legal claims and 30 named agencies; checked Phoenix roof rats 2001, CT lanternfly 2020, Thomas Fire rebuild; no errors found |
| 50 | Done | Quality pass 2: FAQs | Live | 2 new hand-written FAQs for the 50 cities from batches 5–9 (content/faqs2_b.py); 90 cities now have 6 FAQs. Fact fixes while writing: Norfolk mosquito control credited to the Norfolk Department of Public Health's Vector Control Division; Las Vegas roof rats dated to 1990 per Southern Nevada Health District. Checked: Baltimore City in Maryland lanternfly quarantine |
| 51.1 | Done | City pages batch 47 | Live | Longview TX, Cranston RI, Waldorf MD, Silver Spring MD, Layton UT (content/cities_b47.py), each with 5 FAQs; verified Montgomery County DHCA code enforcement and Mosquito Abatement District-Davis |
| 51.2 | Done | Quality pass 3: FAQs | Live | 2 hand-written FAQs for the 40 cities from batches 10–13 (content/faqs2_c.py); 135 of 464 cities now have 6 FAQs |
| 52.1 | Done | City pages batch 48 | Live | Largo, Pine Hills and The Villages FL; Redwood City and Mountain View CA (content/cities_b48.py), each with 5 FAQs |
| 52.2 | Done | Quality pass 4: FAQs | Live | 2 hand-written FAQs for the 40 cities from batches 14–17 (content/faqs2_d.py); 7 repeated carpenter-bee answers caught by the duplicate check and rewritten per city (incl. NC lanternfly first found in Kernersville, June 2022); 180 of 469 cities now have 6 FAQs |
| 53.1 | Done | City pages batch 49 | Live | Folsom CA, Lake Charles LA, Gastonia NC, New Rochelle NY, Alhambra CA (content/cities_b49.py), each with 5 FAQs; Lake Charles uses the 1967 Calcasieu River Formosan colony study and Hurricanes Laura/Delta |
| 53.2 | Done | Quality pass 5: FAQs | Live | 2 hand-written FAQs for the 40 cities from batches 18–21 (content/faqs2_e.py); 220 of 474 cities now have 6 FAQs |
| 53.3 | Done | FAQ near-duplicate sweep | Live | New tools/neardup.py (4-word shingles, >70% overlap) found 50 near-identical answers across all 420 extra FAQs; all rewritten with city-specific topics; 0 remain |
| 54.1 | Done | City pages batch 50 | Live | Warner Robins GA, Miami Beach FL, Lehi UT, Flint MI, Homestead FL (content/cities_b50.py), each with 5 FAQs; Miami Beach iguana contractors and Flint rodent/demolition program from city sources |
| 54.2 | Done | Quality pass 6: FAQs | Live | 2 hand-written FAQs for the 40 cities from batches 22–25 (content/faqs2_f.py); neardup.py caught 20 look-alike answers before publish, all rewritten; 260 of 479 cities now have 6 FAQs |
| 55.1 | Done | City pages batch 51 | Live | Rancho Cordova CA, Frederick MD, Boynton Beach FL, Somerville MA, North Port FL (content/cities_b51.py), each with 5 FAQs; Somerville rodent program and North Port gopher tortoise rules from city sources |
| 55.2 | Done | Quality pass 7: FAQs | Live | 2 hand-written FAQs for the 40 cities from batches 26–29 (content/faqs2_g.py); 12 look-alike answers caught by neardup.py and rewritten; 300 of 484 cities now have 6 FAQs |
| 56.1 | Done | City pages batch 52 | Live | Lakewood CA, South Jordan UT, Pharr TX, Plymouth MN, Perris CA (content/cities_b52.py), each with 5 FAQs; Lakewood text reworked after it pulled Alhambra to 59.7% uniqueness (now 62%) |
| 56.2 | Done | Quality pass 8: FAQs | Live | 2 hand-written FAQs for the 39 cities from batches 30–33 (content/faqs2_h.py); 24 look-alike answers caught by neardup.py and rewritten; 339 of 489 cities now have 6 FAQs |
| 57.1 | Done | City pages batch 53 | Live | Lynchburg VA, Jonesboro AR, Tustin CA, Upland CA, Napa CA (content/cities_b53.py), each with 5 FAQs; Upland HLB citrus rule and Jonesboro rice-field mosquito context from official sources |
| 57.2 | Done | Quality pass 9: FAQs | Live | 2 hand-written FAQs for the 40 cities from batches 34–37 (content/faqs2_i.py); 16 look-alike answers caught by neardup.py and rewritten; 379 of 494 cities now have 6 FAQs |
| 58.1 | Done | City pages batch 54 | Done | Georgetown TX, Bloomington IN, Auburn AL, Bloomington IL, Kendall FL (unincorporated Miami-Dade CDP; hoods use landmarks and corridors, no separate CDPs) |
| 58.2 | Done | Quality pass 10 | Done | faqs2_j.py: 2 hand-written FAQs for the 40 batch 38–41 cities; 1 near-duplicate rewritten (Nashua). 419 cities now have 6 FAQs |
| 58.3 | Done | Low-uniqueness top-up | Done | content/extras.py + `extra` sections in city_page(): Alhambra (citrus psyllid/HLB) 61→66%, Springfield IL (harvest, Lake Springfield) 62→65%, Nashua (mill buildings, Tree Streets) 62→71% |
| 59.1 | Done | City pages batch 55 | Done | Pasco WA, Milpitas CA, Carmichael CA (unincorporated CDP), Chino Hills CA, Flower Mound TX |
| 59.2 | Done | Quality pass 11 | Done | faqs2_k.py: 2 hand-written FAQs for the 40 batch 42–45 cities; thin first-draft answers rewritten before publishing; 0 near-duplicates. 459 cities now have 6 FAQs |
| 59.3 | Done | Low-uniqueness top-up | Done | extras.py: South Jordan (gophers, skunks, former Kennecott land) 62→67%, Grand Rapids (Grand River hatches, downtown rats) 62→67%, Rancho Cordova (Mather vernal pools, wildlife) 63→67% |
| 60.1 | Done | City pages batch 56 | Done | Pleasanton CA, Cedar Park TX, Bellflower CA, Loveland CO, Racine WI |
| 60.2 | Done | Quality pass 12 (final) | Done | faqs2_l.py: 2 hand-written FAQs for the 10 batch-46 cities. All 509 city pages now have extra FAQs. Fixed outdated "Southeast Mosquito Abatement District" (renamed Greater Los Angeles County Vector Control District in 1994) on Norwalk and South Gate |
| 60.3 | Done | Low-uniqueness top-up | Done | extras.py: Lansing (rivers) 63→67%, Aurora CO (prairie dogs, plague fleas) 63→67%, Springfield MO (student rentals) 63→66% |
| 61.1 | Done | City pages batch 57 | Done | Hammond IN, Woodbury MN, Alameda CA, Wyoming MI, Rapid City SD |
| 61.2 | Done | Low-uniqueness top-up | Done | extras.py: Lehi (foothill wildlife) 63.5→67%, Boynton Beach (hurricane damage and pests) 64→68%, Sioux Falls (emerald ash borer, confirmed 2018) 64→69% |
| 62.1 | Done | City pages batch 58 (first 10-city batch) | Done | Schaumburg IL, Castle Rock CO, Evanston IL, Doral FL, Cheektowaga NY (CDP), Arlington Heights IL, Rochester Hills MI, Southfield MI, Pittsburg CA, Redmond WA. Word counts 1,449–1,541 vs site median 1,473 |
| 62.2 | Done | Low-uniqueness top-up | Done | states_extra.py: new paragraphs for Wyoming (irrigated valleys, West Nile, Frontier Days) 63→67% and Oklahoma (scorpions, tarantulas, licensing) 64→67%; extras.py: Sparks NV (rail town, Victorian Square) 64→69% |
| 63.1 | Done | City pages batch 59 (10 cities) | Done | Missoula MT, Apple Valley CA, Mansfield TX, Pawtucket RI, Iowa City IA, Missouri City TX, Broomfield CO (consolidated city-county), Appleton WI, Bismarck ND, Lauderhill FL. Word counts 1,443–1,542 vs median 1,474 |
| 63.2 | Done | Low-uniqueness top-up | Done | extras.py: Brockton (old shoe factories) 64→69%, Carrollton (Elm Fork, 2012 West Nile outbreak) 64→66%, Lakewood CO (Japanese beetles) 64→67% |
| 64.1 | Done | City pages batch 60 (10 cities) | Done | Bolingbrook IL, Ellicott City MD (unincorporated), Bowling Green KY, Jacksonville NC, New Britain CT, Kalamazoo MI, Redlands CA, Dale City VA (CDP), Glen Burnie MD (CDP), Gulfport MS. Word counts 1,442–1,542 vs median 1,475 |
| 64.2 | Done | Low-uniqueness top-up | Done | extras.py: Sioux City (meatpacking, riverfront rats) 63→68%, Minneapolis (skyway commercial pest control) 65→69%, Manchester NH (EEE, Lake Massabesic) 65→69% |
| 65.1 | Done | City pages batch 61 (10 cities) | 2026-11-29 | Mount Vernon NY, Lakeville MN, Turlock CA, Rocklin CA, Framingham MA, Wesley Chapel FL, Noblesville IN, Tamarac FL, Centreville VA, Harlingen TX; 1,492–1,576 words; 630 pages, 0 audit issues |
| 65.2 | Done | Uniqueness top-up | 2026-11-29 | Still River basements (Danbury 68.2%), Ped Mall restaurants (Iowa City 68.1%), brown recluses (Springfield MO 67.0%) |
| 65.3 | Done | Semrush catch-up (800 units, 21 pages) | 2026-11-29 | Semrush US: pest control Longview TX 260 (KD 43), pest control Cranston 170 (KD 13), exterminator Waldorf 210 (KD 9), pest control Silver Spring MD 170 (KD 10), pest control Layton 90 (KD 7), pest control Largo 480 (KD 22), Pine Hills FL no data, pest control The Villages 110 (KD 11), pest control Redwood City 170 (KD 19), pest control Mountain View 110 (KD 14), pest control Folsom 480 (KD 27), exterminator Lake Charles 390 (KD 44), pest control Lake Charles 320 (KD 50), pest control Gastonia NC 320 (KD 18), pest control New Rochelle 140 (KD 8), exterminator Alhambra 50 (KD 7), pest control Warner Robins GA 320 (KD 19), pest control Miami Beach 140 (KD 20), pest control Lehi 480 (KD 19), pest control Flint 260 (KD 12), pest control Homestead 170 (KD 20), pest control Rancho Cordova 260 (KD 14). Units ran out; 74 pages still on standard keywords (Frederick MD onward) |
| 65.4 | 2026-11-30 | Semrush catch-up, remaining 74 pages (2,710 units) | Done | All 95 pages built without Semrush data now checked. Strongest targets: pest control Cedar Park 590 (KD 32), pest control Appleton 590 (KD 39), pest control Georgetown TX 590 (KD 31), pest control Bowling Green KY 590 (KD 32), pest control Jacksonville NC 480 (KD 20), pest control Iowa City 480 (KD 50), pest control Kalamazoo 480 (KD 42), exterminator Pharr 390 (KD 17), pest control Boynton Beach 390 (KD 16), pest control Wesley Chapel 320 (KD 1), pest control Ellicott City 320 (KD 8), pest control Arlington Heights 320 (KD 14), pest control Rapid City 320 (KD 18), pest control Castle Rock 320 (KD 23), pest control Frederick MD 320 (KD 22), pest control North Port FL 320 (KD 31), pest control Lynchburg VA 320 (KD 29). Full state name wins for Bloomington Indiana 170 and Hammond Indiana 170 (pages now say "Hammond, Indiana"). Dale City VA has no volume; Woodbridge VA (260) added as secondary. Very low volume (under 50): Bellflower, Wyoming MI, Doral, Cheektowaga, Lauderhill, Mount Vernon NY, Alameda, Bolingbrook. 47,290 units left |
| 65.5 | 2026-11-30 | On-page keyword pass | Done | Intro and meta description now use "exterminator [City]" where it out-searches "pest control" (Pharr, Lake Charles, Bismarck, Waldorf, Lakeville MN, Pasco, Centreville); Dale City intro and meta now mention Woodbridge, VA. New optional `meta` field in city data |
| 66.1 | Done | City pages batch 62 (10 cities) | 2026-12-01 | Poinciana FL, Marysville WA, St. Joseph MO, Lake Elsinore CA, Camden NJ, Johnson City TN, Rogers AR, Blaine MN, Wilmington DE, Dothan AL; 1,470–1,559 words; 640 pages, 0 audit issues |
| 66.2 | Done | Keyword research | 2026-12-01 | Semrush US (390 units): pest control Wilmington DE 720 (KD 22), exterminator Wilmington DE 590 (KD 33), pest control Dothan AL 480 (KD 12), pest control Johnson City TN 390 (KD 22), exterminator Johnson City 320 (KD 17), pest control Rogers AR 210 (KD 13), pest control St Joseph MO 210 (KD 9), pest control Lake Elsinore 210 (KD 14), pest control Poinciana 110 (KD 10), pest control Marysville WA 90 (KD 10), pest control Camden NJ 90 (KD 13), pest control Blaine MN 40 (KD 9) |
| 66.3 | Done | Uniqueness top-up | 2026-12-01 | Fall Creek ticks (Fishers 65.7%), attic wildlife (Yonkers 67.5%), Knightsville and Garden City restaurants (Cranston 65.3%) |
| 66.4 | Done | Service keyword research | 2026-12-10 | Semrush US bulk check of 100 service keywords (browser). Data in research/service-keywords-2026-12.csv. Top new-page candidates: mole removal 22.2K, mouse exterminator 18.1K, rat exterminator 14.8K, bed bug heat treatment 12.1K, bat removal 6.6K, squirrel removal 6.6K, termite tenting/fumigation 6.0K, bee removal 5.4K, bird control 5.4K |
| 66.5 | Done | US places 5,000+ dataset | 2026-12-10 | 6,838 places (4,913 incorporated, 1,925 CDPs) + 1,285 towns/townships across 50 states + DC. Sources: 2020 Census P1 (data.census.gov) vs Census Vintage 2024 estimates (sub-est2024). research/us_places_5k.csv, research/us_towns_townships_5k.csv, research/US_Cities_5000plus_Census_2020_vs_2024.xlsx, build script research/build_places_5k.py. Note: the us_geo mirror population column is not the official 2020 count |
| 66.6 | 2026-12-13 | Rebrand | Done | PestHalt / pesthalt.us renamed to **Pestorix / pestorix.us** (domain bought on Spaceship). Brand, domain, logo wordmark, titles, schema, sitemap, robots, manifest and lead email template updated; 640 pages rebuilt, 0 audit issues |
| 66.7 | 2026-12-13 | Launch | Done | Deployed on Cloudflare Pages (project pestorix); pestorix.us live. pestorix.pages.dev and preview URLs send X-Robots-Tag: noindex, nofollow (verified live); pestorix.us stays index,follow with self-canonicals |
| 66.8 | 2026-12-14 | Google Analytics 4 | Done | GA4 G-C42XHEZG4V on all 640 pages (loads only on pestorix.us, not pages.dev); phone_call_click event on every tel: link; CSP opened for googletagmanager.com and google-analytics.com. GSC (639 pages discovered) and Bing Webmaster set up by owner |
| 66.9 | 2026-12-31 | Uniqueness top-up | Done | New sections with cited sources: Bloomington IL rentals, bed bugs and roaches (68.3%; city rental program, EPA, IWU), Folsom ticks and mosquitoes along Folsom Lake and the American River (67.8%; CDPH, Sac-Yolo MVCD), Elk Grove gophers and ground squirrels (70.2%; UC IPM). 640 pages, 0 audit issues |
| 66.10 | 2026-12-31 | Service sub-pages | Done | /services/rodent-control/mouse-exterminator/ (mouse exterminator 18.1K/mo, KD 31) and /services/rodent-control/rat-exterminator/ (14.8K/mo, KD 33); ~1,950 words each with cited sources (UC IPM, CDC, EPA); parent page lists them; render_service supports parent services; sitemap updated |
| 66.11 | 2026-12-31 | Population fix | Done | data/places_25k.csv rebuilt from official 2020 Census counts (P1, data.census.gov) plus Vintage 2024 estimates; city pages now say "X residents in the 2020 Census (the Census Bureau estimated about Y in July 2024)"; unverified housing-unit counts removed. Scope corrected: 34 unbuilt places under 25,000 dropped, 21 added (incl. San Tan Valley AZ, Brentwood NY, Houma LA). 1,841 cities in scope, 564 built |
| 66.12 | 2026-12-31 | ZIP fix | Done | Centreville VA ZIPs 20120, 20121, 20122 added |
| 67 | Done | City pages batch 63, one page at a time | 2027-01-01 | Pages 10/10 done: San Tan Valley AZ (town since Sept 17, 2025; 1,700 words; 80.7% unique; ZIPs 85140, 85143, 85144), Dublin CA (1,639 words; 81.4% unique; ZIP 94568), Baldwin Park CA (1,699 words; 78.9% unique; ZIP 91706; dengue/Aedes angle), Bayonne NJ (1,627 words; 78.9% unique; ZIP 07002; rats/multi-family angle), Redondo Beach CA (1,675 words; 79.6% unique; ZIPs 90277, 90278; drywood termite angle), Waukesha WI (1,674 words; 79.6% unique; ZIPs 53186, 53188, 53189; ticks/Lyme angle), Casas Adobes AZ (1,675 words; 79.9% unique; ZIPs 85704, 85741, 85742; pack rats/kissing bugs angle), Lafayette IN (1,634 words; 68.8% unique; ZIPs 47901, 47904, 47905, 47909; termites/historic homes angle, Purdue Extension + OISC links), Camarillo CA (1,652 words; 78.2% unique; ZIPs 93010-93012; roof rats/gophers angle, Ventura County Aedes FAQ), Passaic NJ (1,658 words; 77.5% unique; ZIP 07055; bed bugs/dense housing angle; 2 FAQ answers reworded after audit flagged Bayonne duplicates). Fix: census-designated places now say "every part of the community" instead of "city" (34 pages; Honolulu kept as city). Fix: single-ZIP wording ("ZIP code 94568", not "1 ZIP codes") on 33 pages. |
| 68 | Next | City pages batch 64, one page at a time | | Decatur IL, Saint Charles MO, Maple Grove MN, Union City CA, Walnut Creek CA, Yuba City CA, North Richland Hills TX, Eastvale CA, Gaithersburg MD, Albany GA; plus extra sections for Fort Collins CO, Auburn AL, New Rochelle NY (and Lafayette IN) |
| 10+ | Later | Remaining city batches | Planned | Until all 1,866 places are live |
| 4+ | Later | Blog | Planned | Per Blog Post Criteria doc |

## Keyword map (Semrush US, Nov 2026)

| Page | Primary keyword | Volume | KD | Secondary |
|------|-----------------|--------|----|-----------|
| / | pest control near me | 201,000 | 52 | pest control (673K, KD 10), exterminator near me |
| /services/general-pest-control/ | general pest control | 1,600 | 36 | quarterly pest control (KD 7), pest inspection (KD 22) |
| /services/termite-control/ | termite control | 49,500 | 22 | termite exterminator (KD 19), termite treatment |
| /services/termite-inspection/ | termite inspection | 33,100 | 35 | signs of termites (KD 26), WDI report |
| /services/rodent-control/ | rodent control | 60,500 | 34 | mouse exterminator (KD 22), rat control |
| /services/bed-bug-treatment/ | bed bug exterminator | 27,100 | 53 | bed bug heat treatment (KD 15) |
| /services/cockroach-control/ | roach exterminator | 8,100 | 37 | cockroach control |
| /services/ant-control/ | ant exterminator | 14,800 | 43 | carpenter ant treatment (KD 21), fire ant control (KD 29) |
| /services/mosquito-control/ | mosquito control service | 4,400 | 46 | mosquito yard treatment (KD 33) |
| /services/wasp-bee-removal/ | wasp nest removal | 18,100 | 39 | wasp removal, bee removal, hornet nest removal |
| /services/spider-control/ | spider exterminator | 9,900 | 25 | spider control |
| /services/flea-tick-control/ | flea exterminator | 6,600 | 35 | flea and tick yard treatment (KD 17) |
| /services/wildlife-removal/ | wildlife removal | 8,100 | 48 | raccoon removal (KD 18), squirrel removal (KD 23), bat removal (KD 26) |
| /services/commercial-pest-control/ | commercial pest control | 18,100 | 28 | restaurant pest control (KD 7) |

## Image register (Pexels, converted to WebP)

| File | Pexels ID | Used on |
|------|-----------|---------|
| home-hero | 3958958 | Home hero |
| indoor-treatment | 4176550 | Services hub hero |
| general-pest-control | 4176549 | General pest control |
| termite-control | 18087296 | Termite control |
| termite-inspection / home-exterior-2 | 164558 / 3935333 | Termite inspection |
| rodent-control | 69221 | Rodent control |
| cockroach-control / german-cockroach | 19294665 / 27033323 | Cockroach control |
| ant-control / ants-aphids | 36498272 / 32681811 | Ant control |
| mosquito-control / mosquito-bite | 37020717 / 12972048 | Mosquito control |
| wasp-bee-removal / yellow-jacket | 38680283 / 34430734 | Wasp & bee removal |
| spider-control / spider-web | 34154708 / 42246 | Spider control |
| commercial-pest-control / housefly | 32055757 / 14512575 | Commercial pest control |
| about | 106399 | About |
| contact | 209296 | Contact |
| locations-hub | 1396132 | Locations hub |
| Removed (branding visible) | 19789837, 19789841, 16851694 | Not used |
