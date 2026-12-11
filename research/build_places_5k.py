"""Build the list of US cities, towns and CDPs with 5,000+ people, comparing Census sources.

Sources:
  A. 2020 Census count (decennial, table P1 total population, PL 94-171) for every place, from
     data.census.gov (src/census2020_place_counts.csv). County names and coordinates come from the
     bdurand/us_geo mirror of Census geography files (its population column is not the 2020 count
     and is not used).
  B. Census Vintage 2024 population estimates (sub-est2024.csv from www2.census.gov):
     April 1, 2020 estimates base and July 1, 2024 estimate (src/census_places_towns_2024.csv).
Rule: a place is listed if any source shows 5,000+. CDPs have no Vintage 2024 estimate (the
Census Bureau does not estimate CDPs between censuses), so they qualify on the 2020 count only.
"""
import csv, re, collections

STN = {'AL':'Alabama','AK':'Alaska','AZ':'Arizona','AR':'Arkansas','CA':'California','CO':'Colorado','CT':'Connecticut','DE':'Delaware','DC':'District of Columbia','FL':'Florida','GA':'Georgia','HI':'Hawaii','ID':'Idaho','IL':'Illinois','IN':'Indiana','IA':'Iowa','KS':'Kansas','KY':'Kentucky','LA':'Louisiana','ME':'Maine','MD':'Maryland','MA':'Massachusetts','MI':'Michigan','MN':'Minnesota','MS':'Mississippi','MO':'Missouri','MT':'Montana','NE':'Nebraska','NV':'Nevada','NH':'New Hampshire','NJ':'New Jersey','NM':'New Mexico','NY':'New York','NC':'North Carolina','ND':'North Dakota','OH':'Ohio','OK':'Oklahoma','OR':'Oregon','PA':'Pennsylvania','RI':'Rhode Island','SC':'South Carolina','SD':'South Dakota','TN':'Tennessee','TX':'Texas','UT':'Utah','VT':'Vermont','VA':'Virginia','WA':'Washington','WV':'West Virginia','WI':'Wisconsin','WY':'Wyoming'}

G = {r['GEOID']: r for r in csv.DictReader(open('src/places.csv'))}
C = {r['GEOID']: r for r in csv.DictReader(open('src/counties.csv'))}
S = {r['GEOID']: r for r in csv.DictReader(open('src/county_subdivisions.csv'))}
fips2ab = {}
for g, r in C.items():
    fips2ab[g[:2]] = r['State']

DEC = {}
DECNAME = {}
for l in open('src/census2020_place_counts.csv').read().splitlines()[1:]:
    g, n, p = l.split('|')
    DEC[g] = int(p); DECNAME[g] = n

pep = [l.split('|') for l in open('src/census_places_towns_2024.csv').read().splitlines()[1:]]
PEP = {}
for t, st, pl, co, name, base, est in pep:
    if t == 'P162':
        PEP[st + pl] = (name, int(base or 0), int(est or 0))

TYPE_SUFFIX = [' city and borough', ' consolidated government', ' unified government', ' metropolitan government', ' metro government',
               ' city', ' town', ' village', ' borough', ' municipality', ' plantation', ' corporation']

def ptype(pepname, fipsclass):
    if fipsclass in ('U1', 'U2'):
        return 'CDP (unincorporated)'
    if pepname:
        for s in TYPE_SUFFIX:
            if pepname.endswith(s):
                return s.strip().capitalize()
    return 'Incorporated place'

def short(name):
    for s in TYPE_SUFFIX:
        if name.endswith(s):
            return name[: -len(s)]
    return name

def status(c20, b20, e24):
    vals = [v for v in (c20, b20, e24) if v]
    if all(v >= 5000 for v in vals):
        return '5,000+ in all sources'
    if e24 and e24 >= 5000 and (c20 or 0) < 5000:
        return 'Grew past 5,000 by 2024'
    if e24 and e24 < 5000:
        return 'Fell below 5,000 by 2024'
    return 'Borderline (sources differ)'

out = []
seen = set()
for g, c20 in DEC.items():
    r = G.get(g, {})
    ab = fips2ab.get(g[:2])
    if ab not in STN:
        continue
    dname = DECNAME[g].rsplit(', ', 1)[0]
    if '(balance)' in dname:
        continue
    if not r:
        r = {'Short Name': '', 'Name': dname, 'FIPS Class': 'U1' if dname.endswith(' CDP') else '', 'County GEOID': '', 'Latitude': '', 'Longitude': ''}
    p = PEP.get(g)
    b20 = p[1] if p else None
    e24 = p[2] if p else None
    if max(c20, b20 or 0, e24 or 0) < 5000:
        continue
    cty = C.get(r['County GEOID'], {})
    chg = round((e24 - b20) / b20 * 100, 1) if (b20 and e24) else None
    gap = round(abs(c20 - b20) / b20 * 100, 1) if (b20 and c20) else None
    note = []
    if gap is not None and gap > 2:
        note.append(f'2020 count and 2020 estimates base differ by {gap}% (boundary or count revisions)')
    nm = r['Short Name'] or short(p[0] if p else re.sub(r' CDP$', '', dname))
    nm = re.sub(r' Town$', '', nm)
    if ' CDP' in dname and not p:
        r = {**r, 'FIPS Class': 'U1'}
    if dname.startswith('Cahokia village'):
        note.append('Merged into Cahokia Heights in 2021')
    out.append(dict(state=STN[ab], st=ab, name=nm, type=ptype(p[0] if p else ('' if dname.endswith(' CDP') else dname), 'U1' if (not p and dname.endswith(' CDP')) else r['FIPS Class']),
                    county=cty.get('Name', ''), census2020=c20 or '', base2020=b20 if b20 is not None else '',
                    est2024=e24 if e24 is not None else '', chg=chg if chg is not None else '',
                    status=status(c20, b20, e24) if p else ('5,000+ in 2020 Census (CDPs have no 2024 estimate)' if (r['FIPS Class'] in ('U1','U2') or ' CDP' in dname) else '5,000+ in 2020 Census; 2024 estimate under 5,000 or listed under another name'),
                    notes='; '.join(note), geoid=g, lat=r['Latitude'], lng=r['Longitude']))
    seen.add(g)

