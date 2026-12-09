"""Download TESScut FFI cutouts (15x15 px) for HD 241325 for all sectors.
Usage: python -I 02_tesscut.py OUTDIR"""
import sys
from astroquery.mast import Tesscut
from astropy.coordinates import SkyCoord
c = SkyCoord(77.9225486, 31.6452033, unit="deg")
for s in [19, 43, 44, 59, 71, 73, 86, 1751]:
    try:
        m = Tesscut.download_cutouts(coordinates=c, size=15, sector=s, path=sys.argv[1])
        print(s, m)
    except Exception as e:
        print(s, "ERR", e)
