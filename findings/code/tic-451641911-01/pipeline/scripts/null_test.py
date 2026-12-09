"""False-alarm calibration: search every star's light curve turned upside down.

Real transits become brightenings that the search ignores, so whatever it finds
in the inverted data is noise + instrumental junk (which is roughly symmetric).
The inversion happens on the raw files, before detrending and outlier clipping,
so both searches see identical processing.
The distribution of the strongest inverted 'detection' per star tells us how
high a real signal's SDE has to be. Writes WORK/null_signals.jsonl.

Usage: python null_test.py [--workers 14]
"""
import argparse
import json
import multiprocessing as mp
import os
import sys
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from ph import data, lc, search  # noqa: E402
from ph.config import WORK  # noqa: E402
from ph.pipeline import STAR_DIR, _clean  # noqa: E402


KEYS = {}
OPTS = {"max_duty": None}


def one(tic):
    """Rebuild the star's light curve from the raw files, inverted before cleaning, and search it."""
    paths = [data.local_path(k) for k in KEYS[tic]]
    paths = [p for p in paths if os.path.exists(p)]
    try:
        star = lc.prepare_star(paths, invert=True)
        sigs, _ = search.search(star, max_signals=1, max_duty=OPTS["max_duty"])
        return {"tic": tic, "signal": sigs[0], "max_duty": OPTS["max_duty"]}
    except Exception as e:
        return {"tic": tic, "error": str(e)}


def _init(keys, max_duty=None):
    KEYS.update(keys)
    OPTS["max_duty"] = max_duty


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=14)
    ap.add_argument("--targets", nargs="+", default=[os.path.join(WORK, "targets_batch1.csv")])
    ap.add_argument("--max-duty", type=float, default=None)
    ap.add_argument("--out", default="null_signals.jsonl")
    args = ap.parse_args()
    out = os.path.join(WORK, args.out)      # full signal dicts, so the same vetting can be applied
    done = {json.loads(line)["tic"] for line in open(out)} if os.path.exists(out) else set()
    keys = {}
    for f in args.targets:
        tg = pd.read_csv(f)
        keys.update({int(t): g.key.tolist() for t, g in tg.groupby("tic")})
    tics = [int(f[:-4]) for f in os.listdir(STAR_DIR) if f.endswith(".npz")]
    tics = [t for t in tics if t not in done and t in keys]
    print(f"{len(tics)} stars to invert-search", flush=True)
    with ProcessPoolExecutor(args.workers, mp_context=mp.get_context("spawn"), initializer=_init, initargs=(keys, args.max_duty)) as ex:
        for i, r in enumerate(ex.map(one, tics, chunksize=1)):
            with open(out, "a") as fh:
                fh.write(json.dumps(_clean(r)) + "\n")
            if i % 25 == 0:
                print(f"{i}/{len(tics)}", flush=True)
