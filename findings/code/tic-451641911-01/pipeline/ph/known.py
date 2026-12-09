"""Everything already known: TESS Objects of Interest (TOIs), community TOIs
(CTOIs), confirmed planets (NASA Exoplanet Archive) and, when downloaded,
SPOC Threshold Crossing Events (TCEs = automatic pipeline alerts)."""
import glob
import os

import numpy as np
import pandas as pd

from .config import WORK

CAT = os.path.join(WORK, "catalogs")


def _num(s):
    return pd.to_numeric(s, errors="coerce")


def load_known():
    rows = []
    toi = pd.read_csv(os.path.join(CAT, "toi_exofop.csv"), low_memory=False)
    rows.append(pd.DataFrame({
        "tic": _num(toi["TIC ID"]), "source": "TOI", "name": "TOI-" + toi["TOI"].astype(str),
        "period": _num(toi["Period (days)"]), "epoch_btjd": _num(toi["Epoch (BJD)"]) - 2457000,
        "depth_ppm": _num(toi["Depth (ppm)"]),
        "disposition": toi["TFOPWG Disposition"].fillna(toi["TESS Disposition"]).astype(str)}))
    ctoi = pd.read_csv(os.path.join(CAT, "ctoi_exofop.csv"), low_memory=False)
    rows.append(pd.DataFrame({
        "tic": _num(ctoi["TIC ID"]), "source": "CTOI", "name": "CTOI-" + ctoi["CTOI"].astype(str),
        "period": _num(ctoi["Period (days)"]), "epoch_btjd": _num(ctoi["Transit Epoch (BJD)"]) - 2457000,
        "depth_ppm": _num(ctoi["Depth ppm"]), "disposition": ctoi["User Disposition"].astype(str)}))
    ps = pd.read_csv(os.path.join(CAT, "ps_confirmed.csv"))
    ps = ps[ps.tic_id.notna()]
    rows.append(pd.DataFrame({
        "tic": _num(ps.tic_id.str.replace("TIC", "").str.strip()), "source": "confirmed",
        "name": ps.pl_name, "period": _num(ps.pl_orbper), "epoch_btjd": _num(ps.pl_tranmid) - 2457000,
        "depth_ppm": np.nan, "disposition": ps.discoverymethod.astype(str)}))
    tce_files = sorted(glob.glob(os.path.join(CAT, "tce", "*.csv")))
    for f in tce_files:
        try:
            t = pd.read_csv(f, comment="#", low_memory=False)
        except Exception:
            continue
        tcol = "ticid" if "ticid" in t.columns else None
        pcol = next((c for c in ("tce_period", "orbitalPeriodDays") if c in t.columns), None)
        if tcol is None or pcol is None:
            continue
        ecol = next((c for c in ("tce_time0bt", "transitEpochBtjd") if c in t.columns), None)
        dcol = next((c for c in ("tce_depth", "transitDepthPpm") if c in t.columns), None)
        rows.append(pd.DataFrame({
            "tic": _num(t[tcol]), "source": "TCE", "name": os.path.basename(f).split("_")[0],
            "period": _num(t[pcol]), "epoch_btjd": _num(t[ecol]) if ecol else np.nan,
            "depth_ppm": _num(t[dcol]) if dcol else np.nan, "disposition": "TCE"}))
    known = pd.concat(rows, ignore_index=True)
    known = known[known.tic.notna()]
    known["tic"] = known.tic.astype(np.int64)
    return known


def match_period(p, known_periods, tol=0.003):
    """Index of known periods equal to p or a simple ratio of it (1/3..3)."""
    hits = []
    for j, q in enumerate(known_periods):
        if not np.isfinite(q) or q <= 0:
            continue
        for r in (1, 2, 3, 0.5, 1 / 3, 1.5, 2 / 3):
            if abs(p / (q * r) - 1) < tol:
                hits.append((j, r))
                break
    return hits
