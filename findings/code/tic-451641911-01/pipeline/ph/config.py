"""Paths. Bulky files (FITS cache, intermediate products) live under $PLANET_HUNT_ROOT (default ~/planet-hunt);
only code, small tables and plots live next to this package."""
import os

ROOT = os.environ.get("PLANET_HUNT_ROOT", os.path.join(os.path.expanduser("~"), "planet-hunt"))
CACHE = os.path.join(ROOT, "cache")    # raw FITS files from MAST, mirrored by archive path
WORK = os.path.join(ROOT, "work")      # per-star intermediate products
PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS = os.path.join(PROJECT, "results")

for _d in (CACHE, WORK, RESULTS):
    os.makedirs(_d, exist_ok=True)
