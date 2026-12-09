#!/usr/bin/env python3
"""Fetch a row/channel sub-cube of the public 35.7 GB ALMA pipeline cube
member.uid___A001_X1590_X1e68.Titan_sci.spw29.cube.I.pbcor.fits (2021.1.00704.S)
using open-ended HTTP Range reads (the ALMA portal rejects closed ranges with 416),
reading only the bytes needed for each channel's row slab."""
import sys, urllib.request, numpy as np, concurrent.futures as cf, json
from pathlib import Path
URL = "https://almascience.eso.org/dataPortal/member.uid___A001_X1590_X1e68.Titan_sci.spw29.cube.I.pbcor.fits"
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
HDR = 25920  # 9 FITS blocks (verified: END card in block 9; data begins at byte 25920)
NX = NY = 2160
Y0, Y1 = 1048, 1189          # rows (0-based) Titan centre 1118 +-70 px (+-1.05")
X0, X1 = 918, 1319           # columns saved (+-200 px = +-3")
CH0, CH1 = int(sys.argv[2]), int(sys.argv[3])
def fetch(k):
    f = OUT / f"ch{k:04d}.npy"
    if f.exists(): return k, 0
    start = HDR + 4 * (k * NX * NY + Y0 * NX)
    n = 4 * (Y1 - Y0) * NX
    req = urllib.request.Request(URL, headers={"Range": f"bytes={start}-"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                assert r.status == 206, r.status
                buf = bytearray()
                while len(buf) < n:
                    chunk = r.read(min(1 << 20, n - len(buf)))
                    if not chunk: break
                    buf += chunk
            if len(buf) == n: break
        except Exception as e:
            err = e
    else:
        raise RuntimeError(f"ch {k}: {err}")
    a = np.frombuffer(bytes(buf), dtype=">f4").reshape(Y1 - Y0, NX)[:, X0:X1].astype("<f4")
    np.save(f, a)
    return k, n
with cf.ThreadPoolExecutor(6) as ex:
    tot = 0
    for k, n in ex.map(fetch, range(CH0, CH1)):
        tot += n
json.dump({"url": URL, "rows": [Y0, Y1], "cols": [X0, X1], "chan": [CH0, CH1], "bytes_downloaded_this_run": tot}, open(OUT / "meta.json", "w"))
print("done", tot / 1e6, "MB")
