"""Standalone deterministic reproduction script for Gaia DR4 1977616527524173696 (PSO J324.5261+47.6861).

Recomputes every quoted ZTF DR24 light-curve statistic, deep-fading episode metrics,
dual-band correlation, 1,000-trial time-shuffled permutation null test, same-night color
evolution (bright vs faint), chronological split-half check, Lomb-Scargle aperiodicity test,
Pan-STARRS1 DR2 archival z/y-band dip statistics, Gaia DR4 astrometry/vari_summary kinematics,
and local CCD neighbor stability directly from the bundled CSV files. Zero network calls.
"""

from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle

HERE = Path(__file__).resolve().parent
RA_DEG = 324.526115
DEC_DEG = 47.686095
PRIMARY_FIELD = 1805
PS1_OBJID = 165223245260903941

# Published ESA Gaia DR4 archive values (retrieved 2026-12-11)
GAIA_DR4 = {
    "source_id": 1977616527524173696,
    "g_mag": 18.215246,
    "bp_rp": 0.89848137,
    "parallax_mas": 0.3475267754464312,
    "parallax_err_mas": 0.07110234,
    "pmra_mas_yr": -0.03827887189988355,
    "pmra_err_mas_yr": 0.039205637,
    "pmdec_mas_yr": -2.4193102214354916,
    "pmdec_err_mas_yr": 0.03648827,
    "ruwe": 0.9831668,
    "vari_n_g": 112,
    "vari_duration_d": 1988.5897,
    "vari_min_g": 17.262543,
    "vari_max_g": 20.092314,
    "vari_med_g": 18.20398,
    "vari_range_g": 2.829773,
    "vari_trimmed_range_g": 1.8742607,
    "vari_skew_g": 1.4134864,
    "vari_iqr_g": 0.54814076,
    "vari_abbe_g": 0.5808326,
    "vari_pearson_g_bp": 0.94797194,
    "vari_pearson_g_rp": 0.9300728,
}


def nightly_medians(df_band: pd.DataFrame) -> pd.DataFrame:
    d = df_band.copy()
    d["night"] = np.floor(d["mjd"] - 0.5).astype(int)
    return (
        d.groupby("night", as_index=False)
        .agg(mjd=("mjd", "median"), mag=("mag", "median"), magerr=("magerr", "median"), n_exp=("mag", "count"))
        .sort_values("mjd")
        .reset_index(drop=True)
    )


def pair_gr(ng: pd.DataFrame, nr: pd.DataFrame, max_dt: float = 3.0) -> tuple[np.ndarray, np.ndarray]:
    if ng.empty or nr.empty:
        return np.array([]), np.array([])
    gm, gmag = ng["mjd"].values, ng["mag"].values
    gp, rp = [], []
    for tm, rm in zip(nr["mjd"].values, nr["mag"].values):
        idx = int(np.argmin(np.abs(gm - tm)))
        if abs(gm[idx] - tm) <= max_dt:
            gp.append(float(gmag[idx]))
            rp.append(float(rm))
    return np.array(gp), np.array(rp)


