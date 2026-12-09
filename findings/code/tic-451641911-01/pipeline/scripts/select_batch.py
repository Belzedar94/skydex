"""Pick the stars to search and the light-curve files to fetch for each.

Policy (bandwidth is the bottleneck): one file per sector, preferring the
compact full-frame-image products (TESS-SPOC > QLP) and falling back to SPOC
2-min only when no FFI product exists. Stars that already host a TOI, CTOI or
confirmed planet are skipped. Stars are ordered by how detectable a small
planet would be (small, bright star; many sectors).

Usage: python select_batch.py <out.csv> [--max-spoc N] [--min-years N] [--max-rad R]
"""
import argparse
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ph.config import WORK  # noqa: E402
from ph.data import aws_key_from_mast  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("out")
ap.add_argument("--max-spoc", type=int, default=1, help="max sectors with 2-min data (well-searched stars excluded)")
ap.add_argument("--min-years", type=int, default=2)
ap.add_argument("--max-rad", type=float, default=1.0)
ap.add_argument("--exclude", nargs="*", default=[], help="CSV files of earlier batches to skip")
args = ap.parse_args()

av = pd.read_csv(os.path.join(WORK, "lc_availability.csv"))
av = av[(av.prov != "NONE") & (av.sector < 150)].copy()
tic = pd.read_csv(os.path.join(WORK, "tic_d60_T11.5_dwarfs.csv")).set_index("ID")
cat = os.path.join(WORK, "catalogs")
toi = pd.read_csv(os.path.join(cat, "toi_exofop.csv"), low_memory=False)
ctoi = pd.read_csv(os.path.join(cat, "ctoi_exofop.csv"), low_memory=False)
ps = pd.read_csv(os.path.join(cat, "ps_confirmed.csv"))
known = (set(toi["TIC ID"].dropna().astype(int)) | set(ctoi["TIC ID"].dropna().astype(int)) |
         set(pd.to_numeric(ps.tic_id.str.replace("TIC", "").str.strip(), errors="coerce").dropna().astype(int)))

ffi_first = {"TESS-SPOC": 0, "QLP": 1, "SPOC": 2}
aws_last = {"TESS-SPOC": 81, "QLP": 98, "SPOC": 107}   # newest sector mirrored on AWS per product
av = av[av.sector <= av.prov.map(aws_last)].copy()
av["_p"] = av.prov.map(ffi_first)
best = av.sort_values(["tic", "sector", "_p"]).drop_duplicates(["tic", "sector"]).copy()
best["year"] = np.floor(2014 + (best.tmin + 2457000 - 2456658.5) / 365.25)
best["key"] = best.uri.map(aws_key_from_mast)

per = best.groupby("tic").agg(n_sec=("sector", "size"), n_years=("year", "nunique"))
per["n_spoc"] = av[av.prov == "SPOC"].groupby("tic").size().reindex(per.index).fillna(0).astype(int)
per = per.join(tic[["Tmag", "rad", "d", "Teff"]])
skip = set()
for f in args.exclude:
    skip |= set(pd.read_csv(f).tic)
sel = per[(per.n_years >= args.min_years) & (per.n_spoc <= args.max_spoc) & (per.rad <= args.max_rad)
          & ~per.index.isin(known) & ~per.index.isin(skip)].copy()
sel["score"] = np.sqrt(sel.n_sec) / (sel.rad ** 2 * 10 ** (0.2 * (sel.Tmag - 10)))
sel = sel.sort_values("score", ascending=False)
rows = best[best.tic.isin(sel.index)].set_index("tic").loc[sel.index].reset_index()
rows[["tic", "prov", "sector", "exptime", "key"]].to_csv(args.out, index=False)
print(f"{len(sel)} stars, {len(rows)} files -> {args.out}")
print(sel.describe().T[["50%", "min", "max"]])
