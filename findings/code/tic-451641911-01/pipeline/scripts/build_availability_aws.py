"""Which of our target stars have which TESS light curves, built from the
official per-sector target lists (no MAST API needed):

  SPOC 2-min  : MIT TESS target lists  tess.mit.edu/public/target_lists/2m/
  QLP, TESS-SPOC: target_lists/ in STScI's public AWS bucket (stpubdata)

Also records, per sector, the timestamp/config id that SPOC file names carry.
Output: WORK/availability.csv  (tic, prov, sector, key)
"""
import os
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ph.config import WORK  # noqa: E402
from ph.data import AWS, spoc_key, qlp_key, tessspoc_key  # noqa: E402

MIT = "https://tess.mit.edu/public/target_lists/2m/all_targets_S{:03d}_v1.csv"
targets = set(pd.read_csv(os.path.join(WORK, "tic_d60_T11.5_dwarfs.csv")).ID.astype(int))


def get(url, tries=4):
    for k in range(tries):
        try:
            return urllib.request.urlopen(url, timeout=180)
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def ids_in_list(url):
    """Stream a CSV whose first column is a TIC ID; return (our targets found, first few IDs)."""
    found, first = [], []
    with get(url) as r:
        for raw in r:
            if not raw[:1].isdigit():
                continue
            tid = int(raw.split(b",", 1)[0])
            if len(first) < 30:
                first.append(tid)
            if tid in targets:
                found.append(tid)
    return found, first


def s3_keys(prefix):
    xml = get(f"{AWS}/?list-type=2&max-keys=100&prefix={prefix}").read().decode()
    return re.findall(r"<Key>([^<]+)</Key>", xml)


def spoc_stamp(sector, examples):
    """SPOC 2-min names look like tess<stamp>-s<sector>-<tic>-<config>-s_lc.fits."""
    for tic in examples:
        t16 = f"{tic:016d}"
        for k in s3_keys(f"tess/public/tid/s{sector:04d}/{t16[:4]}/{t16[4:8]}/{t16[8:12]}/{t16[12:]}/"):
            m = re.search(r"tess(\d{13})-s(\d{4})-(\d{16})-(\d{4})-s_lc\.fits$", k)
            if m:
                return m.group(1), m.group(4)
    return None


def do_spoc(sector):
    try:
        found, first = ids_in_list(MIT.format(sector))
    except Exception as e:
        return sector, "SPOC", [], None, str(e)
    return sector, "SPOC", found, spoc_stamp(sector, first), None


def do_hlsp(args):
    prov, sector = args
    sub = "qlp" if prov == "QLP" else "tess-spoc"
    try:
        found, _ = ids_in_list(f"{AWS}/mast/hlsp/{sub}/target_lists/s{sector:04d}.csv")
    except Exception as e:
        return sector, prov, [], None, str(e)
    return sector, prov, found, None, None


jobs_spoc = list(range(1, 108))
jobs_hlsp = [("QLP", s) for s in range(1, 99)] + [("TESS-SPOC", s) for s in range(1, 80)]
rows, stamps = [], {}
t0 = time.time()
with ThreadPoolExecutor(8) as ex:
    for sector, prov, found, stamp, err in list(ex.map(do_spoc, jobs_spoc)) + list(ex.map(do_hlsp, jobs_hlsp)):
        if err:
            print(f"  {prov} s{sector}: ERROR {err}", flush=True)
            continue
        if prov == "SPOC":
            if stamp is None:
                print(f"  SPOC s{sector}: no file-name pattern found; skipping", flush=True)
                continue
            stamps[sector] = stamp
        for tic in found:
            if prov == "SPOC":
                key = spoc_key(tic, sector, *stamp)
            elif prov == "QLP":
                key = qlp_key(tic, sector)
            else:
                key = tessspoc_key(tic, sector)
            rows.append((tic, prov, sector, key))
        print(f"{prov:9s} s{sector:3d}: {len(found):5d} of our stars   [{time.time() - t0:.0f}s]", flush=True)

av = pd.DataFrame(rows, columns=["tic", "prov", "sector", "key"])
av.to_csv(os.path.join(WORK, "availability.csv"), index=False)
pd.DataFrame([(s, a, b) for s, (a, b) in stamps.items()], columns=["sector", "stamp", "config"]).to_csv(
    os.path.join(WORK, "spoc_stamps.csv"), index=False)
print("rows", len(av), "stars", av.tic.nunique())
