#!/usr/bin/env python3
"""Step 2: Stream 450 stratified GaiaSourceWithRv regions (parallax > 3.5 mas) at <=8 polite streams.
Column-pruned via coalesced HTTP Range requests (~2 MB/region, ~75s total).
Saves compact local Parquet of ALL nearby 6D-RV stars + region list for NSS triple-veto."""
import http.client
import io
import json
import os
import ssl
import struct
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import numpy as np
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

HOSTS = ["cdn.gea.esac.esa.int", "gaia-dr4.eu-1.cdn77-storage.com"]
CDN_PREFIX = "/Gaia/gdr4/GaiaSourceWithRv/"
CTX = ssl.create_default_context()
CODE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MOND_DATA_DIR", os.path.join(CODE_DIR, "data"))
MANIFEST_DIR = os.environ.get("MOND_MANIFEST_DIR", os.path.join(OUT_DIR, "manifests"))
MAN = os.path.join(MANIFEST_DIR, "gaia_source_with_rv_sizes.txt")
OUT_PQ = os.path.join(OUT_DIR, "gaia_rv_nearby_300reg.parquet")
REG_JSON = os.path.join(OUT_DIR, "selected_300_regions.json")

COLS = [
    "source_id", "ra", "dec", "parallax", "parallax_error", "parallax_over_error",
    "pmra", "pmra_error", "pmdec", "pmdec_error",
    "ruwe", "ipd_gof_harmonic_amplitude", "ipd_frac_multi_peak", "blended",
    "phot_g_mean_mag", "bp_rp",
    "radial_velocity", "radial_velocity_error", "rv_renormalised_gof",
    "rv_assumed_sb2", "fraction_double_lined",
    "ag", "ebpminrp", "teff", "logg", "mh", "l", "b",
]

N_REGIONS = 300
MAX_STREAMS = 6
PLX_MIN = 3.5  # d < 285 pc (gives clean buffer around d < 250 pc)

_tls = threading.local()

def get_conn(host):
    conns = getattr(_tls, "conns", None)
    if conns is None:
        conns = {}
        _tls.conns = conns
    c = conns.get(host)
    if c is None:
        c = http.client.HTTPSConnection(host, 443, timeout=45, context=CTX)
        conns[host] = c
    return c

def reset_conn(host):
    conns = getattr(_tls, "conns", None)
    if conns and host in conns:
        try: conns[host].close()
        except Exception: pass
        del conns[host]

def http_get(path, rng=None):
    hdrs = {"User-Agent": "planet26-w4-mond/1.0", "Connection": "keep-alive"}
    if rng:
        hdrs["Range"] = rng
    last_err = None
    for att, bk in enumerate([0.4, 1.2, 2.5, 5.0, 8.0]):
        host = HOSTS[att % len(HOSTS)]
        try:
            conn = get_conn(host)
            conn.request("GET", path, headers=hdrs)
            resp = conn.getresponse()
            data = resp.read()
            if resp.status in (200, 206):
                return data
            last_err = f"HTTP {resp.status} on {host} for {path}"
            if resp.status in (429, 500, 502, 503, 504):
                reset_conn(host)
                time.sleep(bk)
                continue
            raise RuntimeError(last_err)
        except Exception as e:
            last_err = f"{type(e).__name__}: {e} on {host}"
            reset_conn(host)
            time.sleep(bk)
    raise RuntimeError(f"Exhausted retries: {last_err}")

class SparseRangeFile(io.RawIOBase):
    def __init__(self, path, size, segs):
        self.path = path
        self.size = int(size)
        self.segs = segs  # list of (start, bytes)
        self.pos = 0
        self.extra_bytes = 0

    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.pos
    def seek(self, off, w=0):
        self.pos = off if w == 0 else (self.pos + off if w == 1 else self.size + off)
        return self.pos
    def read(self, n=-1):
        if self.pos >= self.size: return b""
        end = self.size if (n is None or n < 0) else min(self.size, self.pos + n)
        for s, buf in self.segs:
            if self.pos >= s and end <= s + len(buf):
                out = buf[self.pos - s : end - s]
                self.pos = end
                return out
        d = http_get(self.path, f"bytes={self.pos}-{end - 1}")
        self.segs.append((self.pos, d))
        self.extra_bytes += len(d)
        self.pos += len(d)
        return d
    def readinto(self, b):
        d = self.read(len(b))
        b[:len(d)] = d
        return len(d)

def select_stratified_regions():
    """Pick N_REGIONS stratified uniformly across all 12 base HEALPix pixels,
    preferring compact (high/mid Galactic latitude, low-extinction) files <= 18 MB."""
    by_base = {}
    for line in open(MAN):
        if "region=" not in line:
            continue
        p, sz = line.strip().split("\t")
        p_clean = p.lstrip("./")
        rg = p_clean.split("/")[1].split("=")[1]
        sz = int(sz)
        by_base.setdefault(rg[0], []).append((rg, p_clean, sz))

    selected = []
    per_base = N_REGIONS // len(by_base)
    rem = N_REGIONS - per_base * len(by_base)
    for idx, b in enumerate(sorted(by_base.keys())):
        items = sorted(by_base[b], key=lambda x: x[2])
        # Take from the cleaner (smaller, less crowded) 75% of regions in each base pixel, uniformly stratified
        pool = items[:max(per_base + 5, int(len(items) * 0.75))]
        pool.sort(key=lambda x: x[0])  # sort by HEALPix code for spatial uniformity
        k = per_base + (1 if idx < rem else 0)
        if len(pool) <= k:
            chosen = pool
        else:
            picks = np.linspace(0, len(pool) - 1, k, dtype=int)
            chosen = [pool[i] for i in picks]
        selected.extend(chosen)
    return selected

