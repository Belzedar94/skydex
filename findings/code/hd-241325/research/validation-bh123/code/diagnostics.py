#!/usr/bin/env python3
"""Post-hoc diagnostics, added after the pre-registered run (not part of the pass criteria).

Usage: python -I diagnostics.py --raw RAW_DIR [--hd241325-rv ZIP] [--out OUT_DIR]

1. How many epoch-RV rows carry rv_validity_flag = false. reproduce.py reads every row, because the data
   server is queried with VALID_DATA=false and the script applies no flag.
2. The effect of reproduce.py's stale J2017.5 offset (2738.5 d instead of 2739.375 d): Gaia's catalogue
   orbit (bh_two_body_orbit) is evaluated at the epoch-RV times with both values.
3. K1 with the orbit shape fixed to Gaia's bh_two_body_orbit, fitted on valid epochs only and on all epochs.
Uses reproduce.rv_model / reproduce.zip_csv_rows unchanged.
"""
import argparse
import csv
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SPRINT = HERE.parents[1]
spec = importlib.util.spec_from_file_location("reproduce", SPRINT / "hd241325" / "reproduce.py")
rep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rep)

OBJ = {"BH1": 4373465352415301632, "BH2": 5870569352746779008, "BH3": 4318465066420528000}


def fnum(r, k):
    v = r.get(k, "")
    return float(v) if v not in ("", None, "null", "NaN") else float("nan")


def k_fit(t, v, s, shape):
    P, e, om, Tp = shape
    u = rep.rv_model(t, P, e, om, Tp, 1.0, 0.0)
    A = np.column_stack([u, np.ones_like(u)]) / s[:, None]
    sol, *_ = np.linalg.lstsq(A, v / s, rcond=None)
    cov = np.linalg.inv(A.T @ A)
    chi2 = float(np.sum((v / s - A @ sol) ** 2))
    scale = max(1.0, chi2 / max(len(t) - 2, 1))
    return {"K1": float(sol[0]), "K1_err": float(np.sqrt(cov[0, 0] * scale)), "gamma": float(sol[1]), "chi2": chi2, "n": int(len(t))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--hd241325-rv", default=None)
    ap.add_argument("--out", default=str(HERE.parent))
    a = ap.parse_args()
    out = {}
    res = json.loads((Path(a.out) / "results.json").read_text())
    for name, sid in OBJ.items():
        rows = rep.zip_csv_rows(Path(a.raw) / f"EPOCH_PARAMETERS_RVS_SINGLE_{sid}.zip")
        valid = np.array([r["rv_validity_flag"].strip().lower() == "true" for r in rows])
        t0 = np.array([fnum(r, "obs_time_rv") for r in rows])
        v = np.array([fnum(r, "radial_velocity") for r in rows])
        s = np.array([fnum(r, "radial_velocity_error") for r in rows])
        g = res[name]["gaia_bh_two_body_orbit"]
        gp = [float(g[k]) for k in ("period", "eccentricity", "arg_periastron")]
        Tp = res[name]["reproduce_main"]["gaia_orbit_used"]["t_periastron"]
        K = float(g["semi_amplitude_primary"])
        gam = res[name]["reproduce_main"]["gaia_orbit_used"]["center_of_mass_velocity"]
        d = {"n_rows": int(len(rows)), "n_valid": int(valid.sum()),
             "invalid_rv_values_kms": [float(x) for x in v[~valid]]}
        for off in (2738.5, 2739.375):
            t = t0 - off
            r_all = v - rep.rv_model(t, gp[0], gp[1], gp[2], Tp, K, gam)
            d[f"gaia_orbit_rms_all_kms_offset_{off}"] = float(np.sqrt(np.mean(r_all ** 2)))
            d[f"gaia_orbit_rms_valid_kms_offset_{off}"] = float(np.sqrt(np.mean(r_all[valid] ** 2)))
            d[f"gaia_orbit_chi2_valid_offset_{off}"] = float(np.sum((r_all[valid] / s[valid]) ** 2))
            d[f"K1_gaia_shape_valid_offset_{off}"] = k_fit(t[valid], v[valid], s[valid], gp + [Tp])
            d[f"K1_gaia_shape_all_offset_{off}"] = k_fit(t, v, s, gp + [Tp])
        out[name] = d
    if a.hd241325_rv:
        rows = rep.zip_csv_rows(Path(a.hd241325_rv))
        out["HD241325"] = {"n_rows": len(rows),
                           "n_valid": sum(r["rv_validity_flag"].strip().lower() == "true" for r in rows)}
    (Path(a.out) / "diagnostics.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
