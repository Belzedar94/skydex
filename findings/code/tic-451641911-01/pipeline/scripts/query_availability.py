"""Ask MAST which TESS light curves exist for every star in the target list."""
import sys, os, time
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from astroquery.mast import conf as mast_conf
from ph import data
from ph.config import WORK

mast_conf.timeout = 60   # a hung request fails fast and is retried instead of stalling

tic = pd.read_csv(os.path.join(WORK, "tic_d60_T11.5_dwarfs.csv"))
out = os.path.join(WORK, "lc_availability.csv")
done = set(pd.read_csv(out).tic) if os.path.exists(out) else set()
todo = [t for t in tic.ID.astype(int) if t not in done]
print(f"{len(todo)} stars to query", flush=True)
step = 250
for i in range(0, len(todo), step):
    part = todo[i:i + step]
    t0 = time.time()
    df = data.query_lightcurves(part, chunk=step)
    # remember stars with no light curves too (so a restart skips them)
    missing = sorted(set(part) - set(df.tic))
    if missing:
        df = pd.concat([df, pd.DataFrame({"tic": missing, "prov": "NONE"})], ignore_index=True)
    df.to_csv(out, mode="a", header=not os.path.exists(out), index=False)
    print(f"{i + len(part)}/{len(todo)}  rows={len(df)}  {time.time() - t0:.1f}s", flush=True)
