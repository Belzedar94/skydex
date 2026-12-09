import sys, json, io, contextlib, numpy as np, pandas as pd, warnings
import os
PROJECT = os.environ.get("PLANET_HUNT_PROJECT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(os.environ.get("PLANET_HUNT_ROOT", os.path.join(os.path.expanduser("~"), "planet-hunt")), "work")
warnings.filterwarnings("ignore")
sys.path.insert(0, PROJECT)
from ph import lc                                   # our own biweight detrender (numpy only)
from leo_vetter.main import TCELightCurve
from leo_vetter.stellar import quadratic_ldc
from leo_vetter.thresholds import check_thresholds
TESTS_FA = ["weak","invalid_transits","bad_shape","non_unique","chases","dmm","single_event","bad_fit","sinusoidal",
            "unphysical_duration","asymmetric","chi","data_gapped"]
TESTS_FP = ["odd_even","vshaped","large","secondary"]
import leo_vetter.thresholds as T
tic_tab = pd.read_csv(WORK + "/tic_d60_T11.5_dwarfs.csv").set_index("ID")
out = {}
for tic in (451641911, 26432942):
    fit = json.load(open(PROJECT + f"/results/deep/TIC{tic}_s1_fit.json"))
    P, T0, D = fit["P"]["median"], fit["t0_btjd"]["median"], fit["T14_h"]["median"] / 24
    s = tic_tab.loc[tic]
    u1, u2 = quadratic_ldc(s.Teff, s.logg)
    star = {"tic": tic, "rad": s.rad, "e_rad": s.e_rad, "mass": s.mass, "e_mass": 0.02, "rho": s.rho, "e_rho": 0.1 * s.rho,
            "Teff": s.Teff, "e_Teff": s.e_Teff, "logg": s.logg, "u1": u1, "u2": u2}
    z = np.load(WORK + f"/stars/{tic}.npz")
    t, raw, prod = z["t"], z["raw"].astype(float), z["prod"]
    ph = (t - T0 + 0.5 * P) % P - 0.5 * P
    intr = np.abs(ph) < 0.75 * D
    for label, w, mask in (("0.5 d", 0.5, False), ("0.75 d (survey)", 0.75, False), ("1.0 d", 1.0, False), ("0.75 d, transits masked", 0.75, True)):
        trend = np.empty_like(raw)
        for k in np.unique(prod):
            m = prod == k
            if mask:   # fit the trend without in-transit points, interpolate across them
                mm = m & ~intr
                tr = lc.biweight_trend(t[mm], raw[mm], window=w)
                trend[m] = np.interp(t[m], t[mm], tr)
            else:
                trend[m] = lc.biweight_trend(t[m], raw[m], window=w)
        f = raw / trend
        err = np.empty_like(f)
        for k in np.unique(prod):
            m = prod == k; err[m] = lc.robust_std(f[m & ~intr])
        tce = TCELightCurve(tic, t, raw, f, err, P, T0, D)
        with contextlib.redirect_stdout(io.StringIO()):
            tce.compute_flux_metrics(star, verbose=False)
        failed = [n for n in TESTS_FA + TESTS_FP if getattr(T, n)(tce.metrics, T._default_thresholds)[0]]
        msgs = [getattr(T, n)(tce.metrics, T._default_thresholds)[1] for n in failed]
        out.setdefault(tic, {})[label] = {"MES": float(tce.metrics.get("MES", np.nan)), "failed": failed}
        print(f"TIC {tic} | detrend {label:24s} | MES {tce.metrics.get('MES', float('nan')):5.1f} | "
              + ("PASSES ALL 17" if not failed else "flags: " + "; ".join(m.strip() for m in msgs)), flush=True)
json.dump(out, open(PROJECT + "/results/deep/leo_vetter.json", "w"), indent=1, default=str)
