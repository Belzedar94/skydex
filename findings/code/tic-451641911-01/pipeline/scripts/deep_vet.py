"""Second-stage vetting of one signal: held-out-year predictions, an independent
pipeline's photometry, centroid motion, and nearby Gaia stars.

Usage: python deep_vet.py <TIC> [signal_number]
Writes results/deep/TIC<tic>_s<n>.json and prints a readable summary.
"""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ph import deep  # noqa: E402
from ph.config import RESULTS, WORK  # noqa: E402
from ph.pipeline import STAR_DIR, _clean  # noqa: E402

tic = int(sys.argv[1])
k = int(sys.argv[2]) if len(sys.argv) > 2 else 1
with open(os.path.join(STAR_DIR, f"{tic}.json")) as fh:
    res = json.load(fh)
sig = res["signals"][k - 1]
lcd = dict(np.load(os.path.join(STAR_DIR, f"{tic}.npz")))
star = pd.read_csv(os.path.join(WORK, "tic_d60_T11.5_dwarfs.csv")).set_index("ID").loc[tic]
sectors = sorted({p["sector"] for p in res["products"]})
print(f"TIC {tic} signal {k}: P={sig['period']:.5f} d, depth {sig['depth_ppm']:.0f}±{sig['depth_err_ppm']:.0f} ppm, "
      f"dur {sig['duration_h']:.2f} h, S/N {sig['snr_red']:.1f}; sectors {sectors}")

out = {"tic": tic, "signal": k, "period": sig["period"], "t0": sig["t0"], "depth_ppm": sig["depth_ppm"]}

print("\n1) Leak-free held-out tests (blind search of the training years only; prediction tested on the rest):")
out["holdout_blind"] = deep.holdout_blind(lcd, res["products"], sig)
year = {int(s_): int(np.floor(2014.0 + (lcd["t"][lcd["season"] == s_].min() + 2457000 - 2456658.5) / 365.25))
        for s_ in np.unique(lcd["season"])}
for h in out["holdout_blind"]:
    label = (f"hide {year[h['season']]}" if h["mode"] == "hide-one" else f"discover in {year[h['season']]} only")
    top = f"training top peak {h.get('train_top_period', float('nan')):.4f} d (SDE {h.get('train_top_sde', float('nan')):.1f})"
    if h.get("status") == "tested":
        print(f"   {label:24s}: {top}; predicted-time depth {h['depth_ppm']:5.0f} ± {h['err_ppm']:4.0f} ppm "
              f"(S/N {h['snr']:4.1f}, {h['n_in']} pts), random-phase p = {h['p_value']:.4f}")
    else:
        print(f"   {label:24s}: {top}; {h.get('status')}")

print("\n2) Independent reductions of the same pixels (TESS-SPOC vs MIT QLP; tests processing, not the sky):")
out["pipelines"] = deep.pipeline_crosscheck(tic, sig, sectors)
for r in out["pipelines"]:
    print(f"   S{r['sector']:3d} {r['prov']:9s}: {r['depth_ppm']:6.0f} ± {r['err_ppm']:4.0f} ppm  ({r['n_in']} in-transit points)")
for prov in ("TESS-SPOC", "QLP"):
    rr = [r for r in out["pipelines"] if r["prov"] == prov and r["n_in"] > 0]
    if rr:
        w = np.array([1 / r["err_ppm"] ** 2 for r in rr])
        d = np.array([r["depth_ppm"] for r in rr])
        print(f"   combined {prov:9s}: {np.sum(w * d) / np.sum(w):6.0f} ± {1 / np.sqrt(np.sum(w)):4.0f} ppm")

print("\n3) Centroid shift during transit (TESS-SPOC):")
out["centroid"] = deep.centroid_test(tic, sig, sectors)
for c in out["centroid"]:
    print(f"   S{c['sector']:3d}: dx {c['dx_arcsec']:+.3f}±{c['ex']:.3f}\"  dy {c['dy_arcsec']:+.3f}±{c['ey']:.3f}\"  ({c['sigma']:.1f} sigma)")

print("\n4) Gaia DR3 neighbours within 150\" (could any of them fake the dip?):")
try:
    tab = deep.gaia_neighbours(star["ra"], star["dec"])
    # identify the target by its Gaia ID from the TIC (it may have moved several arcsec since J2000)
    ids = np.array(tab["source_id"], dtype=np.int64)
    gaia_id = int(star["GAIA"]) if star.get("GAIA") == star.get("GAIA") else -1
    it = np.where(ids == gaia_id)[0]
    if not it.size:  # fall back: brightest source within 10"
        near = np.where(np.array(tab["sep"]) < 10)[0]
        it = near[np.argsort(np.array(tab["phot_g_mean_mag"])[near])][:1]
    tg = float(tab["phot_g_mean_mag"][it[0]]) if it.size else None
    out["target_G"] = tg
    out["target_ruwe"] = float(tab["ruwe"][it[0]]) if it.size else None
    print(f"   target: Gaia DR3 {ids[it[0]] if it.size else '?'}  G = {tg}  RUWE = {out['target_ruwe']}"
          "  (RUWE > 1.4 hints at an unresolved companion)")
    nb = tab[[i for i in range(len(tab)) if i not in set(it.tolist())]]
    nb["sep"] = np.array(nb["sep"]) + 0.0
    out["neighbours"] = deep.blend_budget(nb, sig["depth_ppm"], tg)
    possible = [n for n in out["neighbours"] if n["depth_needed"] < 1.0]
    print(f"   target G = {tg}; {len(out['neighbours'])} neighbours; {len(possible)} bright enough to mimic the dip:")
    for n in sorted(possible, key=lambda n: n["sep_arcsec"])[:12]:
        print(f"     sep {n['sep_arcsec']:6.1f}\"  G {n['G']:5.2f} (dG {n['dG']:+.2f})  would need a {n['depth_needed'] * 100:5.1f}% deep eclipse")
except Exception as e:
    print("   Gaia query failed:", e)

os.makedirs(os.path.join(RESULTS, "deep"), exist_ok=True)
with open(os.path.join(RESULTS, "deep", f"TIC{tic}_s{k}.json"), "w") as fh:
    json.dump(_clean(out), fh, indent=1)
