#!/usr/bin/env python3
"""Step 3: Fetch ALL 7 Gaia DR4 multiplicity/NSS veto source_id tables for our exact selected regions.
Tables (source_id column ONLY via Parquet Range pruning, <=8 polite streams):
  1. Non-single_stars/NssTwoBodyOrbit (astrometric + spectroscopic orbits)
  2. Non-single_stars/NssAccelerationAstro (66-month astrometric accelerations/jerks)
  3. Spectroscopy/RvsTwoBodyOrbit (RVS spectroscopic orbits)
  4. Non-single_stars/NssMultipleOrbits (hierarchical triple/multiple orbits)
  5. Non-single_stars/NssNonLinearSpectro (RV trends/accelerations)
  6. Non-single_stars/NssResolvedPair (close 0.16"-4" resolved pairs -> visual triples!)
  7. Variability/VariEclipsingBinary (eclipsing binaries!)
Total transfer ~80-110 MB (~20-30s at 8 streams).
"""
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
import pyarrow.parquet as pq

HOSTS = ["cdn.gea.esac.esa.int", "gaia-dr4.eu-1.cdn77-storage.com"]
CTX = ssl.create_default_context()
CODE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MOND_DATA_DIR", os.path.join(CODE_DIR, "data"))
MANIFEST_DIR = os.environ.get("MOND_MANIFEST_DIR", os.path.join(OUT_DIR, "manifests"))
REG_JSON = os.path.join(OUT_DIR, "selected_300_regions.json")
VETO_OUT = os.path.join(OUT_DIR, "dr4_nss_veto_sets.npz")

TABLES = [
    (
        "nss_tbo",
        "/Gaia/gdr4/Non-single_stars/NssTwoBodyOrbit/",
        os.path.join(MANIFEST_DIR, "nss_two_body_orbit_sizes.txt"),
        ["source_id"],
    ),
    (
        "nss_accel",
        "/Gaia/gdr4/Non-single_stars/NssAccelerationAstro/",
        os.path.join(MANIFEST_DIR, "nss_accel_astro_sizes.txt"),
        ["source_id"],
    ),
    (
        "rvs_tbo",
        "/Gaia/gdr4/Spectroscopy/RvsTwoBodyOrbit/",
        os.path.join(MANIFEST_DIR, "rvs_two_body_orbit_sizes.txt"),
        ["source_id"],
    ),
    (
        "nss_mult",
        "/Gaia/gdr4/Non-single_stars/NssMultipleOrbits/",
        os.path.join(MANIFEST_DIR, "nss_multiple_orbits_sizes.txt"),
        ["source_id"],
    ),
    (
        "nss_nlsp",
        "/Gaia/gdr4/Non-single_stars/NssNonLinearSpectro/",
        os.path.join(MANIFEST_DIR, "nss_nonlinear_spectro_sizes.txt"),
        ["source_id"],
    ),
    (
        "nss_rpair",
        "/Gaia/gdr4/Non-single_stars/NssResolvedPair/",
        os.path.join(MANIFEST_DIR, "nss_resolved_pair_sizes.txt"),
        ["source_id", "source_id_secondary"],
    ),
    (
        "vari_eb",
        "/Gaia/gdr4/Variability/VariEclipsingBinary/",
        os.path.join(MANIFEST_DIR, "vari_eclipsing_binary_sizes.txt"),
        ["source_id"],
    ),
]

MAX_STREAMS = 6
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

def read_pruned_sids(url_path, sz, cols):
    if sz <= 180_000:
        raw = http_get(url_path)
        t = pq.read_table(io.BytesIO(raw), columns=cols)
        sids = []
        for c in cols:
            sids.append(t[c].to_numpy(zero_copy_only=False).astype(np.int64))
        return np.concatenate(sids), len(raw)

    tail_len = min(sz, 65536)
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
    cidxs = [names.index(c) for c in cols if c in names]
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
        if merged and s <= merged[-1][1] + 65536:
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
    t = pf.read(columns=[c for c in cols if c in names])
    fetched += sf.extra_bytes
    sids = [t[c].to_numpy(zero_copy_only=False).astype(np.int64) for c in cols if c in names]
    return np.concatenate(sids), fetched

def main():
    t0 = time.time()
    regs = json.load(open(REG_JSON))
    reg_set = set(r["region"] for r in regs)
    print(f"[Step3] Fetching 7 DR4 NSS/triple-veto tables across {len(reg_set)} regions (<=8 streams)...", flush=True)

    # Build flat task list across all 7 tables
    tasks = []
    for key, prefix, man_path, cols in TABLES:
        n_match = 0
        for line in open(man_path):
            if "region=" not in line:
                continue
            p, sz = line.strip().split("\t")
            p_clean = p.lstrip("./")
            rg = p_clean.split("/")[1].split("=")[1]
            if rg in reg_set:
                tasks.append((key, prefix + p_clean, int(sz), cols))
                n_match += 1
        print(f"  {key:12s}: {n_match} matching region files", flush=True)

    results = {k: [] for k, _, _, _ in TABLES}
    tot_bytes = 0
    done = 0
    errs = 0

    def run_task(t):
        key, url_path, sz, cols = t
        arr, bf = read_pruned_sids(url_path, sz, cols)
        return key, arr, bf

    with ThreadPoolExecutor(max_workers=MAX_STREAMS) as ex:
        futs = {ex.submit(run_task, t): t for t in tasks}
        for fut in as_completed(futs):
            done += 1
            try:
                key, arr, bf = fut.result()
                if len(arr) > 0:
                    results[key].append(arr)
                tot_bytes += bf
            except Exception as e:
                errs += 1
                if errs <= 10:
                    print(f"  [ERR {futs[fut][0]} {futs[fut][1]}] {e}", flush=True)
            if done % 400 == 0 or done == len(tasks):
                dt = time.time() - t0
                print(f"  {done}/{len(tasks)} files | {tot_bytes/1e6:.1f} MB | errs={errs} | {dt:.1f}s", flush=True)

    arrays = {}
    for k, chunks in results.items():
        if chunks:
            u = np.unique(np.concatenate(chunks))
        else:
            u = np.array([], dtype=np.int64)
        arrays[k] = u
        print(f"  Veto table {k:12s}: {len(u):,} unique source_ids", flush=True)

    np.savez_compressed(VETO_OUT, **arrays)
    print(f"[Step3 DONE] Saved {VETO_OUT} ({os.path.getsize(VETO_OUT)/1e6:.1f} MB) in {time.time()-t0:.1f}s", flush=True)

if __name__ == "__main__":
    main()
