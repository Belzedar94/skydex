"""Fit a limb-darkened transit model to one signal and compare the stellar density
implied by the transit shape with the catalogue density of the target star.

Usage: python fit_transit.py <TIC> [signal_number] [--steps 2500]
Writes results/deep/TIC<tic>_s<n>_fit.json and a figure results/deep/TIC<tic>_s<n>_fit.png
"""
import argparse
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ph import transitfit as tf  # noqa: E402
from ph.config import RESULTS, WORK  # noqa: E402
from ph.pipeline import STAR_DIR, _clean  # noqa: E402
from ph.search import phase_dist  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("tic", type=int)
ap.add_argument("signal", type=int, nargs="?", default=1)
ap.add_argument("--steps", type=int, default=2500)
args = ap.parse_args()

res = json.load(open(os.path.join(STAR_DIR, f"{args.tic}.json")))
sig = res["signals"][args.signal - 1]
d = np.load(os.path.join(STAR_DIR, f"{args.tic}.npz"))
star = pd.read_csv(os.path.join(WORK, "tic_d60_T11.5_dwarfs.csv")).set_index("ID").loc[args.tic]
rho_cat = 1.41 * star["mass"] / star["rad"] ** 3          # g/cm^3 (solar mean density 1.41)
rho_cat_err = rho_cat * np.hypot(0.05, 3 * (star.get("e_rad", 0.03 * star["rad"]) / star["rad"]))

P0, t00, D = sig["period"], sig["t0"], sig["duration_h"] / 24
t, f, dy, prod = d["t"], d["f"].astype(float), d["dy"].astype(float), d["prod"].astype(int)
cad = np.array([max(p["cadence_min"], 10.0) for p in res["products"]])[prod] / 1440.0
near = np.abs(phase_dist(t, P0, t00)) < max(2.5 * D, 0.2)
t, f, dy, cad = t[near], f[near], dy[near], cad[near]
# reference epoch near the weighted middle of the data: decorrelates T0 from P (best predictions)
t00 = t00 + np.round((np.average(t, weights=1 / dy ** 2) - t00) / P0) * P0
print(f"TIC {args.tic} s{args.signal}: fitting {t.size} points near {sig['n_transit_epochs']} transits; "
      f"catalogue density {rho_cat:.2f} ± {rho_cat_err:.2f} g/cm3")

aR0 = (tf.G_CGS * rho_cat * (P0 * 86400) ** 2 / (3 * np.pi)) ** (1 / 3)
p0 = np.array([P0, t00, np.sqrt(max(sig["depth_ppm"], 50) * 1e-6), np.log(aR0), 0.4, -9.0])
lp_args = (t, f, dy, cad, P0, t00)
nll = lambda th: -tf.log_prob(th, *lp_args) if np.isfinite(tf.log_prob(th, *lp_args)) else 1e25
best = p0
for b0 in (0.1, 0.4, 0.7, 0.85):
    trial = p0.copy(); trial[4] = b0
    r = minimize(nll, trial, method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-7, "fatol": 1e-3})
    if r.fun < nll(best):
        best = r.x
print("max-likelihood: k=%.4f b=%.2f a/R=%.1f" % (best[2], best[4], np.exp(best[3])))

