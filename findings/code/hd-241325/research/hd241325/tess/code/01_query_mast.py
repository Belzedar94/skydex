"""Query MAST CAOM for TESS products of TIC 367308226 and download HLSP light curves
(QLP, TESS-SPOC) and TESS-SPOC target-pixel files.
Usage: python -I 01_query_mast.py OUTDIR [--download]"""
import sys
from astroquery.mast import Observations
from astropy.coordinates import SkyCoord
import astropy.units as u
out = sys.argv[1]
c = SkyCoord(77.9225485639, 31.6452033184, unit="deg")
obs = Observations.query_region(c, radius=0.01 * u.deg)
for r in obs:
    print(r["obs_collection"], r["provenance_name"], r["target_name"], r["sequence_number"],
          r["t_exptime"], r["t_min"], r["t_max"], r["dataproduct_type"], r["obs_id"])
if "--download" in sys.argv:
    sel = obs[[str(t) == "367308226" and str(p) in ("QLP", "TESS-SPOC") for t, p in zip(obs["target_name"], obs["provenance_name"])]]
    prods = Observations.get_product_list(sel)
    for p in prods:
        print("PROD", p["productFilename"], p["size"])
    prods = prods[[str(f).endswith(".fits") for f in prods["productFilename"]]]
    Observations.download_products(prods, download_dir=out)
