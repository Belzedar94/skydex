#!/usr/bin/env python3
"""Step 1: Fast 8-stream chunked download of GbmsMultiples.parquet (102.6 MB) + inspection."""
import http.client
import os
import ssl
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import numpy as np
import pyarrow.parquet as pq

HOST = "gaia-dr4.eu-1.cdn77-storage.com"
PATH = "/Gaia/gdr4/Performance_verification/GbmsMultiples/data/GbmsMultiples.parquet"
CODE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MOND_DATA_DIR", os.path.join(CODE_DIR, "data"))
OUT_PQ = os.path.join(OUT_DIR, "GbmsMultiples.parquet")
CTX = ssl.create_default_context()
os.makedirs(OUT_DIR, exist_ok=True)


def head_size():
    c = http.client.HTTPSConnection(HOST, 443, timeout=30, context=CTX)
    c.request("HEAD", PATH, headers={"User-Agent": "planet26-w4-mond/1.0"})
    r = c.getresponse()
    r.read()
    sz = int(r.getheader("Content-Length", "0"))
    c.close()
    return sz


def fetch_chunk(idx, start, end):
    for att, bk in enumerate([0.5, 1.5, 3.0, 6.0]):
        try:
            c = http.client.HTTPSConnection(HOST, 443, timeout=60, context=CTX)
            c.request(
                "GET",
                PATH,
                headers={
                    "Range": f"bytes={start}-{end}",
                    "User-Agent": "planet26-w4-mond/1.0",
                },
            )
            r = c.getresponse()
            data = r.read()
            c.close()
            if r.status not in (200, 206):
                raise RuntimeError(f"HTTP {r.status}")
            if len(data) != (end - start + 1):
                raise RuntimeError(f"Short read {len(data)} != {end-start+1}")
            return idx, data
        except Exception as e:
            if att == 3:
                raise RuntimeError(f"Chunk {idx} failed: {e}")
            time.sleep(bk)


def main():
    t0 = time.time()
    if not os.path.exists(OUT_PQ):
        sz = head_size()
        n_chunks = 16
        step = (sz + n_chunks - 1) // n_chunks
        ranges = [(i, i * step, min(sz - 1, (i + 1) * step - 1)) for i in range(n_chunks) if i * step < sz]
        print(f"Downloading GbmsMultiples.parquet ({sz/1e6:.2f} MB) in {len(ranges)} chunks across 8 streams...", flush=True)
        chunks = [None] * len(ranges)
        with ThreadPoolExecutor(max_workers=8) as ex:
            futs = [ex.submit(fetch_chunk, i, s, e) for i, s, e in ranges]
            for fut in as_completed(futs):
                i, data = fut.result()
                chunks[i] = data
        tmp = OUT_PQ + ".tmp"
        with open(tmp, "wb") as f:
            for d in chunks:
                f.write(d)
        os.replace(tmp, OUT_PQ)
        print(f"Downloaded in {time.time()-t0:.1f}s ({sz/1e6/(time.time()-t0):.1f} MB/s)", flush=True)

    tbl = pq.read_table(OUT_PQ)
    print(f"GbmsMultiples: {tbl.num_rows:,} rows, cols={tbl.column_names}", flush=True)
    mult = tbl["multiplicity"].to_numpy()
    uniq_m, cnt_m = np.unique(mult, return_counts=True)
    print("multiplicity counts:", list(zip(uniq_m.tolist(), cnt_m.tolist())))
    for c in ["r_ratio", "binding_energy"]:
        a = tbl[c].to_numpy()
        fin = a[np.isfinite(a)]
        q = np.quantile(fin, [0, 0.01, 0.1, 0.5, 0.9, 0.99, 1.0])
        print(f"{c} (fin={len(fin):,}/{len(a):,}): min={q[0]:.4g}, p01={q[1]:.4g}, p10={q[2]:.4g}, med={q[3]:.4g}, p90={q[4]:.4g}, p99={q[5]:.4g}, max={q[6]:.4g}")

    # Check how pairs distribute across GaiaSource HEALPix regions (level 0..4)
    s1 = tbl["source_id1"].to_numpy()
    s2 = tbl["source_id2"].to_numpy()
    hp1 = s1 >> 35
    hp2 = s2 >> 35
    same_base = (hp1 >> 20) == (hp2 >> 20)  # level-2 HEALPix (192 pixels)
    print(f"Fraction of pairs in same HEALPix level-2 pixel: {np.mean(same_base):.4f}")
    # Unique groups & multiplicity==2 pairs
    m2 = (mult == 2)
    print(f"multiplicity==2 rows: {np.sum(m2):,}")
    # Check if pairs are symmetric (both (A,B) and (B,A) listed?)
    print("Sample 10 rows:")
    for i in range(10):
        print(
            f"  s1={s1[i]} s2={s2[i]} grp={tbl['group_id'][i].as_py()} "
            f"m={mult[i]} r={tbl['r_ratio'][i].as_py():.4g} E={tbl['binding_energy'][i].as_py():.4g}"
        )


if __name__ == "__main__":
    main()