chain = tf.ensemble_mcmc(tf.log_prob, best, lp_args, nwalkers=24, nsteps=args.steps)
flat = chain[args.steps // 2:].reshape(-1, chain.shape[-1])
P, t0, k, aR, b = flat[:, 0], flat[:, 1], flat[:, 2], np.exp(flat[:, 3]), flat[:, 4]
rho = tf.density_from_aR(aR, P)
rp = k * star["rad"] * 109.076
inc = np.degrees(np.arccos(b / aR))
t14 = P / np.pi * np.arcsin(np.sqrt(np.clip((1 + k) ** 2 - b ** 2, 0, None)) / aR / np.sin(np.radians(inc))) * 24


def q(x):
    lo, mid, hi = np.percentile(x, [16, 50, 84])
    return {"median": float(mid), "minus": float(mid - lo), "plus": float(hi - mid)}


out = {"tic": args.tic, "signal": args.signal, "n_points": int(t.size), "P": q(P), "t0_btjd": q(t0), "k": q(k), "b": q(b),
       "aR": q(aR), "inc_deg": q(inc), "T14_h": q(t14), "rp_earth": q(rp), "rho_transit": q(rho),
       "rho_catalog": [float(rho_cat), float(rho_cat_err)],
       "rho_ratio": q(rho / rho_cat),
       # where the catalogue density falls inside the transit-derived posterior (0.025-0.975 = consistent at 95%)
       "catalog_rho_quantile": float(np.mean(rho < rho_cat)),
       # how much of the posterior is compatible with a Sun-like or larger (less dense) host
       "frac_rho_below_1p5": float(np.mean(rho < 1.5))}
for key in ("P", "t0_btjd", "k", "b", "aR", "inc_deg", "T14_h", "rp_earth", "rho_transit", "rho_ratio"):
    v = out[key]
    print(f"  {key:12s} {v['median']:.6g}  +{v['plus']:.3g} / -{v['minus']:.3g}")
print(f"  catalogue rho {rho_cat:.2f} ± {rho_cat_err:.2f} sits at quantile {out['catalog_rho_quantile']:.2f} of the transit-derived "
      f"density posterior; P(rho < 1.5 g/cm3, i.e. a Sun-like or bigger host) = {out['frac_rho_below_1p5']:.3f}")

# figure: folded data + model, and density posterior vs catalogue
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from ph import plots  # noqa: E402,F401  (sets the shared style)

med = np.median(flat, axis=0)
x = phase_dist(t, med[0], med[1]) * 24
o = np.argsort(x)
fig, axs = plt.subplots(1, 2, figsize=(12, 4.2), gridspec_kw={"width_ratios": [1.6, 1]})
ax = axs[0]
ax.plot(x, (f - 1) * 1e6, ".", ms=2, color=plots.RAW, alpha=0.7, rasterized=True)
c, m, e = plots.binned(x, f, 1 / dy ** 2, np.linspace(x.min(), x.max(), 40))
ax.errorbar(c, (m - 1) * 1e6, e * 1e6, fmt="o", ms=4.5, color=plots.BLUE, mec=plots.SURFACE, mew=0.8, elinewidth=0.9, label="binned data")
tt = np.linspace(x.min(), x.max(), 800) / 24 + med[1]
ax.plot((tt - med[1]) * 24, (tf.model(tt, med[0], med[1], med[2], np.exp(med[3]), med[4], np.full(tt.size, 10 / 1440)) - 1) * 1e6,
        color=plots.ORANGE, lw=1.6, label="transit model (10-min exposures)")
ax.set_xlabel("hours from mid-transit"); ax.set_ylabel("brightness change (ppm)")
ax.set_title(f"TIC {args.tic}: limb-darkened fit, Rp = {out['rp_earth']['median']:.2f} Earth radii")
lim = np.percentile((f - 1) * 1e6, [1, 99]); ax.set_ylim(lim[0] * 1.3, lim[1] * 1.3); ax.legend(loc="lower left")
ax = axs[1]
ax.hist(rho, bins=60, color=plots.BLUE, alpha=0.85, label="from transit shape")
ax.axvspan(rho_cat - rho_cat_err, rho_cat + rho_cat_err, color=plots.ORANGE, alpha=0.25, lw=0, label="catalogue star ±1σ")
ax.axvline(rho_cat, color=plots.ORANGE, lw=1.5)
ax.set_xlabel("stellar density (g/cm³)"); ax.set_ylabel("posterior samples"); ax.set_yticks([])
ax.set_title("Is the dip on this star? Density check")
ax.legend(loc="upper right")
ax.set_xlim(0, np.percentile(rho, 99.5) * 1.1)
# predicted future transit times from the posterior (handles the P-T0 covariance exactly)
now_btjd = 4322.5
n = np.arange(np.ceil((now_btjd - np.median(t0)) / np.median(P)), np.ceil((now_btjd - np.median(t0)) / np.median(P)) + 45)
pred = t0[:, None] + n[None, :] * P[:, None]
from astropy.time import Time  # noqa: E402
out["predictions"] = [{"bjd_tdb": float(np.median(c) + 2457000), "utc": Time(np.median(c) + 2457000, format="jd", scale="tdb").utc.iso[:16],
                       "sigma_min": float(np.std(c) * 1440)} for c in pred.T]
print("  next predicted transits:", "; ".join(f"{p['utc']} ±{p['sigma_min']:.0f} min" for p in out["predictions"][:3]))
os.makedirs(os.path.join(RESULTS, "deep"), exist_ok=True)
fig.tight_layout()
fig.savefig(os.path.join(RESULTS, "deep", f"TIC{args.tic}_s{args.signal}_fit.png"), dpi=110)
with open(os.path.join(RESULTS, "deep", f"TIC{args.tic}_s{args.signal}_fit.json"), "w") as fh:
    json.dump(_clean(out), fh, indent=1)
