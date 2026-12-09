"""Write plot-ready CSVs for the Skydex handover from committed files and the cached Gaia DR4 epoch astrometry.
Usage: python -I plotdata.py REPO CACHE OUTDIR"""
import sys, json, csv, importlib.util
from pathlib import Path
import numpy as np
repo, cache, out = map(Path, sys.argv[1:4])
hd = repo / "docs/projects/searches/gaia-dr4-dormant-v1/sprint/hd241325"
spec = importlib.util.spec_from_file_location("eafit", hd.parent / "rebuild/code/eafit.py")
eafit = importlib.util.module_from_spec(spec); spec.loader.exec_module(eafit)
kn = json.load(open(hd / "key-numbers.json"))
g = kn["gaia_orbit"]; ff = kn["epoch_rv"]["free_fit"]

def kepE(M, e):
    E = np.array(M, float)
    for _ in range(60):
        E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    return E
def rv(t_rel, P, e, om, Tp, K, gam):
    M = np.mod(2*np.pi*(t_rel - Tp)/P, 2*np.pi); E = kepE(M, e)
    nu = 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2)); w = np.radians(om)
    return gam + K*(np.cos(nu + w) + e*np.cos(w))

JD2010 = 2455197.5
# --- epoch RVs (copied from committed epoch-rvs.csv)
rows = list(csv.DictReader(open(hd / "epoch-rvs.csv")))
with open(out / "plot-epoch-rv.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["transit_id", "t_days_from_J2010_TCB", "JD_TCB", "rv_kms", "rv_err_kms"])
    for r in rows:
        t = float(r["obs_time_rv_days_from_2010"])
        w.writerow([r["transit_id"], f"{t:.6f}", f"{JD2010+t:.6f}", r["radial_velocity_kms"], r["radial_velocity_error_kms"]])
# --- model RV curves
t = np.arange(1800.0, 3700.0 + 1e-9, 2.0)
gaia_a = rv(t - 2738.5, g["period"], g["eccentricity"], g["arg_periastron"], g["t_periastron"], g["semi_amplitude_primary"], g["center_of_mass_velocity"])
gaia_b = rv(t - 2739.375, g["period"], g["eccentricity"], g["arg_periastron"], g["t_periastron"], g["semi_amplitude_primary"], g["center_of_mass_velocity"])
free = rv(t - 2738.5, ff["P"], ff["e"], ff["omega"], ff["Tp_rel_J2017.5"], ff["K1"], ff["gamma"])
with open(out / "plot-model-rv.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["t_days_from_J2010_TCB", "JD_TCB", "rv_gaia_dr4_orbit_kms_ref2738p5", "rv_gaia_dr4_orbit_kms_ref2739p375", "rv_our_free_fit_kms"])
    for i in range(len(t)):
        w.writerow([f"{t[i]:.1f}", f"{JD2010+t[i]:.3f}", f"{gaia_a[i]:.4f}", f"{gaia_b[i]:.4f}", f"{free[i]:.4f}"])
# check against committed model column
cm = np.array([float(r["gaia_orbit_model_kms"]) for r in rows])
tt = np.array([float(r["obs_time_rv_days_from_2010"]) for r in rows])
chk = rv(tt - 2738.5, g["period"], g["eccentricity"], g["arg_periastron"], g["t_periastron"], g["semi_amplitude_primary"], g["center_of_mass_velocity"])
chk2 = rv(tt - 2739.375, g["period"], g["eccentricity"], g["arg_periastron"], g["t_periastron"], g["semi_amplitude_primary"], g["center_of_mass_velocity"])
obs = np.array([float(r["radial_velocity_kms"]) for r in rows]); err = np.array([float(r["radial_velocity_error_kms"]) for r in rows])
print("max |committed model - recomputed (2738.5)| =", np.max(np.abs(cm - chk)))
print("Gaia-orbit chi2 ref2738.5 =", np.sum(((obs-chk)/err)**2), " ref2739.375 =", np.sum(((obs-chk2)/err)**2),
      " rms:", np.sqrt(np.mean((obs-chk)**2)), np.sqrt(np.mean((obs-chk2)**2)))
# --- epoch astrometry: per-transit along-scan orbit signal (linear 5-param part removed)
dd = eafit.transits(eafit.read_rows(str(cache / "EPOCH_ASTROMETRY_180549365585406848.zip"), str(kn["source_id"])))
P, e, Tp = g["period"], g["eccentricity"], g["t_periastron"]
Pf, ef, Tf, _ = eafit.refine(dd, P, max(e, 0.05), Tp, 0.06)
pp, rr, sj, m2l, _ = eafit.full_orbit_fit(dd, Pf, ef, Tf)
Pf, ef, Tf, _ = eafit.refine(dd, Pf, ef, Tf, sj)
pp, rr, sj, m2l, _ = eafit.full_orbit_fit(dd, Pf, ef, Tf)
lin = eafit.lin_basis(dd) @ pp[:5]
mod = eafit.orbit_basis(dd, Pf, ef, Tf) @ pp[5:9]
a0, inc, om, Om = eafit.campbell(*pp[5:9])
tday = dd["t"]*365.25
with open(out / "plot-epoch-astrometry.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["transit_id", "t_days_from_J2017p5_TCB_bary", "JD_TCB", "scan_pos_angle_sin", "scan_pos_angle_cos", "al_orbit_signal_mas", "al_err_formal_mas", "al_err_with_jitter_mas", "al_model_our_fit_mas", "n_ccd_used"])
    for i in range(len(tday)):
        w.writerow([dd["tid"][i], f"{tday[i]:.5f}", f"{JD2010 + 2739.375 + tday[i]:.5f}", f"{dd['sin'][i]:.6f}", f"{dd['cos'][i]:.6f}",
                    f"{dd['w'][i]-lin[i]:.5f}", f"{dd['sig'][i]:.5f}", f"{np.sqrt(dd['sig'][i]**2+sj**2):.5f}", f"{mod[i]:.5f}", int(dd["nccd"][i])])
res = (dd["w"] - lin - mod)
print(json.dumps({"N_transits": len(tday), "N_ccd_used": int(dd["nccd"].sum()), "P": Pf, "e": ef, "T0": Tf, "a0": a0, "inc": inc,
                  "plx": pp[2], "jitter": sj, "chi2_with_jitter": float(np.sum(res**2/(dd['sig']**2+sj**2))), "n_params": 13}, indent=1))
