"""Process one star end-to-end: load cached light curves -> clean -> search.

Writes WORK/stars/<tic>.json (signals + diagnostics) and <tic>.npz (cleaned
light curve and thinned periodograms, for plotting)."""
import json
import os
import time
import traceback

import numpy as np

from . import data, lc, search
from .config import WORK

STAR_DIR = os.path.join(WORK, "stars")
os.makedirs(STAR_DIR, exist_ok=True)


def _clean(o):
    if isinstance(o, dict):
        return {k: _clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_clean(v) for v in o]
    if isinstance(o, (np.floating, float)):
        return None if not np.isfinite(o) else float(o)
    if isinstance(o, np.integer):
        return int(o)
    return o


def run_star(tic, uris, max_signals=3, keep_going_sde=8.0, max_duty=None):
    out_json = os.path.join(STAR_DIR, f"{tic}.json")
    t_start = time.time()
    res = {"tic": int(tic), "status": "ok", "settings": {"keep_going_sde": keep_going_sde, "max_duty": max_duty}}
    try:
        paths = [data.fetch(u) for u in uris]
        paths = [p for p in paths if p]
        star = lc.prepare_star(paths)
        if star is None or star["t"].size < 500:
            res["status"] = "too_little_data"
        else:
            sigs, spectra = search.search(star, max_signals=max_signals, keep_going_sde=keep_going_sde,
                                          max_duty=max_duty)
            res.update(products=star["products"], n_points=int(star["t"].size),
                       baseline_d=float(star["t"].max() - star["t"].min()),
                       n_seasons=int(star["season"].max() + 1), signals=sigs)
            np.savez_compressed(
                os.path.join(STAR_DIR, f"{tic}.npz"),
                t=star["t"], f=star["f"].astype(np.float32), raw=star["raw"].astype(np.float32),
                dy=star["dy"].astype(np.float32), prod=star["prod"].astype(np.int16),
                season=star["season"].astype(np.int16),
                **{f"spec{i}_period": s["period"] for i, s in enumerate(spectra)},
                **{f"spec{i}_sde": s["sde"].astype(np.float32) for i, s in enumerate(spectra)})
    except Exception as e:
        res["status"] = "error"
        res["error"] = f"{type(e).__name__}: {e}"
        res["trace"] = traceback.format_exc()[-2000:]
    res["seconds"] = round(time.time() - t_start, 1)
    with open(out_json, "w") as fh:
        json.dump(_clean(res), fh)
    return res
