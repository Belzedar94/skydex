"""Render the vetting sheet for specific signals: python sheet.py <TIC>:<signal> [...]"""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ph import plots, vet  # noqa: E402
from ph.config import RESULTS, WORK  # noqa: E402
from ph.pipeline import STAR_DIR  # noqa: E402

tic_tab = pd.read_csv(os.path.join(WORK, "tic_d60_T11.5_dwarfs.csv")).set_index("ID")
allsig = pd.read_csv(os.path.join(RESULTS, "all_signals.csv"))
os.makedirs(os.path.join(RESULTS, "sheets"), exist_ok=True)
for arg in sys.argv[1:]:
    tic, k = (int(x) for x in arg.split(":"))
    res = json.load(open(os.path.join(STAR_DIR, f"{tic}.json")))
    sig = res["signals"][k - 1]
    lcd = dict(np.load(os.path.join(STAR_DIR, f"{tic}.npz")))
    star = tic_tab.loc[tic]
    it = vet.interpret(sig, star, 12.0)
    row = allsig[(allsig.tic == tic) & (allsig.signal == k)]
    if len(row):
        it["flags"] = [f for f in str(row.iloc[0]["flags"]).split(";") if f and f != "nan"]
    hits = [h for h in str(row.iloc[0]["known_match"]).split(" | ") if h and h != "nan"] if len(row) else []
    out = os.path.join(RESULTS, "sheets", f"TIC{tic}_s{k}.png")
    plots.vetting_sheet(out, tic, star, sig, it, lcd, lcd[f"spec{k - 1}_period"], lcd[f"spec{k - 1}_sde"], res["products"], hits)
    print("wrote", out)
