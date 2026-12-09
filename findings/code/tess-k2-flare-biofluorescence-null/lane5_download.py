"""Lane 5 data acquisition: real TESS SPOC + Kepler/K2 light curves from MAST.

Usage: .venv/bin/python scripts/lane5_download.py
Writes FITS into data/lane5_timedomain/<target>/ and a manifest JSON.
"""
from __future__ import annotations

import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import numpy as np
from astroquery.mast import Observations

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lane5_timedomain"

# TESS targets: name -> (TIC, want_20s)
TESS_TARGETS = {
    "Proxima": (388857263, True),
    "TRAPPIST-1": (278892590, True),
    "LP890-9": (44898913, True),
    "L98-59": (307210830, False),
    "TOI-700": (150428135, False),
    "LHS1140": (92226327, True),
    "Wolf1069": (352617553, True),
    "GJ12": (52005579, True),
    "Teegarden": (257870150, True),
    "GJ1061": (79611981, True),
    "Ross128": (325275315, True),
    "KELT-9": (16740101, False),
}

# Kepler / K2 targets: name -> (mission, id, list of mast data URIs builder)
KEPLER_TARGETS = {
    "HAT-P-7": 10666592,
    "Kepler-62": 9002278,
    "Kepler-186": 8120608,
    "Kepler-442": 4138008,
}
K2_TARGETS = {"TRAPPIST-1_K2": ("c12", 246199087)}


def tess_products(name: str, tic: int, want20: bool):
    obs = Observations.query_criteria(
        obs_collection="TESS", dataproduct_type="timeseries", target_name=str(tic)
    )
    obs = obs[[p == "SPOC" for p in obs["provenance_name"]]]
    if len(obs) == 0:
        return []
    pl = Observations.get_product_list(obs)
    out = []
    seen = set()
    for row in pl:
        fn = str(row["productFilename"])
        if fn in seen:
            continue
        if fn.endswith("-s_lc.fits") or (want20 and fn.endswith("-a_fast-lc.fits")):
            seen.add(fn)
            out.append((name, str(row["dataURI"]), fn))
    return out


def kepler_products(name: str, kic: int):
    import urllib.request
    import re

    k = f"{kic:09d}"
    url = f"https://archive.stsci.edu/missions/kepler/lightcurves/{k[:4]}/{k}/"
    html = urllib.request.urlopen(url, timeout=60).read().decode()
    fns = sorted(set(re.findall(rf"kplr{k}-\d+_llc\.fits", html)))
    return [
        (name, f"mast:KEPLER/url/missions/kepler/lightcurves/{k[:4]}/{k}/{fn}", fn)
        for fn in fns
    ]


def k2_products(name: str, camp: str, epic: int):
    e = str(epic)
    base = f"missions/k2/lightcurves/{camp}/{e[:4]}00000/{e[4:6]}000/"
    return [
        (name, f"mast:K2/url/{base}ktwo{epic}-{camp}_{kind}.fits", f"ktwo{epic}-{camp}_{kind}.fits")
        for kind in ("llc", "slc")
    ]


def fetch(item):
    name, uri, fn = item
    d = DATA / name
    d.mkdir(parents=True, exist_ok=True)
    dest = d / fn
    if dest.exists() and dest.stat().st_size > 10000:
        return str(dest), "cached"
    status, msg, _ = Observations.download_file(uri, local_path=str(dest), cache=False)
    return str(dest), status


def main():
    DATA.mkdir(parents=True, exist_ok=True)
    items = []
    with ThreadPoolExecutor(8) as ex:
        futs = [ex.submit(tess_products, n, t, w) for n, (t, w) in TESS_TARGETS.items()]
        futs += [ex.submit(kepler_products, n, k) for n, k in KEPLER_TARGETS.items()]
        futs += [ex.submit(k2_products, n, c, e) for n, (c, e) in K2_TARGETS.items()]
        for f in as_completed(futs):
            items += f.result()
    print(f"{len(items)} products to fetch", flush=True)
    results = []
    with ThreadPoolExecutor(16) as ex:
        for f in as_completed([ex.submit(fetch, it) for it in items]):
            try:
                results.append(f.result())
            except Exception as e:  # report, do not hide
                print("FAILED", e, file=sys.stderr)
    bad = [r for r in results if r[1] not in ("COMPLETE", "cached")]
    total = sum(os.path.getsize(p) for p, _ in results if os.path.exists(p))
    manifest = {
        "n_files": len(results),
        "total_MB": round(total / 1e6, 1),
        "failed": bad,
        "files": sorted(os.path.relpath(p, ROOT) for p, _ in results),
    }
    (DATA / "manifest.json").write_text(json.dumps(manifest, indent=1))
    print(json.dumps({k: v for k, v in manifest.items() if k != "files"}, indent=1))


if __name__ == "__main__":
    main()
