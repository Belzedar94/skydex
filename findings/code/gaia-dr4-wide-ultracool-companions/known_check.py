"""Re-run the SIMBAD cone check (5 arcsec) on catalog.csv, with a known L dwarf as positive control.
Usage: python3 known_check.py catalog.csv   (stdlib + pandas; queries the SIMBAD TAP mirror at CfA)
A failed lookup prints ERROR and is not a non-match."""
import io, sys, urllib.parse, urllib.request
import pandas as pd

BASE = 'https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?'
cat = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else 'catalog.csv')
rows = [('CONTROL 2MASS J0036+1821 (L3.5)', 9.0675, 18.3529)]
rows += list(zip(cat.designation, cat.ra_deg_ep2017p5, cat.dec_deg_ep2017p5))
for name, ra, dec in rows:
    q = (f"SELECT main_id, otype, DISTANCE(POINT('ICRS',ra,dec),POINT('ICRS',{ra},{dec}))*3600 AS sep "
         f"FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},{5/3600}))=1")
    url = BASE + urllib.parse.urlencode(dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=q))
    try:
        t = pd.read_csv(io.StringIO(urllib.request.urlopen(url, timeout=60).read().decode()))
        res = '; '.join(f'{r.main_id} ({r.otype}, {r.sep:.1f}")' for r in t.itertuples()) or 'none'
    except Exception as e:
        res = f'ERROR {e}'
    print(f'{name} | {res}')