def main() -> None:
    lc = pd.read_csv(HERE / "lightcurve.csv")
    n_raw = int(len(lc))
    n_flagged = int((lc["catflags"] != 0).sum())
    clean = lc[(lc["catflags"] == 0) & (lc["magerr"] > 0) & (lc["magerr"] < 0.25)].copy()
    all_fields = sorted(int(x) for x in clean["field"].dropna().unique())
    all_oids = sorted(int(x) for x in clean["oid"].dropna().unique())

    dg = clean[clean["filtercode"] == "zg"].sort_values("mjd").reset_index(drop=True)
    dr = clean[clean["filtercode"] == "zr"].sort_values("mjd").reset_index(drop=True)
    ng = nightly_medians(dg)
    nr = nightly_medians(dr)

    r_p20, g_p20 = float(np.percentile(nr["mag"], 20)), float(np.percentile(ng["mag"], 20))
    r_med, g_med = float(np.median(nr["mag"])), float(np.median(ng["mag"]))
    r_faint_row = nr.loc[nr["mag"].idxmax()]
    g_faint_row = ng.loc[ng["mag"].idxmax()]

    gp3, rp3 = pair_gr(ng, nr, 3.0)
    gr_r = float(np.corrcoef(gp3, rp3)[0, 1])

    # 1,000-trial time-shuffled permutation null test on cross-band Pearson r
    rng = np.random.default_rng(42)
    shuf_ge = sum(1 for _ in range(1000) if float(np.corrcoef(rng.permutation(gp3), rp3)[0, 1]) >= gr_r)

    # Same-night color evolution (individual exposures within 0.5 d)
    gm_e, gmag_e = dg["mjd"].values, dg["mag"].values
    sn_pairs = []
    for tm, rm in zip(dr["mjd"].values, dr["mag"].values):
        idx = int(np.argmin(np.abs(gm_e - tm)))
        if abs(gm_e[idx] - tm) <= 0.5:
            sn_pairs.append((float(rm), float(gmag_e[idx]), float(gmag_e[idx] - rm)))
    sn_df = pd.DataFrame(sn_pairs, columns=["r", "g", "g_minus_r"])
    br_mask = sn_df["r"] < 18.0
    fa_mask = sn_df["r"] > 19.3
    br_gr = float(sn_df.loc[br_mask, "g_minus_r"].median()) if br_mask.any() else float("nan")
    fa_gr = float(sn_df.loc[fa_mask, "g_minus_r"].median()) if fa_mask.any() else float("nan")
    dg_dr = float(np.polyfit(rp3, gp3, 1)[0])

    # Three distinct seasonal deep-fading episodes (2018, 2019, 2023)
    episodes = []
    for label, t0, t1 in [
        ("2018 Summer–Autumn", 58270.0, 58460.0),
        ("2019 Summer–Autumn", 58620.0, 58820.0),
        ("2023 Autumn",        60160.0, 60270.0),
    ]:
        sr = nr[(nr["mjd"] >= t0) & (nr["mjd"] <= t1)]
        sg = ng[(ng["mjd"] >= t0) & (ng["mjd"] <= t1)]
        sr_f = sr[sr["mag"] >= 19.2]
        sg_f = sg[sg["mag"] >= 19.8]
        episodes.append({
            "season": label,
            "mjd_min": round(float(min(sr["mjd"].min(), sg["mjd"].min())), 2),
            "mjd_max": round(float(max(sr["mjd"].max(), sg["mjd"].max())), 2),
            "r_min": round(float(sr["mag"].min()), 3),
            "r_max": round(float(sr["mag"].max()), 3),
            "g_min": round(float(sg["mag"].min()), 3),
            "g_max": round(float(sg["mag"].max()), 3),
            "n_faint_r_nights": int(len(sr_f)),
            "n_faint_g_nights": int(len(sg_f)),
        })

    # Split-half odd/even chronological confirmation (global & 2019 flagship season)
    odd_r = dr.iloc[0::2]["mag"].values
    even_r = dr.iloc[1::2]["mag"].values
    s19_r = dr[(dr["mjd"] >= 58700.0) & (dr["mjd"] <= 58815.0)]
    s19_odd_depth = float(s19_r.iloc[0::2]["mag"].max() - r_p20)
    s19_even_depth = float(s19_r.iloc[1::2]["mag"].max() - r_p20)

    # Lomb-Scargle aperiodicity check (0.067 d - 300 d on combined median-subtracted g+r)
    t_all = np.concatenate([dr["mjd"].values, dg["mjd"].values])
    y_all = np.concatenate([dr["mag"].values - dr["mag"].median(), dg["mag"].values - dg["mag"].median()])
    e_all = np.concatenate([dr["magerr"].values, dg["magerr"].values])
    fc, pc = LombScargle(t_all, y_all, e_all).autopower(minimum_frequency=1.0/300.0, maximum_frequency=15.0, samples_per_peak=10)
    fr, pr = LombScargle(dr["mjd"].values, dr["mag"].values, dr["magerr"].values).autopower(minimum_frequency=1.0/300.0, maximum_frequency=5.0, samples_per_peak=10)

    # Pan-STARRS1 DR2 archival epochs (clean psfQf >= 0.85)
    ps1_df = pd.read_csv(HERE / "ps1_epochs.csv")
    if "psfQf" in ps1_df.columns:
        ps1_df = ps1_df[ps1_df["psfQf"] >= 0.85].copy()
    ps1_bands = {}
    for filt in ("g", "r", "i", "z", "y"):
        sub = ps1_df[ps1_df["filter"] == filt]
        if not sub.empty:
            ps1_bands[filt] = {
                "n_epochs": int(len(sub)),
                "mjd_min": round(float(sub["mjd"].min()), 3),
                "mjd_max": round(float(sub["mjd"].max()), 3),
                "min_mag": round(float(sub["psf_mag"].min()), 3),
                "median_mag": round(float(sub["psf_mag"].median()), 3),
                "max_mag": round(float(sub["psf_mag"].max()), 3),
                "ptp_mag": round(float(sub["psf_mag"].max() - sub["psf_mag"].min()), 3),
            }

    # Gaia DR4 parallax kinematics
    plx_snr = GAIA_DR4["parallax_mas"] / GAIA_DR4["parallax_err_mas"]
    dist_kpc = 1.0 / GAIA_DR4["parallax_mas"]
    abs_mg_raw = GAIA_DR4["g_mag"] - 5.0 * np.log10(dist_kpc * 1000.0) + 5.0
    pm_tot = float(np.hypot(GAIA_DR4["pmra_mas_yr"], GAIA_DR4["pmdec_mas_yr"]))
    v_tan_kms = 4.74047 * (pm_tot / 1000.0) * (dist_kpc * 1000.0)

    # Local CCD neighbor control
    nb_df = pd.read_csv(HERE / "neighbors.csv")
    nb_summary = {
        "n_neighbors": int(len(nb_df)),
        "r_mag_range": [round(float(nb_df["r_median"].min()), 3), round(float(nb_df["r_median"].max()), 3)],
        "max_abs_median_offset_mag": round(float(nb_df["ev_median_offset"].abs().max()), 4),
        "median_abs_offset_mag": round(float(nb_df["ev_median_offset"].abs().median()), 4),
        "max_single_night_offset_mag": round(float(nb_df["ev_max_abs_offset"].max()), 4),
    }

    summary = {
        "ra_deg": RA_DEG,
        "dec_deg": DEC_DEG,
        "fields": all_fields,
        "ztf_dr24_oids": all_oids,
        "n_raw_rows": n_raw,
        "n_catflags_nonzero": n_flagged,
        "n_clean_rows": int(len(clean)),
        "mjd_min": round(float(clean["mjd"].min()), 3),
        "mjd_max": round(float(clean["mjd"].max()), 3),
        "zr": {
            "n_exp": int(len(dr)), "n_nights": int(len(nr)),
            "min_mag": round(float(nr["mag"].min()), 3),
            "p20_mag": round(r_p20, 3), "median_mag": round(r_med, 3),
            "max_mag": round(float(nr["mag"].max()), 3), "max_mjd": round(float(r_faint_row["mjd"]), 3),
            "ptp_nightly_mag": round(float(nr["mag"].max() - nr["mag"].min()), 3),
            "ptp_exp_mag": round(float(dr["mag"].max() - dr["mag"].min()), 3),
            "depth_from_p20": round(float(nr["mag"].max() - r_p20), 3),
        },
        "zg": {
            "n_exp": int(len(dg)), "n_nights": int(len(ng)),
            "min_mag": round(float(ng["mag"].min()), 3),
            "p20_mag": round(g_p20, 3), "median_mag": round(g_med, 3),
            "max_mag": round(float(ng["mag"].max()), 3), "max_mjd": round(float(g_faint_row["mjd"]), 3),
            "ptp_nightly_mag": round(float(ng["mag"].max() - ng["mag"].min()), 3),
            "ptp_exp_mag": round(float(dg["mag"].max() - dg["mag"].min()), 3),
            "depth_from_p20": round(float(ng["mag"].max() - g_p20), 3),
        },
        "dual_band": {
            "n_pairs_3d": int(len(gp3)),
            "pearson_r_3d": round(gr_r, 4),
            "perm_trials": 1000,
            "perm_ge_observed": int(shuf_ge),
            "perm_p_upper": round((shuf_ge + 1) / 1001.0, 4),
            "dg_dr_slope_3d": round(dg_dr, 3),
            "n_same_night_exp_pairs": int(len(sn_df)),
            "bright_median_g_minus_r": round(br_gr, 3),
            "faint_median_g_minus_r": round(fa_gr, 3),
            "delta_g_minus_r": round(fa_gr - br_gr, 3),
        },
        "seasonal_episodes": episodes,
        "split_half": {
            "global_odd_r_ptp_mag": round(float(np.max(odd_r) - np.min(odd_r)), 3),
            "global_even_r_ptp_mag": round(float(np.max(even_r) - np.min(even_r)), 3),
            "s2019_odd_r_depth_mag": round(s19_odd_depth, 3),
            "s2019_even_r_depth_mag": round(s19_even_depth, 3),
        },
        "lomb_scargle": {
            "combined_max_power": round(float(np.max(pc)), 4),
            "combined_best_period_d": round(float(1.0 / fc[int(np.argmax(pc))]), 4),
            "zr_max_power": round(float(np.max(pr)), 4),
            "zr_best_period_d": round(float(1.0 / fr[int(np.argmax(pr))]), 4),
        },
        "gaia_dr4": {
            **GAIA_DR4,
            "parallax_snr": round(plx_snr, 2),
            "nominal_dist_kpc": round(dist_kpc, 2),
            "raw_abs_mg": round(abs_mg_raw, 2),
            "pm_tot_mas_yr": round(pm_tot, 3),
            "nominal_vtan_kms": round(v_tan_kms, 1),
        },
        "ps1_dr2": {
            "objID": PS1_OBJID,
            "objName": "PSO J324.5261+47.6861",
            "n_epochs_total": int(len(ps1_df)),
            "mjd_min": round(float(ps1_df["mjd"].min()), 2),
            "mjd_max": round(float(ps1_df["mjd"].max()), 2),
            "bands": ps1_bands,
        },
        "neighbor_control": nb_summary,
        "plot_series": {
            "zr": [[round(float(r.mjd), 3), round(float(r.mag), 3)] for r in nr.itertuples()],
            "zg": [[round(float(r.mjd), 3), round(float(r.mag), 3)] for r in ng.itertuples()],
        },
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
