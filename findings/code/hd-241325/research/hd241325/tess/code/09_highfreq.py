"""Search for coherent high-frequency signals (e.g. delta Scuti pulsation from a hidden A/F companion)
in the unbinned 200-s TESS-SPOC PDCSAP and 10-min QLP SAP light curves.
Usage: python -I 09_highfreq.py DATADIR OUTDIR"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from astropy.timeseries import LombScargle
import lcio, psd as P
D, OUT = sys.argv[1], sys.argv[2]
res = {}
def amp_spec(t, f, fmin, fmax):
    f = P.detrend_poly(t, f, 2)
    k = lcio.sigma_clip(t, f, 5, 0.5); t, f = t[k], f[k]
    T = (t.max() - t.min()) * P.DAY
    nu = np.arange(fmin, fmax, 0.2e6 / T)
    p = LombScargle(t * P.DAY, f, fit_mean=True, center_data=True, normalization="psd").power(nu * 1e-6)
    amp = np.sqrt(4 * p / len(t))
    return nu, amp
for name, ls, fmax in (("SPOC PDCSAP 200s", lcio.load_spoc(D, "PDCSAP_FLUX"), 2400.0), ("QLP SAP 10min", lcio.load_qlp(D, "SAP_FLUX"), 800.0)):
    for s, (t, f, _) in sorted(ls.items()):
        if s in (19, 1751): continue
        if name.startswith("QLP") and s not in (43, 44): continue
        nu, a = amp_spec(t, f, 30.0, fmax)
        # local noise: running median over +-25 uHz (removes the granulation red-noise slope)
        w = int(25.0 / (nu[1] - nu[0]))
        loc = np.array([np.median(a[max(0, i - w): i + w]) for i in range(0, len(a), 10)])
        loc = np.interp(np.arange(len(a)), np.arange(0, len(a), 10), loc)
        sn = a / loc
        m = nu > 50
        j = np.argmax(sn * m)
        res[f"{name} S{s}"] = {"max_SN_above_50uHz": float(sn[j]), "at_uHz": float(nu[j]), "amp_ppm": float(a[j]),
                               "median_amp_ppm_50_plus": float(np.median(a[m])),
                               "amp_99.9pct_ppm": float(np.percentile(a[m], 99.9))}
json.dump(res, open(os.path.join(OUT, "highfreq.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
