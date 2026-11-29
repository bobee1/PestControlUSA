"""Typical U.S. pest control price ranges used on city pages.

Sources (checked Nov 2026):
- HomeGuide, "How much does pest control cost?" (2025): one-time $100–$600, quarterly $100–$300/visit,
  mosquito $80–$150/visit, rodent removal $150–$600, wasp removal $300–$700, wildlife removal $200–$600,
  bed bug heat treatment $2,000–$6,000 for a 2,000 sq ft home.
- HomeAdvisor cost guides (2025): termite treatment $263–$1,032 typical; termite inspection $50–$325 (often free);
  bed bugs $300–$500 per room; ant $200–$300; cockroach $100–$600; flea $200–$400.
- Angi (2025): whole-home fumigation $1,500–$8,000.
- HomeServe (Oct 2025, citing HomeGuide): spider treatment $100–$300.
These are national ranges, not local quotes.
"""

COSTS = {
    "general-pest-control": ("$100–$600 one-time; $100–$300 per quarterly visit", "general pest treatment"),
    "termite-control": ("$260–$1,030 for most treatments; $1,500–$8,000 to fumigate a whole home", "termite treatment"),
    "termite-inspection": ("$50–$325, and often free", "a termite inspection"),
    "bed-bug-treatment": ("$300–$500 per room; $2,000–$6,000 for whole-home heat", "bed bug treatment"),
    "rodent-control": ("$150–$600", "rodent removal and sealing"),
    "mosquito-control": ("$80–$150 per yard treatment", "mosquito treatment"),
    "wasp-bee-removal": ("$300–$700 per nest", "nest removal"),
    "wildlife-removal": ("$200–$600", "wildlife removal"),
    "cockroach-control": ("$100–$600", "cockroach treatment"),
    "ant-control": ("$200–$300", "ant treatment"),
    "spider-control": ("$100–$300", "spider treatment"),
    "flea-tick-control": ("$200–$400", "flea and tick treatment"),
    "commercial-pest-control": ("custom quote, usually a monthly service plan", "commercial service"),
}

COST_SOURCES = ('Typical U.S. ranges from <a href="https://www.homeguide.com/costs/pest-control-prices" rel="nofollow noopener" target="_blank">HomeGuide</a> '
                'and <a href="https://www.homeadvisor.com/cost/environmental-safety/hire-a-termite-control-service/" rel="nofollow noopener" target="_blank">HomeAdvisor</a> (2025). Local quotes vary.')

_LOWER = set("""homes the older newer kitchens kitchen lawns garages garage yards yard attics attic apartments apartment basements basement
crawlspace crawlspaces sunny damp trees palms rentals rental student block shady mulch drains sheds eaves walls wall wooded new raised
historic rowhouses rowhomes triple-deckers restaurants restaurant hillside hotels condos condo fruit citrus landscape irrigated bare open
creeks rock porches decks lofts mid-century postwar pier-and-beam large dense shared sandy high low flat stucco brick wood beach waterfront
tall old areas neighborhoods businesses offices office schools pantries pantry window windows patios pools pool storage closets closet
bedrooms sewers plumbing utility landscaping gardens farms horse stables barns mobile manufactured converted two-flats vacation stored
boats docks rural suburban urban properties property lakefront tidal retention ponds canals marsh salt river lake shoreline parks play
ballfields sports golf grass tile clay red slab slabs foundations foundation multi-family single-family upper ground sidewalks irrigation
vacant newly fields field orchards orchard vineyards vineyard ranch large-lot desert desert-edge foothill foothills coastal bayfront oak oaks
pine pines dairy dairies animal feed warehouses warehouse industrial commercial shopping strip downtown city mountain canyon trails trail
woods woodland woodlands brush quiet busy food grocery hospitals stores store""".split())


def lc(s):
    """Lowercase the first letter only when the first word is a common word, so names keep their capitals."""
    first = s.split(" ", 1)[0]
    return s[0].lower() + s[1:] if first.lower() in _LOWER else s
