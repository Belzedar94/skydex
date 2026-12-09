#!/usr/bin/env python3
"""Step 4: Stream 24 stratified compact GaiaSource regions (subset of our 291 regions!)
for ALL nearby stars (parallax > 4.0 mas, d < 250 pc, G < 17.5) including faint K/M dwarfs without RVs!
Provides an independent All-G FGKM cross-check to prove zero RV-magnitude selection bias."""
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
CDN_PREFIX = "/Gaia/gdr4/GaiaSource/"
CTX = ssl.create_default_context()
CODE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MOND_DATA_DIR", os.path.join(CODE_DIR, "data"))
MANIFEST_DIR = os.environ.get("MOND_MANIFEST_DIR", os.path.join(OUT_DIR, "manifests"))
MAN = os.path.join(MANIFEST_DIR, "gaia_source_sizes.txt")
REG_JSON = os.path.join(OUT_DIR, "selected_300_regions.json")
OUT_PQ = os.path.join(OUT_DIR, "gaia_allg_nearby_24reg.parquet")

COLS = [
    "source_id", "ra", "dec", "parallax", "parallax_error", "parallax_over_error",
    "pmra", "pmra_error", "pmdec", "pmdec_error",
    "ruwe", "ipd_gof_harmonic_amplitude", "ipd_frac_multi_peak", "blended",
    "phot_g_mean_mag", "bp_rp",
    "radial_velocity", "radial_velocity_error", "rv_renormalised_gof", "rv_assumed_sb2",
    "ag", "ebpminrp", "l", "b",
]

N_REGIONS = 24
MAX_STREAMS = 6
PLX_MIN = 4.0  # d < 250 pc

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
            last_err = f"HTTP {resp.status} on {host}"
            if resp.status in (429, 500, 502, 503, 504):
                reset_conn(host)
                time.sleep(bk)
                continue
            raise RuntimeError(last_err)
        except Exception as e:
            last_err = f"{type(e).__name__}: {e} on {host}"
            reset_conn(host)
            if "nodename nor servname" in str(e):
                raise RuntimeError(last_err)
            time.sleep(bk)
    raise RuntimeError(f"Exhausted retries: {last_err}")

class SparseRangeFile(io.RawIOBase):
    def __init__(self, path, size, segs):
        self.path = path
        self.size = int(size)
        self.segs = segs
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

def fetch_one_file(rg, rel, sz):
    url_path = CDN_PREFIX + rel
    tail_len = min(sz, 262144)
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
        ec = min(e, tail_start - 1)
        if ec >= s:
            d = http_get(url_path, f"bytes={s}-{ec}")
            segs.append((s, d))
            fetched += len(d)
    tbl = pf.read(columns=cols)
    fetched += sf.extra_bytes
    mask = pc.and_(
        pc.greater(tbl["parallax"], pa.scalar(PLX_MIN, type=pa.float64())),
        pc.less(tbl["phot_g_mean_mag"], pa.scalar(17.5, type=pa.float32())),
    )
    return rg, tbl.filter(mask), fetched, tbl.num_rows

def main():
    t0 = time.time()
    reg_set = set(r["region"] for r in json.load(open(REG_JSON)))
    reg_files = {}
    for line in open(MAN):
        if "region=" not in line:
            continue
        p, sz = line.strip().split("\t")
        p_clean = p.lstrip("./")
        rg = p_clean.split("/")[1].split("=")[1]
        if rg in reg_set:
            reg_files.setdefault(rg, []).append((p_clean, int(sz)))

    # Pick 24 single-file compact regions (smallest per base pixel, 2 per base pixel)
    by_base = {}
    for rg, fs in reg_files.items():
        if len(fs) == 1:
            by_base.setdefault(rg[0], []).append((rg, fs[0][0], fs[0][1]))
    chosen = []
    for b in sorted(by_base.keys()):
        items = sorted(by_base[b], key=lambda x: x[2])
        chosen.extend(items[:2])
    chosen = chosen[:N_REGIONS]
    print(f"[Step4] Streaming {len(chosen)} compact All-G GaiaSource regions ({sum(x[2] for x in chosen)/1e6:.0f} MB raw -> ~20% pruned)...", flush=True)

    tables = []
    tot_b = 0
    tot_k = 0
    done = 0
    with ThreadPoolExecutor(max_workers=MAX_STREAMS) as ex:
        futs = {ex.submit(fetch_one_file, r, rel, sz): r for r, rel, sz in chosen}
        for fut in as_completed(futs):
            done += 1
            rg, sub, bf, nscan = fut.result()
            if sub.num_rows > 0:
                tables.append(sub)
                tot_k += sub.num_rows
            tot_b += bf
            if done % 6 == 0 or done == len(chosen):
                dt = time.time() - t0
                print(f"  {done}/{len(chosen)} regions | kept={tot_k:,} stars | {tot_b/1e6:.1f} MB ({tot_b/1e6/max(0.1,dt):.1f} MB/s) | {dt:.1f}s", flush=True)

    merged = pa.concat_tables(tables, promote_options="default")
    pq.write_table(merged, OUT_PQ, compression="zstd")
    print(f"[Step4 DONE] Saved {merged.num_rows:,} All-G nearby stars to {OUT_PQ} in {time.time()-t0:.1f}s", flush=True)

if __name__ == "__main__":
    main()
