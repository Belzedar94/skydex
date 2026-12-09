"""Giant mass from numax (+ L, Teff) and the implied dark-companion mass.
Usage: python -I 06_mass.py NUMAX_JSON OUTDIR
NUMAX_JSON: {"numax_samples_file": path to .npy of numax posterior samples} or {"numax": [lo16, med, hi84]}.
Scaling relations: numax_sun = 3090 uHz, dnu_sun = 135.1 uHz, Teff_sun = 5772 K.
M = (numax/numax_sun) (L/Lsun) (Teff/Teff_sun)^-3.5  (equivalent to M = numax R^2 Teff^0.5 with R from L, Teff).
Companion: M2^3/(M1+M2)^2 = fMa, fMa = 0.935 (0.880-0.995), lognormal sigma 0.061 (3-sigma low 0.778)."""
import sys, os, json
import numpy as np
from scipy.optimize import brentq

N = 400_000
rng = np.random.default_rng(20261205)
cfg = json.load(open(sys.argv[1])); OUT = sys.argv[2]

if "numax_samples_file" in cfg:
    s = np.load(cfg["numax_samples_file"]); numax = rng.choice(s, N)
else:
    lo, med, hi = cfg["numax"]
    z = rng.normal(size=N)
    numax = np.where(z < 0, med + z * (med - lo), med + z * (hi - med))
numax = np.clip(numax, 0.5, 20)

# Teff and L: SED fit gives L rising with Teff (764/792/848 Lsun at 4250/4300/4400 K -> L ~ Teff^3.0);
# the BC_G route gives 930-990 Lsun. Adopt L(4300 K) lognormal median 870 Lsun, sigma_ln 0.10
# (covers 790-960 at 1 sigma, includes the 1.8% parallax error), Teff ~ N(4330, 100) K.
teff = rng.normal(4330, 100, N)
L = 870 * np.exp(rng.normal(0, 0.10, N)) * (teff / 4300) ** 3.0
M1 = (numax / 3090.0) * L * (teff / 5772.0) ** -3.5
R = np.sqrt(L) * (teff / 5772.0) ** -2

# scaling-relation systematic for luminous giants (numax relation; ~10-20%): applied as a separate factor
syst = np.exp(rng.normal(0, 0.15, N))
M1s = M1 * syst

fMa = 0.935 * np.exp(rng.normal(0, 0.061, N))

def m2_of(m1, f):
    # solve M2^3 - f (M1+M2)^2 = 0 ; vectorised Newton from a good start
    m2 = np.cbrt(f * (m1 + 2.5) ** 2)
    for _ in range(50):
        g = m2 ** 3 - f * (m1 + m2) ** 2
        dg = 3 * m2 ** 2 - 2 * f * (m1 + m2)
        m2 = m2 - g / dg
    return m2

def pct(a, qs=(0.135, 2.275, 16, 50, 84, 97.725, 99.865)):
    return {str(q): float(v) for q, v in zip(qs, np.percentile(a, qs))}

res = {"inputs": {"numax": pct(numax), "L": pct(L), "Teff": pct(teff), "R": pct(R)},
       "M1_stat": pct(M1), "M1_with_15pct_syst": pct(M1s)}
for key, m1 in (("stat", M1), ("with_syst", M1s)):
    m2 = m2_of(m1, fMa)
    res[f"M2_{key}"] = pct(m2)
    res[f"P(M2>2.35)_{key}"] = float(np.mean(m2 > 2.35))
    res[f"P(M2>2.30)_{key}"] = float(np.mean(m2 > 2.30))
    res[f"P(M1>1.7)_{key}"] = float(np.mean(m1 > 1.7))
# sanity checks against evidence.md table (M1 fixed)
res["check_M2_at_fixed_M1"] = {str(m): pct(m2_of(np.full(N, m), fMa), (0.135, 16, 50, 84)) for m in (1.5, 1.7, 2.05, 3.29)}
json.dump(res, open(os.path.join(OUT, "mass.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