def fetch_one_region(item):
    rg, rel, sz = item
    url_path = CDN_PREFIX + rel
    # 1. Fetch Parquet footer (last 131 KB covers metadata of 123-col files)
    tail_len = min(sz, 131072)
    tail_start = sz - tail_len
    tail = http_get(url_path, f"bytes={tail_start}-{sz - 1}")
    fetched = len(tail)
    if len(tail) >= 8 and tail[-4:] == b"PAR1":
        flen = struct.unpack("<I", tail[-8:-4])[0]
        if flen + 8 > tail_len:
            tail_len = min(sz, flen + 16)
            tail_start = sz - tail_len
            tail = http_get(url_path, f"bytes={tail_start}-{sz - 1}")
            fetched += len(tail)

    segs = [(tail_start, tail)]
    sf = SparseRangeFile(url_path, sz, segs)
    pf = pq.ParquetFile(sf)
    names = pf.schema_arrow.names
    cols = [c for c in COLS if c in names]
    cidxs = [names.index(c) for c in cols]

    # Collect byte ranges for ONLY requested columns across all row groups
    ranges = []
    for rgi in range(pf.metadata.num_row_groups):
        rm = pf.metadata.row_group(rgi)
        for ci in cidxs:
            cm = rm.column(ci)
            off = cm.dictionary_page_offset if cm.dictionary_page_offset is not None else cm.data_page_offset
            ranges.append((off, off + cm.total_compressed_size - 1))
    ranges.sort()
    merged = []
    for s, e in ranges:
        if merged and s <= merged[-1][1] + 131072:
            merged[-1] = (merged[-1][0], max(merged[-1][1], e))
        else:
            merged.append((s, e))
    for s, e in merged:
        if s >= tail_start:
            continue
        e_clamped = min(e, tail_start - 1)
        if e_clamped >= s:
            d = http_get(url_path, f"bytes={s}-{e_clamped}")
            segs.append((s, d))
            fetched += len(d)

    tbl = pf.read(columns=cols)
    fetched += sf.extra_bytes
    # Filter immediately to parallax > PLX_MIN (d < 285 pc)
    mask = pc.greater(tbl["parallax"], pa.scalar(PLX_MIN, type=pa.float64()))
    sub = tbl.filter(mask)
    return rg, sub, fetched, tbl.num_rows

def main():
    t0 = time.time()
    selected = select_stratified_regions()
    tot_raw_mb = sum(x[2] for x in selected) / 1e6
    print(f"[Step2] Selected {len(selected)} stratified GaiaSourceWithRv regions ({tot_raw_mb:.1f} MB raw -> ~20% pruned), {MAX_STREAMS} polite streams...", flush=True)

    with open(REG_JSON, "w") as f:
        json.dump([{"region": r, "rel": rel, "size": sz} for r, rel, sz in selected], f)

    tables = []
    tot_bytes = 0
    tot_scanned = 0
    tot_kept = 0
    done = 0
    errs = 0

    with ThreadPoolExecutor(max_workers=MAX_STREAMS) as ex:
        futs = {ex.submit(fetch_one_region, item): item for item in selected}
        for fut in as_completed(futs):
            done += 1
            try:
                rg, sub, bf, nscan = fut.result()
                if sub.num_rows > 0:
                    tables.append(sub)
                    tot_kept += sub.num_rows
                tot_bytes += bf
                tot_scanned += nscan
            except Exception as e:
                errs += 1
                print(f"  [ERR {futs[fut][0]}] {e}", flush=True)
            if done % 50 == 0 or done == len(selected):
                dt = time.time() - t0
                rate = done / max(0.1, dt)
                eta = (len(selected) - done) / max(0.01, rate)
                print(
                    f"  {done}/{len(selected)} regions | kept={tot_kept:,}/{tot_scanned:,} stars | "
                    f"{tot_bytes/1e6:.1f} MB ({tot_bytes/1e6/max(0.1,dt):.1f} MB/s) | errs={errs} | {dt:.1f}s (ETA {eta:.0f}s)",
                    flush=True,
                )

    merged = pa.concat_tables(tables, promote_options="default")
    pq.write_table(merged, OUT_PQ, compression="zstd")
    print(f"[Step2 DONE] Saved {merged.num_rows:,} nearby 6D-RV stars to {OUT_PQ} ({os.path.getsize(OUT_PQ)/1e6:.1f} MB) in {time.time()-t0:.1f}s", flush=True)

if __name__ == "__main__":
    main()
