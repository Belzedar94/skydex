#!/usr/bin/env python3
"""Validation: run the HD 241325 fitting code, unchanged, on Gaia BH1, BH2 and BH3.

Usage (isolated interpreter; downloaded files are data only):

    python -I run_bh123.py --raw RAW_DIR --work WORK_DIR [--out OUT_DIR] [--nboot 200] [--only BH1]

RAW_DIR holds the data-server zips, named <RETRIEVAL_TYPE>_<source_id>.zip, for EPOCH_ASTROMETRY,
EPOCH_PARAMETERS_RVS_SINGLE and EPOCH_PHOTOMETRY. WORK_DIR (outside Git) receives the per-object
reproduce.py cache and its key-numbers.json. OUT_DIR (default: the folder above this script) receives
results.json and the per-object CSVs.

This is a thin wrapper. It imports, by explicit path:
  * sprint/rebuild/code/eafit.py         blind period search, orbit fit, bootstrap (run_one.py's sequence)
  * sprint/hd241325/reproduce.py         main() is run as is, per object, for the catalogue-orbit masses,
                                         the epoch-RV fits and the refine-from-Gaia's-start astrometric fit;
                                         solve_m2(), summ(), rv_model() and thiele_innes() are reused below.
Neither file is modified. The only changes are module-level substitutions made before reproduce.main()
runs; each is listed in ADAPTATIONS and in the README.
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SPRINT = HERE.parents[1]
EAFIT_PATH = SPRINT / "rebuild" / "code" / "eafit.py"
REPRO_PATH = SPRINT / "hd241325" / "reproduce.py"
J2017p5_JD = 2457936.875
J2010_JD = 2455197.5


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod  # reproduce.main() does `import eafit`; it then gets this same module
    spec.loader.exec_module(mod)
    return mod


eafit = load("eafit", EAFIT_PATH)
rep = load("reproduce", REPRO_PATH)
ORIG_TAP = rep.tap

# Published values, checked against the papers' tables (arXiv full text, 9 Dec 2026). (value, 1-sigma)
OBJECTS = {
    "BH1": dict(
        sid=4373465352415301632, ra=262.17120727595824, dec=-0.5810919626714084,
        ref="El-Badry et al. 2023, MNRAS 518, 1057 (arXiv:2209.06833), Table 1, 'astrometry + RVs' block",
        pub=dict(P=(185.59, 0.05), e=(0.451, 0.005), inc=(126.6, 0.4), a0=(2.67, 0.02), plx=(2.09, 0.02),
                 M1=(0.93, 0.05), M2=(9.62, 0.18), K1_rv_only=(66.7, 0.6))),
    "BH2": dict(
        sid=5870569352746779008, ra=207.56971494177265, dec=-59.23900523844159,
        ref="El-Badry et al. 2023, MNRAS 521, 4323 (arXiv:2302.07880), Table 2, 'Gaia + our RVs' block",
        pub=dict(P=(1276.7, 0.6), e=(0.5176, 0.0009), inc=(34.87, 0.34), a0=(3.719, 0.014), plx=(0.859, 0.018),
                 K1=(25.23, 0.04), M1=(1.07, 0.19), M2=(8.94, 0.34))),
    "BH3": dict(
        sid=4318465066420528000, ra=294.82786250815144, dec=14.930979608612361,
        ref="Gaia Collaboration, Panuzzo et al. 2024, A&A 686, L2 (arXiv:2404.10486), Table 2, 'Combined' column",
        pub=dict(P=(4253.1, 98.5), e=(0.7291, 0.0048), inc=(110.580, 0.095), a0=(27.39, 0.49), plx=(1.6933, 0.0164),
                 fM=(31.23, 0.81), M1=(0.76, 0.05), M2=(32.70, 0.82))),
}

ADAPTATIONS = [
    "reproduce.SID set to the object's source_id (was 180549365585406848).",
    "reproduce.M1_NAMED replaced by the published M1 (paper) and Gaia's bh_two_body_orbit m1 (the HD 241325 M1 list is meaningless here).",
    "reproduce.DAY_J2017p5_FROM_2010 set to 2739.375 (reproduce.py still has the pre-5-Dec value 2738.5; eafit.py already uses 2739.375). "
    "It only shifts where Gaia's catalogue orbit is evaluated against epoch RV/photometry times; the free RV fit has its own T_p.",
    "reproduce.tap wrapped: the 'nss_two_body_orbit' query is pointed at gaiadr4.bh_two_body_orbit (Gaia's own black-hole solution, "
    "one AstroSpectroSB1 row per object). Reason: main() asserts exactly one nss_two_body_orbit row and needs a K1; BH2 has two rows "
    "(SB1 and Orbital) and BH1's only row is astrometry-only 'Orbital' with no K1. The missing column 'original_solution_types' is filled with ''.",
    "reproduce.tap wrapped: the 30-arcsec neighbour cone query uses the object's coordinates instead of HD 241325's.",
    "reproduce.main() run with --no-sed --no-figures (the SED/UV block is HD 241325-specific).",
]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_commit(path):
    try:
        return subprocess.run(["git", "log", "-1", "--format=%H", "--", str(path)], cwd=str(SPRINT),
                              capture_output=True, text=True, check=True).stdout.strip()
    except Exception:  # noqa: BLE001
        return None


def patched_tap(obj):
    def tap(query, cache, name):
        if name == "nss_two_body_orbit":
            query = query.replace("gaiadr4.nss_two_body_orbit", "gaiadr4.bh_two_body_orbit")
            rows = ORIG_TAP(query, cache, "bh_two_body_orbit_as_nss")
            for r in rows:
                r.setdefault("original_solution_types", "")
            return rows
        if name == "cone30":
            query = query.replace("77.9225486, 31.6452033", f"{obj['ra']}, {obj['dec']}")
        return ORIG_TAP(query, cache, name)
    return tap


def run_reproduce_main(obj, raw, work, gaia_m1):
    cache = work / "cache"
    cache.mkdir(parents=True, exist_ok=True)
    for rt in ("EPOCH_ASTROMETRY", "EPOCH_PARAMETERS_RVS_SINGLE", "EPOCH_PHOTOMETRY"):
        src = raw / f"{rt}_{obj['sid']}.zip"
        dst = cache / src.name
        if not dst.exists():
            dst.symlink_to(src)
    rep.SID = obj["sid"]
    m, s = obj["pub"]["M1"]
    rep.M1_NAMED = {"published M1": (m, m - s, m + s), "Gaia bh_two_body_orbit m1": gaia_m1}
    rep.DAY_J2017p5_FROM_2010 = 2739.375
    rep.tap = patched_tap(obj)
    argv = sys.argv
    sys.argv = ["reproduce.py", "--cache", str(cache), "--out", str(work), "--no-sed", "--no-figures"]
    try:
        rep.main()
    finally:
        sys.argv = argv
        rep.tap = ORIG_TAP
    with open(work / "key-numbers.json") as fh:
        return json.load(fh)


def tap_row(obj, work, table):
    rows = ORIG_TAP(f"SELECT * FROM gaiadr4.{table} WHERE source_id = {obj['sid']}", work / "cache", f"x_{table}")
    return rows


def fnum(r, k):
    v = r.get(k, "")
    return float(v) if v not in ("", None, "null") else float("nan")


def nsig(a, sa, b, sb):
    d = math.hypot(sa if np.isfinite(sa) else 0.0, sb if np.isfinite(sb) else 0.0)
    return (a - b) / d if d > 0 else float("nan")


def counts(rows):
    n_ccd = n_used = 0
    for r in rows:
        u = eafit._bool_arr(r["used_by_agis_al"])
        n_ccd += len(u)
        n_used += int(u.sum())
    return n_ccd, n_used


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", default=str(HERE.parent))
    ap.add_argument("--nboot", type=int, default=200)
    ap.add_argument("--nmc", type=int, default=400000)
    ap.add_argument("--only", default=None)
    args = ap.parse_args()
    raw, work_root, out = Path(args.raw).resolve(), Path(args.work).resolve(), Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    res_path = out / "results.json"
    R = json.loads(res_path.read_text()) if (args.only and res_path.exists()) else {}
    R["code"] = {"eafit.py": {"path": str(EAFIT_PATH.relative_to(SPRINT.parents[4])), "last_commit": git_commit(EAFIT_PATH),
                              "sha256": sha256(EAFIT_PATH)},
                 "reproduce.py": {"path": str(REPRO_PATH.relative_to(SPRINT.parents[4])), "last_commit": git_commit(REPRO_PATH),
                                  "sha256": sha256(REPRO_PATH)},
                 "adaptations": ADAPTATIONS, "nboot": args.nboot, "nmc": args.nmc}
    R.setdefault("raw_files", {})
    for p in sorted(raw.glob("*.zip")):
        R["raw_files"][p.name] = {"bytes": p.stat().st_size, "sha256": sha256(p)}

    for name, obj in OBJECTS.items():
        if args.only and name != args.only:
            continue
        print(f"\n================ {name} {obj['sid']}")
        sid = obj["sid"]
        work = work_root / name
        work.mkdir(parents=True, exist_ok=True)
        (work / "cache").mkdir(exist_ok=True)
        bh = tap_row(obj, work, "bh_two_body_orbit")[0]
        nss = tap_row(obj, work, "nss_two_body_orbit")
        gaia_m1 = (fnum(bh, "m1"), fnum(bh, "m1_lower"), fnum(bh, "m1_upper"))
        bias = fnum(bh, "tentative_parallax_bias")
        rng = np.random.default_rng(20261209)

        # ---- 1. reproduce.py main(), unchanged code path (catalogue-orbit masses, epoch RVs, refine from Gaia start)
        KN = run_reproduce_main(obj, raw, work, gaia_m1)

        # ---- 2. blind epoch-astrometry search (rebuild/code/run_one.py sequence)
        ea_zip = raw / f"EPOCH_ASTROMETRY_{sid}.zip"
        rows = eafit.read_rows(str(ea_zip), sid)
        n_ccd, n_ccd_used = counts(rows)
        d = eafit.transits(rows)
        fit = eafit.fit_source(d)
        Ps, dchi2 = fit.pop("periodogram")
        np.savetxt(work / "pgram.csv", np.column_stack([Ps, dchi2]), delimiter=",",
                   header="period_d,delta_chi2_vs_single_star", comments="", fmt="%.5f")
        bs = eafit.bootstrap(d, fit, nboot=args.nboot)
        np.savetxt(work / "boot.csv", bs, delimiter=",", header="P,a0,e,inc,plx", comments="", fmt="%.6f")
        P, e, T0 = fit["P"], fit["e"], fit["T0_rel_J2017p5"]
        within = np.abs(bs[:, 0] / P - 1) < 0.05
        Bw = bs[within]
        sd = {k: float(np.std(Bw[:, j])) if len(Bw) > 2 else float("nan")
              for j, k in enumerate(("P", "a0", "e", "inc", "plx"))}
        pp, rr, sj, m2l, chi2 = eafit.full_orbit_fit(d, P, e, T0)
        N = len(d["t"])
        chi2_formal = float(np.sum((rr / d["sig"]) ** 2))
        plx_c = float(pp[2] - bias)
        fma = (fit["a0"] / plx_c) ** 3 / (P / 365.25) ** 2

        # mass MC: bootstrap covariance of (P, a0, plx) about the best fit, + 7 uas parallax floor, M1 ~ published
        cov = np.cov(Bw[:, [0, 1, 4]].T) if len(Bw) > 3 else np.diag([sd["P"], sd["a0"], sd["plx"]]) ** 2
        cov = cov + np.diag([0, 0, 0.007 ** 2])
        X = rng.multivariate_normal([P, fit["a0"], plx_c], cov, args.nmc)
        fma_s = (X[:, 1] / X[:, 2]) ** 3 / (X[:, 0] / 365.25) ** 2
        m1p, sm1p = obj["pub"]["M1"]
        m1_s = np.clip(rng.normal(m1p, sm1p, args.nmc), 0.05, None)
        m2_s = rep.solve_m2(fma_s, m1_s)
        m2_best = float(rep.solve_m2(fma, m1p))
        m2_gm1 = rep.summ(rep.solve_m2(fma_s, gaia_m1[0]))

        # RV + inclination: K1, e, P from reproduce's free epoch-RV fit; i from our blind astrometry
        er = KN["epoch_rv"]
        ff, fe = er["free_fit"], er["free_fit_err"]
        K_s = rng.normal(ff["K1"], fe["K1"], args.nmc)
        e_s = np.clip(rng.normal(ff["e"], fe["e"], args.nmc), 0, 0.99)
        Prv_s = rng.normal(ff["P"], fe["P"], args.nmc)
        i_s = rng.normal(fit["inc"], sd["inc"], args.nmc)
        fmrv_s = 1.036149e-7 * (1 - e_s ** 2) ** 1.5 * K_s ** 3 * Prv_s / np.abs(np.sin(np.radians(i_s))) ** 3
        m2rv_s = rep.solve_m2(fmrv_s, m1_s)

        # omega convention check: RVs against our astrometric shape with omega and omega+180 (K, gamma free)
        rvrows = rep.zip_csv_rows(raw / f"EPOCH_PARAMETERS_RVS_SINGLE_{sid}.zip")
        t_rv_raw = np.array([fnum(r, "obs_time_rv") for r in rvrows])
        v_rv = np.array([fnum(r, "radial_velocity") for r in rvrows])
        s_rv = np.array([fnum(r, "radial_velocity_error") for r in rvrows])
        t_rv = t_rv_raw - 2739.375
        okrv = np.isfinite(t_rv) & np.isfinite(v_rv) & np.isfinite(s_rv)
        flip = {}
        for sh in (0.0, 180.0):
            u = rep.rv_model(t_rv[okrv], P, e, fit["omega"] + sh, T0, 1.0, 0.0)
            Arv = np.column_stack([u, np.ones_like(u)]) / s_rv[okrv][:, None]
            sol, *_ = np.linalg.lstsq(Arv, v_rv[okrv] / s_rv[okrv], rcond=None)
            c2 = float(np.sum((v_rv[okrv] / s_rv[okrv] - Arv @ sol) ** 2))
            flip[f"omega+{int(sh)}"] = {"K1": float(sol[0]), "gamma": float(sol[1]), "chi2": c2}
        best_flip = min((k for k in flip if flip[k]["K1"] > 0), key=lambda k: flip[k]["chi2"], default=None)

        # ---- comparisons
        pub = obj["pub"]
        ours = {"P": (P, sd["P"]), "e": (e, sd["e"]), "a0": (fit["a0"], sd["a0"]), "inc": (fit["inc"], sd["inc"]),
                "plx_corrected": (plx_c, math.hypot(sd["plx"], 0.007))}
        gaia = {"P": (fnum(bh, "period"), fnum(bh, "period_error")), "e": (fnum(bh, "eccentricity"), fnum(bh, "eccentricity_error")),
                "a0": (fnum(bh, "semi_major_axis"), fnum(bh, "semi_major_axis_error")),
                "inc": (fnum(bh, "inclination"), fnum(bh, "inclination_error")),
                "plx_corrected": (fnum(bh, "parallax") - bias, fnum(bh, "parallax_error")),
                "K1": (fnum(bh, "semi_amplitude_primary"), fnum(bh, "semi_amplitude_primary_error")),
                "M2": (fnum(bh, "m2"), 0.5 * (fnum(bh, "m2_upper") - fnum(bh, "m2_lower")))}
        m2s = rep.summ(m2_s)
        m2rv = rep.summ(m2rv_s)
        sm2 = 0.5 * (m2s["p84"] - m2s["p16"])
        sm2rv = 0.5 * (m2rv["p84"] - m2rv["p16"])
        ours["M2_astrometric"] = (m2_best, sm2)
        ours["M2_rv_plus_i"] = (m2rv["median"], sm2rv)
        ours["K1_rv_free_fit"] = (ff["K1"], fe["K1"])
        pubmap = {"P": "P", "e": "e", "a0": "a0", "inc": "inc", "plx_corrected": "plx", "M2_astrometric": "M2",
                  "M2_rv_plus_i": "M2", "K1_rv_free_fit": "K1" if "K1" in pub else "K1_rv_only"}
        gaiamap = {"P": "P", "e": "e", "a0": "a0", "inc": "inc", "plx_corrected": "plx_corrected", "M2_astrometric": "M2",
                   "M2_rv_plus_i": "M2", "K1_rv_free_fit": "K1"}
        cmp = {}
        for k, (v, s) in ours.items():
            row = {"ours": v, "ours_err": s}
            if pubmap.get(k) in pub:
                pv, ps = pub[pubmap[k]]
                row.update(published=pv, published_err=ps, sigma_vs_published=nsig(v, s, pv, ps))
            if gaiamap.get(k) in gaia:
                gv, gs = gaia[gaiamap[k]]
                row.update(gaia_dr4=gv, gaia_dr4_err=gs, sigma_vs_gaia_dr4=nsig(v, s, gv, gs))
            cmp[k] = row

        # pre-registered pass criteria (README): true orbit found, M2 within 3 sigma of published, 3-sigma lower bound > 5 Msun
        crit = {"blind_P_within_3sigma_of_published": abs(cmp["P"]["sigma_vs_published"]) <= 3,
                "M2_astrometric_within_3sigma_of_published": abs(cmp["M2_astrometric"]["sigma_vs_published"]) <= 3,
                "M2_3sigma_lower_bound_above_5Msun": m2s["p0.135"] > 5.0}
        verdict = "PASS" if all(crit.values()) else ("PARTIAL" if crit["M2_3sigma_lower_bound_above_5Msun"] else "FAIL")

        oa = KN["our_epoch_astrometry_fit"]
        R[name] = {
            "source_id": str(sid), "published_reference": obj["ref"], "published": {k: list(v) for k, v in pub.items()},
            "verdict": verdict, "criteria": crit, "comparison": cmp,
            "data": {"epoch_astrometry_rows": len(rows), "transits_used": N, "transits_dropped_no_used_ccd": len(rows) - N,
                     "ccd_obs": n_ccd, "ccd_used_by_agis_al": n_ccd_used, "ccd_dropped": n_ccd - n_ccd_used,
                     "baseline_d": fit["baseline_d"], "epoch_rv_rows": len(rvrows), "epoch_rv_used": int(okrv.sum()),
                     "epoch_rv_span_d": float(np.nanmax(t_rv) - np.nanmin(t_rv)) if okrv.any() else None,
                     "transit_time_range_jd": [J2017p5_JD + d["t"].min() * 365.25, J2017p5_JD + d["t"].max() * 365.25]},
            "blind_fit": {k: (float(v) if isinstance(v, (float, int, np.floating, np.integer)) else v) for k, v in fit.items()
                          if k not in ("peaks",)},
            "blind_fit_peaks": [[float(a), float(b)] for a, b in fit["peaks"]],
            "blind_fit_chi2": {"chi2_with_fitted_jitter": float(chi2), "chi2_formal_errors_only": chi2_formal,
                               "dof": N - 12, "chi2_per_dof_with_jitter": float(chi2) / (N - 12),
                               "chi2_per_dof_formal": chi2_formal / (N - 12), "jitter_mas": float(sj)},
            "bootstrap": {"n": int(len(bs)), "frac_P_within_5pct": float(within.mean()), "std_within_P": sd,
                          "P_p16_p84": [float(np.percentile(bs[:, 0], 16)), float(np.percentile(bs[:, 0], 84))]},
            "parallax": {"orbit_fit": float(pp[2]), "tentative_parallax_bias": bias, "corrected": plx_c},
            "fMa": {"best": fma, "mc": rep.summ(fma_s)},
            "M2_astrometric_dark": {"M1": [m1p, sm1p], "best": m2_best, "mc": m2s},
            "M2_astrometric_dark_at_gaia_m1": {"M1": gaia_m1[0], "mc": m2_gm1},
            "M2_rv_plus_inclination": {"M1": [m1p, sm1p], "mc": m2rv,
                                       "inputs": {"K1": [ff["K1"], fe["K1"]], "e": [ff["e"], fe["e"]], "P": [ff["P"], fe["P"]],
                                                  "inc": [fit["inc"], sd["inc"]]}},
            "epoch_rv_fit": {**er, "chi2_per_dof_free_fit": er["free_fit_chi2"] / max(er["n"] - 6, 1),
                             "omega_check_with_our_astrometric_shape": flip, "omega_convention_matching_rvs": best_flip,
                             "astrometric_omega": fit["omega"], "gaia_bh_table_omega": fnum(bh, "arg_periastron")},
            "reproduce_main": {"gaia_orbit_used": KN["gaia_orbit"], "distance": KN["distance"],
                               "mass_function": KN["mass_function"], "m2_named_m1": KN["m2_named_m1"],
                               "refine_from_gaia_start": oa},
            "gaia_nss_two_body_orbit_rows": [{k: r[k] for k in ("solution_type", "period", "eccentricity", "semi_major_axis",
                                                                 "inclination", "parallax", "semi_amplitude_primary", "significance")}
                                             for r in nss],
            "gaia_bh_two_body_orbit": {k: bh[k] for k in ("gaia_black_hole_name", "solution_type", "combination_method", "period",
                                                          "period_error", "eccentricity", "semi_major_axis", "semi_major_axis_error",
                                                          "inclination", "parallax", "semi_amplitude_primary", "arg_periastron",
                                                          "mass_function_astro", "m1", "m2", "m2_lower", "m2_upper",
                                                          "tentative_parallax_bias")},
        }

        # ---- per-object CSVs for plotting
        L = eafit.lin_basis(d)
        lin = L @ pp[:5]
        orb = eafit.orbit_basis(d, P, e, T0) @ pp[5:9]
        phase = np.mod((d["t"] * 365.25 - T0) / P, 1)
        with open(out / f"{name}-epoch-astrometry.csv", "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["transit_id", "bjd_tcb", "t_yr_rel_J2017.5", "orbital_phase", "sin_theta", "cos_theta", "parallax_factor_al",
                        "w_obs_mas", "sigma_formal_mas", "sigma_with_jitter_mas", "n_ccd", "model_5par_mas", "model_orbit_mas",
                        "model_total_mas", "obs_minus_5par_mas", "residual_mas"])
            for k in range(N):
                w.writerow([int(d["tid"][k]), f"{J2017p5_JD + d['t'][k] * 365.25:.5f}", f"{d['t'][k]:.7f}", f"{phase[k]:.5f}",
                            f"{d['sin'][k]:.6f}", f"{d['cos'][k]:.6f}", f"{d['pf'][k]:.5f}", f"{d['w'][k]:.5f}",
                            f"{d['sig'][k]:.5f}", f"{math.hypot(d['sig'][k], sj):.5f}", int(d["nccd"][k]), f"{lin[k]:.5f}",
                            f"{orb[k]:.5f}", f"{lin[k] + orb[k]:.5f}", f"{d['w'][k] - lin[k]:.5f}", f"{rr[k]:.5f}"])
        xf = [ff[k] for k in ("P", "e", "omega", "Tp_rel_J2017.5", "K1", "gamma")]
        gb = [fnum(bh, "period"), fnum(bh, "eccentricity"), fnum(bh, "arg_periastron"), fnum(bh, "t_periastron"),
              fnum(bh, "semi_amplitude_primary"), fnum(bh, "center_of_mass_velocity")]
        fb = flip[best_flip] if best_flip else None
        with open(out / f"{name}-epoch-rv.csv", "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["transit_id", "bjd_tcb", "obs_time_rv_days_from_J2010", "radial_velocity_kms", "radial_velocity_error_kms",
                        "model_free_rv_fit_kms", "model_gaia_bh_table_kms", "model_our_astrometric_shape_kms", "residual_free_fit_kms"])
            for r, t, tr, v, s in zip(rvrows, t_rv, t_rv_raw, v_rv, s_rv):
                if not (np.isfinite(t) and np.isfinite(v)):
                    continue
                mf = rep.rv_model(np.array([t]), *xf)[0]
                mg = rep.rv_model(np.array([t]), *gb)[0]
                ma = (rep.rv_model(np.array([t]), P, e, fit["omega"] + (180 if best_flip == "omega+180" else 0), T0,
                                   fb["K1"], fb["gamma"])[0] if fb else float("nan"))
                w.writerow([r.get("transit_id", ""), f"{J2010_JD + tr:.5f}", f"{tr:.5f}", f"{v:.4f}", f"{s:.4f}", f"{mf:.4f}",
                            f"{mg:.4f}", f"{ma:.4f}", f"{v - mf:.4f}"])
        tg = np.linspace(min(np.nanmin(t_rv), d["t"].min() * 365.25), max(np.nanmax(t_rv), d["t"].max() * 365.25), 1500)
        with open(out / f"{name}-model-curves.csv", "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["bjd_tcb", "rv_free_fit_kms", "rv_gaia_bh_table_kms", "orbit_dra_star_mas", "orbit_ddec_mas"])
            A, B, F, G = pp[5:9]
            Mg = 2 * np.pi * (tg - T0) / P
            Eg = eafit.kepler_E(np.mod(Mg, 2 * np.pi), e)
            Xg, Yg = np.cos(Eg) - e, np.sqrt(1 - e * e) * np.sin(Eg)
            rvf, rvg = rep.rv_model(tg, *xf), rep.rv_model(tg, *gb)
            for k in range(len(tg)):
                w.writerow([f"{J2017p5_JD + tg[k]:.4f}", f"{rvf[k]:.4f}", f"{rvg[k]:.4f}", f"{B * Xg[k] + G * Yg[k]:.5f}",
                            f"{A * Xg[k] + F * Yg[k]:.5f}"])
        print(f"{name}: {verdict}  P {P:.2f}±{sd['P']:.2f}  a0 {fit['a0']:.3f}  e {e:.3f}  i {fit['inc']:.2f}  "
              f"M2 {m2_best:.2f} [{m2s['p16']:.2f},{m2s['p84']:.2f}] 3sig-low {m2s['p0.135']:.2f}  RV+i {m2rv['median']:.2f}")
        with open(res_path, "w") as fh:
            json.dump(R, fh, indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x))


if __name__ == "__main__":
    main()