# Places in the 2024 estimates file that the mirror lacks (new incorporations, renamed places)
for key, (name, b20, e24) in PEP.items():
    if key in seen or max(b20, e24) < 5000 or '(balance)' in name:
        continue
    ab = fips2ab.get(key[:2])
    if ab not in STN:
        continue
    out.append(dict(state=STN[ab], st=ab, name=short(name), type=ptype(name, ''), county='', census2020='', base2020=b20,
                    est2024=e24, chg=round((e24 - b20) / b20 * 100, 1) if b20 else '', status=status(None, b20, e24),
                    notes='In 2024 estimates only (not in 2020 Census place file: new or renamed place)', geoid=key, lat='', lng=''))

# Consolidated city-counties: Census lists the "balance" as a place; use the full consolidated city totals
CONS = {'Milford city': ('CT', 'Milford', 'New Haven County', '0947515'),
        'Athens-Clarke County unified government': ('GA', 'Athens', 'Clarke County', '1303440'),
        'Augusta-Richmond County consolidated government': ('GA', 'Augusta', 'Richmond County', '1304204'),
        'Indianapolis city': ('IN', 'Indianapolis', 'Marion County', '1836003'),
        'Louisville/Jefferson County metro government': ('KY', 'Louisville', 'Jefferson County', '2148006'),
        'Butte-Silver Bow': ('MT', 'Butte', 'Silver Bow County', '3011397'),
        'Nashville-Davidson metropolitan government': ('TN', 'Nashville', 'Davidson County', '4752006')}
geoids = {o['geoid'] for o in out}
for t, st, pl, co, name, base, est in pep:
    if t != 'P170':
        continue
    ab, nm, cty, g = CONS[name]
    out = [o for o in out if not (o['st'] == ab and o['name'] == nm)]
    b20, e24 = int(base), int(est)
    out.append(dict(state=STN[ab], st=ab, name=nm, type='Consolidated city-county', county=cty, census2020='', base2020=b20, est2024=e24,
                    chg=round((e24 - b20) / b20 * 100, 1), status=status(None, b20, e24),
                    notes=f'Census official name: {name}. Totals are for the whole consolidated city, not the "balance".', geoid=g, lat='', lng=''))

# DC (no places file row in some mirrors)
if not any(o['st'] == 'DC' for o in out):
    print('DC missing')

out.sort(key=lambda o: (o['state'], -int(o['est2024'] or o['census2020'] or 0)))

# Towns and townships (minor civil divisions that are full municipal governments)
towns = []
for t, st, cs, co, name, base, est in pep:
    if t != 'M':
        continue
    ab = fips2ab.get(st)
    c20 = None
    b20, e24 = int(base), int(est)
    towns.append(dict(state=STN[ab], st=ab, name=name, type=name.split()[-1].capitalize() if not name.endswith('charter township') else 'Charter township',
                      county=C.get(st + co, {}).get('Name', ''), census2020=c20 or '', base2020=b20, est2024=e24,
                      chg=round((e24 - b20) / b20 * 100, 1) if b20 else '', status=status(c20, b20, e24), geoid=st + co + cs))
towns.sort(key=lambda o: (o['state'], -o['est2024']))

cols = ['state', 'st', 'name', 'type', 'county', 'census2020', 'base2020', 'est2024', 'chg', 'status', 'notes', 'geoid', 'lat', 'lng']
hdr = ['State', 'State abbr', 'City / place', 'Type', 'County', '2020 Census count', '2020 estimates base (Vintage 2024)',
       'July 2024 estimate (Vintage 2024)', 'Change 2020-2024 %', 'Status', 'Notes', 'Census GEOID', 'Latitude', 'Longitude']
with open('us_places_5k.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(hdr)
    for o in out: w.writerow([o[c] for c in cols])
tcols = ['state', 'st', 'name', 'type', 'county', 'census2020', 'base2020', 'est2024', 'chg', 'status', 'geoid']
with open('us_towns_townships_5k.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['State', 'State abbr', 'Town / township', 'Type', 'County', '2020 Census count (not pulled for towns)',
                                   '2020 estimates base (Vintage 2024)', 'July 2024 estimate (Vintage 2024)', 'Change 2020-2024 %', 'Status', 'Census GEOID'])
    for o in towns: w.writerow([o[c] for c in tcols])

print('places', len(out), collections.Counter(o['type'] for o in out).most_common(12))
print('status', collections.Counter(o['status'] for o in out))
print('states', len({o['st'] for o in out}))
print('towns', len(towns), collections.Counter(o['status'] for o in towns))
print('notes', sum(1 for o in out if o['notes']))
