"""How many pure-noise 'detections' (from inverted light curves) would survive the
same vetting as real signals? That is the survey's expected false-alarm count.

Usage: python null_summary.py [null_file.jsonl] [output.csv]
"""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ph import vet  # noqa: E402
from ph.config import RESULTS, WORK  # noqa: E402
from ph.pipeline import STAR_DIR  # noqa: E402

tic = pd.read_csv(os.path.join(WORK, "tic_d60_T11.5_dwarfs.csv")).set_index("ID")
rows = []
NULL_FILE = sys.argv[1] if len(sys.argv) > 1 else "null_signals.jsonl"
OUT_CSV = sys.argv[2] if len(sys.argv) > 2 else "false_alarm_calibration.csv"
for line in open(os.path.join(WORK, NULL_FILE)):
    r = json.loads(line)
    if "signal" not in r:
        continue
    sig = r["signal"]
    t = np.load(os.path.join(STAR_DIR, f"{r['tic']}.npz"))["t"]
    it = vet.interpret(sig, tic.loc[r["tic"]], sde_threshold=0.0, t=t)   # SDE cut applied below
    rows.append({"tic": r["tic"], "sde": sig["sde"], "snr_red": sig["snr_red"], "period": sig["period"],
                 "flags": ";".join(it["flags"]), "n_flags": len(it["flags"])})
null = pd.DataFrame(rows)
real = pd.read_csv(os.path.join(RESULTS, "all_signals.csv"))
# for a like-for-like comparison use only each real star's FIRST signal (the null search ran one iteration)
real1 = real[(real.signal == 1) & real.tic.isin(null.tic)].copy()
real1["flags_wo_sde"] = real1["flags"].fillna("").map(lambda x: ";".join(f for f in x.split(";") if f and f != "weak_sde"))
real1["n_flags_wo_sde"] = real1["flags_wo_sde"].map(lambda x: len([f for f in x.split(";") if f]))

print(f"{len(null)} inverted light curves searched (same stars as {len(real1)} real first-signals)")
print("SDE threshold | noise peaks above | ...that also pass every other check | real first-signals passing everything")
out = []
for thr in (9, 10, 11, 12, 13, 14, 15, 16, 18, 20):
    n_all = int((null.sde >= thr).sum())
    n_clean = int(((null.sde >= thr) & (null.n_flags == 0)).sum())
    r_clean = int(((real1.sde >= thr) & (real1.n_flags_wo_sde == 0)).sum())
    out.append({"sde_threshold": thr, "null_above": n_all, "null_pass_all": n_clean, "real_pass_all": r_clean})
    print(f"   {thr:5.1f}      | {n_all:5d}             | {n_clean:5d}                                | {r_clean:5d}")
pd.DataFrame(out).to_csv(os.path.join(RESULTS, OUT_CSV), index=False)
print("\nnoise peaks passing all non-SDE checks, strongest first:")
print(null[null.n_flags == 0].sort_values("sde", ascending=False).head(10).to_string(index=False))
