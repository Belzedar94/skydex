"""Download a batch of stars from STScI's AWS mirror and search them, overlapping
the two: download threads feed a pool of analysis processes.

Usage: python run_batch.py <targets.csv> [--workers 14] [--downloads 12]
Progress: WORK/run_batch.log  (one line per finished star; safe to restart)
"""
import argparse
import multiprocessing as mp
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd  # noqa: E402

from ph import data, pipeline  # noqa: E402
from ph.config import WORK  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("targets")
    ap.add_argument("--workers", type=int, default=14)
    ap.add_argument("--downloads", type=int, default=12)
    ap.add_argument("--download-only", action="store_true", help="just fill the cache; no analysis")
    ap.add_argument("--keep-going-sde", type=float, default=8.0, help="search for another signal only above this SDE")
    ap.add_argument("--max-duty", type=float, default=None, help="longest allowed box as a fraction of the period")
    args = ap.parse_args()

    tg = pd.read_csv(args.targets)
    files = {t: g.key.tolist() for t, g in tg.groupby("tic", sort=False)}
    done = {int(f[:-5]) for f in os.listdir(pipeline.STAR_DIR) if f.endswith(".json")}
    order = [t for t in dict.fromkeys(tg.tic) if t not in done]
    name = os.path.splitext(os.path.basename(args.targets))[0]
    log = open(os.path.join(WORK, f"run_{name}.log"), "a", buffering=1)
    log.write(f"# {time.strftime('%H:%M:%S')} start {len(order)} stars ({len(done)} already done)\n")
    t0 = time.time()
    count = {"n": 0}

    def fetch_star(tic):
        return tic, [data.fetch(k) for k in files[tic]]

    def report(fut, tic):
        count["n"] += 1
        try:
            r = fut.result()
            sigs = r.get("signals") or []
            best = max((s["sde"] for s in sigs), default=float("nan"))
            p = sigs[0]["period"] if sigs else float("nan")
            log.write(f"{count['n']:5d}/{len(order)} TIC {tic:<11d} {r['status']:16s} sigs={len(sigs)} "
                      f"top_sde={best:5.1f} P1={p:8.4f} {r['seconds']:6.1f}s  [{(time.time() - t0) / 60:.1f} min]\n")
        except Exception as e:  # worker crashed
            log.write(f"{count['n']:5d}/{len(order)} TIC {tic} CRASH {e}\n")

    ctx = mp.get_context("spawn")
    if args.download_only:
        with ThreadPoolExecutor(args.downloads) as tex:
            for i, fut in enumerate(as_completed([tex.submit(fetch_star, t) for t in order])):
                tic, paths = fut.result()
                if i % 50 == 0:
                    log.write(f"# download-only {i}/{len(order)} [{(time.time() - t0) / 60:.1f} min]\n")
        log.write(f"# {time.strftime('%H:%M:%S')} download-only finished\n")
        return
    with ProcessPoolExecutor(args.workers, mp_context=ctx) as pex, ThreadPoolExecutor(args.downloads) as tex:
        for fut in as_completed([tex.submit(fetch_star, t) for t in order]):
            tic, paths = fut.result()
            keys = [k for k, p in zip(files[tic], paths) if p]
            if not keys:
                count["n"] += 1
                log.write(f"{count['n']:5d}/{len(order)} TIC {tic:<11d} no_files_downloaded\n")
                continue
            job = pex.submit(pipeline.run_star, tic, keys, 3, args.keep_going_sde, args.max_duty)
            job.add_done_callback(lambda f, tic=tic: report(f, tic))
        log.write(f"# {time.strftime('%H:%M:%S')} all downloads finished after {(time.time() - t0) / 60:.1f} min\n")
    log.write(f"# {time.strftime('%H:%M:%S')} batch finished after {(time.time() - t0) / 60:.1f} min\n")


if __name__ == "__main__":
    main()
