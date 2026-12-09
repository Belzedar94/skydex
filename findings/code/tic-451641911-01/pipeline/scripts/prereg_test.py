"""Apply the pre-registered test (results/preregistration_2026.md) unchanged to the
never-used 2026 QLP light curves. Verifies the pre-registration hash first.

Usage: python prereg_test.py
"""
import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ph import data, lc  # noqa: E402
from ph.config import RESULTS, WORK  # noqa: E402
from ph.search import box_depth, phase_dist  # noqa: E402

doc = open(os.path.join(RESULTS, "preregistration_2026.md"), encoding="utf-8").read()
want = open(os.path.join(RESULTS, "preregistration_2026.sha256")).read().split()[0]
got = hashlib.sha256(doc.encode("utf-8")).hexdigest()
assert got == want, "pre-registration document changed after it was hashed!"
print(f"pre-registration hash verified: {got}")
reg = json.load(open(os.path.join(RESULTS, "preregistration_2026.json")))

av = pd.read_csv(os.path.join(WORK, "lc_availability.csv"))
rng = np.random.default_rng(2026)
out = {}
for tic_s, r in reg["stars"].items():
    tic = int(tic_s)
    P, T14 = r["P"], r["T14_h"] / 24
    secs = sorted({p["sector"] for p in r["predictions"]})
    uris = av[(av.tic == tic) & (av.prov == "QLP") & (av.sector.isin(secs))].uri.tolist()
    ts, fs, ds = [], [], []
    for u in uris:
        path = data.fetch(u)                      # MAST download (first time these files are touched)
        p = data.load_product(path)
        tb, fb = lc.bin_lc(p["t"], p["f"], p["cadence_min"])
        resid = fb / lc.biweight_trend(tb, fb)
        ts.append(tb); fs.append(resid); ds.append(np.full(tb.size, lc.robust_std(resid)))
    t, f, dy = np.concatenate(ts), np.concatenate(fs), np.concatenate(ds)
    exp_n = T14 / (10 / 1440)
    covered, per = [], []
    for pr in r["predictions"]:
        m = np.abs(t - pr["t_btjd"]) < T14 / 2
        ok = m.sum() >= 0.5 * exp_n
        d1, e1 = box_depth(f, dy, m) if m.any() else (np.nan, np.nan)
        per.append({"t": pr["t_btjd"], "n": int(m.sum()), "covered": bool(ok), "depth_ppm": d1 * 1e6, "err_ppm": e1 * 1e6})
        if ok:
            covered.append(pr["t_btjd"])
    intr = np.zeros(t.size, bool)
    for tc in covered:
        intr |= np.abs(t - tc) < T14 / 2
    d, e = box_depth(f, dy, intr)
    snr = d / e
    t0 = covered[0] if covered else r["predictions"][0]["t_btjd"]
    null = []
    for _ in range(2000):
        m = np.abs(phase_dist(t, P, t0 + rng.uniform(T14, P - T14))) < T14 / 2
        if m.sum() >= 3:
            dd, ee = box_depth(f, dy, m)
            null.append(dd / ee)
    null = np.array(null)
    pval = (np.sum(null >= snr) + 1) / (null.size + 1)
    expd = r["expected_depth_ppm"] * 1e-6
    if len(covered) < 2:
        verdict = "INCONCLUSIVE (fewer than 2 transits covered)"
    elif snr >= 3 and pval < 0.01:
        verdict = "PASS"
    elif snr < 1 and (expd - d) / e > 3:
        verdict = "FAIL"
    else:
        verdict = "INCONCLUSIVE"
    out[tic] = {"verdict": verdict, "depth_ppm": d * 1e6, "err_ppm": e * 1e6, "snr": snr, "p_value": float(pval),
                "null_max_snr": float(null.max()), "n_covered": len(covered), "n_predicted": len(r["predictions"]),
                "per_transit": per}
    print(f"\nTIC {tic}: {len(covered)}/{len(r['predictions'])} predicted transits covered; "
          f"depth at predicted times {d * 1e6:.0f} ± {e * 1e6:.0f} ppm (S/N {snr:.1f}; expected ~{r['expected_depth_ppm']}); "
          f"random-phase p = {pval:.4f} (null max S/N {null.max():.1f})  ->  {verdict}")
    for q in per:
        print(f"    t={q['t']:.4f}  n={q['n']:2d}  {'covered' if q['covered'] else 'gap    '}  depth {q['depth_ppm']:7.0f} ± {q['err_ppm']:4.0f} ppm")
json.dump(out, open(os.path.join(RESULTS, "preregistration_2026_result.json"), "w"), indent=1, default=float)
