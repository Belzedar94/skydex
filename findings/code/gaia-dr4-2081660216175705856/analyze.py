#!/usr/bin/env python3
"""Refit the two-eclipse model to the ZTF DR24 light curves in lightcurve.csv.
Usage: python3 analyze.py   (needs numpy, pandas, scipy)"""
import json, pathlib
import numpy as np, pandas as pd
from scipy.optimize import curve_fit
here = pathlib.Path(__file__).resolve().parent
d = pd.read_csv(here / "lightcurve.csv")
def model(t, b, P, T0, A1, w1, A2, w2, ph2):
    """Two Gaussian dips; eclipse 1 (deeper) at T0, eclipse 2 at phase ph2."""
    x = ((t - T0) / P + .5) % 1 - .5
    y = ((t - T0) / P - ph2 + .5) % 1 - .5
    return b + A1*np.exp(-.5*(x*P/w1)**2) + A2*np.exp(-.5*(y*P/w2)**2)
out = {}
for band in ("r", "g"):
    q = d[(d.band == band) & (d.field == 767)]
    p, c = curve_fit(model, q.hjd, q.mag, sigma=q.magerr, absolute_sigma=True, maxfev=40000,
                     p0=[q.mag.median(), 5.62197, 2459501.152, .48, .05, .22, .05, .5])
    chi = (((q.mag - model(q.hjd, *p)) / q.magerr)**2).sum() / (len(q) - 8)
    out[band] = dict(n=len(q), chi2_red=round(float(chi), 3), **{k: [float(v), float(e)] for k, v, e in
        zip("base_mag period_d T0_hjd depth1 sigma1_d depth2 sigma2_d phase2".split(), p, np.sqrt(np.diag(c)))})
# Scrambled-time control: concentration of fade times at the best trial frequency
q = d[(d.band == "r") & (d.field == 767)]
t = q.hjd.values - 2459500; med = q.mag.median(); fade = (q.mag - med > .12).values
F = np.arange(.1, 6, 1/(2900*8))
def peak(x):
    best = (0, 0)
    for i in range(0, len(F), 10000):
        a = 2*np.pi*np.outer(F[i:i+10000], x); z = np.hypot(np.cos(a).sum(1), np.sin(a).sum(1))/len(x)
        if z.max() > best[0]: best = (float(z.max()), float(F[i + z.argmax()]))
    return best
rng = np.random.default_rng(3)
out["control"] = dict(n_fades=int(fade.sum()), n_nights=len(set(np.floor(q.hjd[fade]))), real=peak(t[fade])[0],
    trial_period_d=1/peak(t[fade])[1], max_of_100_scrambles=max(peak(rng.choice(t, fade.sum(), replace=False))[0] for _ in range(100)))
P, T0 = out["r"]["period_d"][0], out["r"]["T0_hjd"][0]
g = d[(d.band == "g") & (d.field == 767)]; ph = ((g.hjd - T0)/P) % .5; ph = np.minimum(ph, .5-ph)*P
out["g_heldout"] = dict(n_in=int((ph < .06).sum()), mean_in=float((g.mag - g.mag.median())[ph < .06].mean()),
    n_out=int((ph > .16).sum()), mean_out=float((g.mag - g.mag.median())[ph > .16].mean()))
(here / "results.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
