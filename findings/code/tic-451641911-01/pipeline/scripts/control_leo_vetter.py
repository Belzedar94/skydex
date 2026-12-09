import sys, json, io, contextlib, numpy as np, pandas as pd, warnings
import os
PROJECT = os.environ.get("PLANET_HUNT_PROJECT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(os.environ.get("PLANET_HUNT_ROOT", os.path.join(os.path.expanduser("~"), "planet-hunt")), "work")
warnings.filterwarnings("ignore")
sys.path.insert(0, PROJECT)
from leo_vetter.main import TCELightCurve
from leo_vetter.stellar import quadratic_ldc
import leo_vetter.thresholds as T
ALL = ["weak","invalid_transits","bad_shape","non_unique","chases","dmm","single_event","bad_fit","sinusoidal",
       "unphysical_duration","asymmetric","chi","data_gapped","odd_even","vshaped","large","secondary"]
tic_tab = pd.read_csv(WORK + "/tic_d60_T11.5_dwarfs.csv").set_index("ID")
for tic, k, why in ((301092256, 2, "dips at sector starts"), (174326589, 1, "blended binary (centroid shift)"),
                    (308121792, 1, "dip absent in 2019"), (117008676, 1, "failed hold-out, RUWE 28")):
    sig = json.load(open(WORK + f"/stars/{tic}.json"))["signals"][k - 1]
    s = tic_tab.loc[tic]; u1, u2 = quadratic_ldc(s.Teff if s.Teff == s.Teff else 3500, s.logg if s.logg == s.logg else 4.8)
    star = {"tic": tic, "rad": s.rad, "e_rad": s.e_rad, "mass": s.mass, "e_mass": 0.02, "rho": s.rho, "e_rho": 0.1 * s.rho,
            "Teff": s.Teff, "e_Teff": s.e_Teff, "logg": s.logg, "u1": u1, "u2": u2}
    z = np.load(WORK + f"/stars/{tic}.npz")
    tce = TCELightCurve(tic, z["t"], z["raw"].astype(float), z["f"].astype(float), z["dy"].astype(float),
                        sig["period"], sig["t0"], sig["duration_h"] / 24)
    with contextlib.redirect_stdout(io.StringIO()):
        tce.compute_flux_metrics(star, verbose=False)
    failed = [n for n in ALL if getattr(T, n)(tce.metrics, T._default_thresholds)[0]]
    print(f"REJECTED-BY-US TIC {tic} ({why}): LEO-Vetter {'PASSES ALL' if not failed else 'FLAGS: ' + ', '.join(failed)}")
