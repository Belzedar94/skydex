"""Lane 9 — HTTP byte-range fetcher for ESO Phase 3 1D spectra (ADP BINTABLE, single row).

ESO Phase 3 1D spectra are one-row binary tables whose array columns (WAVE, FLUX, ERR, QUAL, ...) are
stored contiguously. The ESO dataportal honours HTTP Range requests, so we download the two FITS
headers in full and only the bytes of the requested columns inside a wavelength window. The result is
written as a *real* FITS file: the original primary header (+ provenance keywords) and a BINTABLE
containing the sliced columns. This lets us use all public epochs while staying far below 1.5 GB.

usage: lane9_fetch.py <census.ecsv> <instrument> <outdir> <lam_min_nm> <lam_max_nm> [max_files]
"""
import concurrent.futures as cf
import pathlib
import sys
import time

import numpy as np
import requests
from astropy.io import fits
from astropy.table import Table

PORTAL = "https://dataportal.eso.org/dataportal_new/file/"
COLS = ("WAVE", "FLUX", "ERR", "QUAL")
SIZES = {"D": 8, "E": 4, "J": 4, "I": 2, "K": 8, "B": 1}
DT = {"D": ">f8", "E": ">f4", "J": ">i4", "I": ">i2", "K": ">i8", "B": "u1"}
S = requests.Session()


def get_range(url, a, b, tries=4):
    for k in range(tries):
        try:
            r = S.get(url, headers={"Range": f"bytes={a}-{b}"}, timeout=120)
            if r.status_code == 206:
                return r.content
            raise RuntimeError(f"HTTP {r.status_code}")
        except Exception as e:  # retry transient failures
            if k == tries - 1:
                raise
            time.sleep(2 + 3 * k)


def read_headers(url):
    """Return (primary Header, ext Header, data_start_byte)."""
    n = 2880 * 70
    while True:
        buf = get_range(url, 0, n - 1)
        cards = [buf[i:i + 80] for i in range(0, len(buf) - 79, 80)]
        ends = [i for i, c in enumerate(cards) if c.startswith(b"END ") or c == b"END" + b" " * 77]
        if len(ends) >= 2:
            h0_end = ((ends[0] + 1) * 80 + 2879) // 2880 * 2880
            h1_end = ((ends[1] + 1) * 80 + 2879) // 2880 * 2880
            if h1_end <= len(buf):
                h0 = fits.Header.fromstring(buf[:h0_end].decode("ascii", "replace"))
                h1 = fits.Header.fromstring(buf[h0_end:h1_end].decode("ascii", "replace"))
                return h0, h1, h1_end
        n *= 2
        if n > 50e6:
            raise RuntimeError("headers not found")


def col_layout(h1):
    off, lay = 0, {}
    for i in range(1, h1["TFIELDS"] + 1):
        tf = h1[f"TFORM{i}"].strip()
        npx, code = int(tf[:-1] or 1), tf[-1]
        lay[h1[f"TTYPE{i}"].strip()] = (off, npx, code)
        off += npx * SIZES[code]
    assert off == h1["NAXIS1"], (off, h1["NAXIS1"])
    return lay


def fetch_one(dp_id, outdir, lmin_nm, lmax_nm):
    out = outdir / f"{dp_id}.fits"
    if out.exists():
        return out, 0
    url = PORTAL + dp_id
    h0, h1, d0 = read_headers(url)
    lay = col_layout(h1)
    woff, npx, wcode = lay["WAVE"]
    bsz = SIZES[wcode]
    # wavelength unit of WAVE column (angstrom for HARPS/ESPRESSO, nm for some UVES products)
    unit = (h1.get(f"TUNIT{list(lay).index('WAVE') + 1}") or "").strip().lower()
    scale = 10.0 if unit.startswith("ang") else 1.0
    lo, hi = lmin_nm * scale, lmax_nm * scale

    def wave_at(i):
        b = get_range(url, d0 + woff + i * bsz, d0 + woff + (i + 1) * bsz - 1)
        return float(np.frombuffer(b, DT[wcode])[0])

    def bsearch(target):  # first index with wave >= target (WAVE is monotonic)
        a, b = 0, npx - 1
        if wave_at(a) >= target:
            return 0
        if wave_at(b) < target:
            return npx
        while b - a > 1:
            m = (a + b) // 2
            if wave_at(m) >= target:
                b = m
            else:
                a = m
        return b

    i0, i1 = bsearch(lo), bsearch(hi)
    if i1 - i0 < 10:
        raise RuntimeError("window outside coverage")
    cols, nbytes = [], 0
    for name in COLS:
        if name not in lay:
            continue
        off, _, code = lay[name]
        sz = SIZES[code]
        raw = get_range(url, d0 + off + i0 * sz, d0 + off + i1 * sz - 1)
        nbytes += len(raw)
        cols.append(fits.Column(name=name, format=code, array=np.frombuffer(raw, DT[code]).astype(DT[code][1:] if code != "B" else "u1")))
    tb = fits.BinTableHDU.from_columns(cols, name="SPECTRUM")
    for k in range(1, h1["TFIELDS"] + 1):
        if h1[f"TTYPE{k}"].strip() in COLS:
            j = [c.name for c in cols].index(h1[f"TTYPE{k}"].strip()) + 1
            tb.header[f"TUNIT{j}"] = h1.get(f"TUNIT{k}", "")
    h0["L9SRC"] = (url, "original ESO Phase 3 product")
    h0["L9PIX0"] = (i0, "first pixel of slice in original product")
    h0["L9PIX1"] = (i1, "end pixel (exclusive) of slice")
    h0["L9NOTE"] = "Lane9 HTTP-range column slice of original ADP"
    fits.HDUList([fits.PrimaryHDU(header=h0), tb]).writeto(out, overwrite=True, output_verify="silentfix")
    return out, nbytes


def main():
    census, instr, outdir, lmin, lmax = sys.argv[1:6]
    nmax = int(sys.argv[6]) if len(sys.argv) > 6 else 10 ** 9
    outdir = pathlib.Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    t = Table.read(census)
    t = t[t["instrument_name"] == instr]
    lmin, lmax = float(lmin), float(lmax)
    ok = (np.asarray(t["em_min"]) * 1e9 < lmax) & (np.asarray(t["em_max"]) * 1e9 > lmin)
    t = t[ok][:nmax]
    print(f"{instr}: {len(t)} products overlapping {lmin}-{lmax} nm", flush=True)
    total = 0
    with cf.ThreadPoolExecutor(6) as ex:
        futs = {ex.submit(fetch_one, str(r["dp_id"]), outdir, lmin, lmax): str(r["dp_id"]) for r in t}
        for k, f in enumerate(cf.as_completed(futs)):
            try:
                _, nb = f.result()
                total += nb
                print(f"[{k + 1}/{len(t)}] {futs[f]} {nb / 1e6:.2f} MB (total {total / 1e6:.1f} MB)", flush=True)
            except Exception as e:
                print(f"[{k + 1}/{len(t)}] {futs[f]} FAILED {e}", flush=True)


if __name__ == "__main__":
    main()
