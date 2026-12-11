"""Standalone deterministic reproduction script for ZTF22aatpcei (Gaia DR4 6768124608822346496).

Recomputes every quoted ZTF DR24 tri-band light-curve statistic, outburst peak list,
August-September 2025 4-night tri-band eruption metrics, July 2026 ALeRCE tri-band
alert eruption, dual-band correlation, 1,000-trial time-shuffled permutation null test,
split-half odd/even check, Lomb-Scargle aperiodicity test, 2010 Pan-STARRS1 DR2 eruption
and proper-motion astrometric cross-check, and outburst-matched local CCD neighbor
stability directly from the bundled CSV files. Zero network calls and zero local paths.
"""

from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle

HERE = Path(__file__).resolve().parent
RA_DEG = 293.245637
DEC_DEG = -24.589440
PRIMARY_FIELD = 285

# Published archive astrometry & photometry constants (retrieved 2026-12-11)
GAIA_DR4 = {
    "source_id": 6768124608822346496,
    "epoch_mjd": 57936.0,  # J2017.5
    "ra": 293.24563734145084,
    "dec": -24.589439629618695,
    "g_mag": 19.900177,
    "bp_rp": 1.019104,
    "parallax_mas": 0.791220292715332,
    "parallax_err_mas": 0.37512887,
    "pmra_mas_yr": -0.27280569535834553,
    "pmra_err_mas_yr": 0.23058738,
    "pmdec_mas_yr": -22.486729346735387,
    "pmdec_err_mas_yr": 0.13704176,
    "ruwe": 0.9909389,
}
PS1_MEAN = {
    "objID": 78492932456583063,
    "objName": "PSO J293.2456-24.5894",
    "epoch_mjd": 55575.03,
    "ra": 293.2456361,
    "dec": -24.5893966,
    "median_psf_minus_kron": 0.0106,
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
    di = clean[clean["filtercode"] == "zi"].sort_values("mjd").reset_index(drop=True)
    ng = nightly_medians(dg)
    nr = nightly_medians(dr)
    ni = nightly_medians(di)

    r_med, g_med, i_med = float(np.median(nr["mag"])), float(np.median(ng["mag"])), float(np.median(ni["mag"]))
    r_p75, g_p75, i_p75 = float(np.percentile(nr["mag"], 75)), float(np.percentile(ng["mag"], 75)), float(np.percentile(ni["mag"], 75))
    r_pk_row = nr.loc[nr["mag"].idxmin()]
    g_pk_row = ng.loc[ng["mag"].idxmin()]
    i_pk_row = ni.loc[ni["mag"].idxmin()]

    gp3, rp3 = pair_gr(ng, nr, 3.0)
    gr_r = float(np.corrcoef(gp3, rp3)[0, 1])
    sn_g, sn_r = pair_gr(ng, nr, 0.6)
    dg_dr = float(np.polyfit(sn_r, sn_g, 1)[0]) if len(sn_r) >= 5 else float("nan")
    ob_mask = sn_r < 18.0
    qu_mask = sn_r > 19.2
    ob_gr = float(np.median((sn_g - sn_r)[ob_mask])) if np.any(ob_mask) else float("nan")
    qu_gr = float(np.median((sn_g - sn_r)[qu_mask])) if np.any(qu_mask) else float("nan")

    # 1,000-trial time-shuffled permutation null test on cross-band Pearson r
    rng = np.random.default_rng(42)
    shuf_ge = sum(1 for _ in range(1000) if float(np.corrcoef(rng.permutation(gp3), rp3)[0, 1]) >= gr_r)

    # Distinct ZTF DR24 outbursts (any band mag < 18.5 separated by >= 30 days)
    all_bright = clean[clean["mag"] < 18.5].sort_values("mjd")
    dr24_outbursts = []
    for row in all_bright.itertuples():
        if not dr24_outbursts or (row.mjd - dr24_outbursts[-1]["t_end"]) >= 30.0:
            dr24_outbursts.append({"t_start": float(row.mjd), "t_end": float(row.mjd), "rows": []})
        dr24_outbursts[-1]["t_end"] = float(row.mjd)
        dr24_outbursts[-1]["rows"].append((str(row.filtercode), float(row.mjd), float(row.mag)))
    ob_list = []
    for ob in dr24_outbursts:
        by_b = {}
        for fc, m, mg in ob["rows"]:
            by_b.setdefault(fc, []).append((m, mg))
        ob_list.append({
            "t_start": round(ob["t_start"], 3),
            "t_end": round(ob["t_end"], 3),
            "span_days": round(ob["t_end"] - ob["t_start"], 2),
            "n_epochs_bright": len(ob["rows"]),
            "peak_g": round(min(x[1] for x in by_b["zg"]), 3) if "zg" in by_b else None,
            "peak_r": round(min(x[1] for x in by_b["zr"]), 3) if "zr" in by_b else None,
            "peak_i": round(min(x[1] for x in by_b["zi"]), 3) if "zi" in by_b else None,
        })

    # Flagship Aug-Sep 2025 4-night tri-band eruption (MJD 60916 - 60922)
    s25 = clean[(clean["mjd"] >= 60916.0) & (clean["mjd"] <= 60922.0) & (clean["mag"] < 18.5)].sort_values("mjd")
    s25_r = nr[(nr["mjd"] >= 60916.0) & (nr["mjd"] <= 60922.0) & (nr["mag"] < 18.5)]
    s25_g = ng[(ng["mjd"] >= 60916.0) & (ng["mjd"] <= 60922.0) & (ng["mag"] < 18.5)]
    s25_i = ni[(ni["mjd"] >= 60916.0) & (ni["mjd"] <= 60922.0) & (ni["mag"] < 18.5)]
    s25_r_exp = dr[(dr["mjd"] >= 60916.0) & (dr["mjd"] <= 60922.0) & (dr["mag"] < 18.5)]
    sep2025 = {
        "t_start": round(float(s25["mjd"].min()), 3),
        "t_end": round(float(s25["mjd"].max()), 3),
        "span_days": round(float(s25["mjd"].max() - s25["mjd"].min()), 2),
        "n_epochs_total": int(len(s25)),
        "n_r_nights": int(len(s25_r)),
        "n_g_nights": int(len(s25_g)),
        "n_i_nights": int(len(s25_i)),
        "peak_g_mag": round(float(s25_g["mag"].min()), 3),
        "peak_r_mag": round(float(s25_r["mag"].min()), 3),
        "peak_i_mag": round(float(s25_i["mag"].min()), 3),
        "peak_g_minus_r": round(float(s25_g["mag"].min() - s25_r["mag"].min()), 3),
        "peak_g_minus_i": round(float(s25_g["mag"].min() - s25_i["mag"].min()), 3),
        "amp_g_from_med": round(float(g_med - s25_g["mag"].min()), 3),
        "amp_r_from_med": round(float(r_med - s25_r["mag"].min()), 3),
        "amp_i_from_med": round(float(i_med - s25_i["mag"].min()), 3),
        "split_half_odd_r_amp": round(float(r_med - s25_r_exp.iloc[0::2]["mag"].min()), 3),
        "split_half_even_r_amp": round(float(r_med - s25_r_exp.iloc[1::2]["mag"].min()), 3),
        "epochs": [
            {"mjd": round(float(r.mjd), 4), "filter": str(r.filtercode), "mag": round(float(r.mag), 3), "magerr": round(float(r.magerr), 3)}
            for r in s25.itertuples()
        ],
    }

    # Global split-half & Lomb-Scargle
    odd_r = dr.iloc[0::2]["mag"].values
    even_r = dr.iloc[1::2]["mag"].values
    fr, pr = LombScargle(dr["mjd"].values, dr["mag"].values, dr["magerr"].values).autopower(minimum_frequency=1.0/1000.0, maximum_frequency=2.0, samples_per_peak=10)
    fg, pg = LombScargle(dg["mjd"].values, dg["mag"].values, dg["magerr"].values).autopower(minimum_frequency=1.0/1000.0, maximum_frequency=2.0, samples_per_peak=10)

    # ALeRCE public-stream alerts (incl. July 2026 tri-band eruption)
    al_df = pd.read_csv(HERE / "alerce_alerts.csv")
    al_2026 = al_df[al_df["mjd"] >= 61200.0].sort_values("mjd")
    alerce_2026 = {
        "n_alerts_total": int(len(al_df)),
        "n_pos_diff": int((al_df["isdiffpos"] == 1).sum()),
        "mjd_min": round(float(al_df["mjd"].min()), 3),
        "mjd_max": round(float(al_df["mjd"].max()), 3),
        "jul2026_epochs": [
            {"mjd": round(float(r.mjd), 4), "filter": str(r.filtercode), "magpsf": round(float(r.magpsf), 3), "sigmapsf": round(float(r.sigmapsf), 3)}
            for r in al_2026.itertuples()
        ],
    }

    # Pan-STARRS1 DR2 epochs + proper-motion astrometric check
    ps1_df = pd.read_csv(HERE / "ps1_epochs.csv")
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
    ps1_2010 = ps1_df[(ps1_df["mjd"] >= 55390.0) & (ps1_df["mjd"] <= 55405.0)].sort_values("mjd")
    ps1_2010_epochs = [
        {"filter": str(r.filter), "mjd": round(float(r.mjd), 4), "psf_mag": round(float(r.psf_mag), 3), "psf_mag_err": round(float(r.psf_mag_err), 3)}
        for r in ps1_2010.itertuples()
    ]

    dt_yr = (GAIA_DR4["epoch_mjd"] - PS1_MEAN["epoch_mjd"]) / 365.25
    pred_ddec_arcsec = (GAIA_DR4["pmdec_mas_yr"] / 1000.0) * dt_yr
    obs_ddec_arcsec = (GAIA_DR4["dec"] - PS1_MEAN["dec"]) * 3600.0
    pm_tot_mas_yr = float(np.hypot(GAIA_DR4["pmra_mas_yr"], GAIA_DR4["pmdec_mas_yr"]))
    dist_kpc = 1.0 / GAIA_DR4["parallax_mas"]
    v_tan_kms = 4.74047 * (pm_tot_mas_yr / 1000.0) * (dist_kpc * 1000.0)
    abs_mg = GAIA_DR4["g_mag"] - 5.0 * np.log10(dist_kpc * 1000.0) + 5.0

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
            "min_mag": round(float(nr["mag"].min()), 3), "min_mjd": round(float(r_pk_row["mjd"]), 3),
            "median_mag": round(r_med, 3), "p75_mag": round(r_p75, 3),
            "max_mag": round(float(nr["mag"].max()), 3),
            "ptp_mag": round(float(nr["mag"].max() - nr["mag"].min()), 3),
            "amp_from_median": round(float(r_med - nr["mag"].min()), 3),
        },
        "zg": {
            "n_exp": int(len(dg)), "n_nights": int(len(ng)),
            "min_mag": round(float(ng["mag"].min()), 3), "min_mjd": round(float(g_pk_row["mjd"]), 3),
            "median_mag": round(g_med, 3), "p75_mag": round(g_p75, 3),
            "max_mag": round(float(ng["mag"].max()), 3),
            "ptp_mag": round(float(ng["mag"].max() - ng["mag"].min()), 3),
            "amp_from_median": round(float(g_med - ng["mag"].min()), 3),
        },
        "zi": {
            "n_exp": int(len(di)), "n_nights": int(len(ni)),
            "min_mag": round(float(ni["mag"].min()), 3), "min_mjd": round(float(i_pk_row["mjd"]), 3),
            "median_mag": round(i_med, 3), "p75_mag": round(i_p75, 3),
            "max_mag": round(float(ni["mag"].max()), 3),
            "ptp_mag": round(float(ni["mag"].max() - ni["mag"].min()), 3),
            "amp_from_median": round(float(i_med - ni["mag"].min()), 3),
        },
        "dual_band": {
            "n_pairs_3d": int(len(gp3)),
            "pearson_r_3d": round(gr_r, 4),
            "perm_trials": 1000,
            "perm_ge_observed": int(shuf_ge),
            "perm_p_upper": round((shuf_ge + 1) / 1001.0, 4),
            "n_same_night_pairs": int(len(sn_r)),
            "dg_dr_slope": round(dg_dr, 3),
            "outburst_median_g_minus_r": round(ob_gr, 3),
            "quiescent_median_g_minus_r": round(qu_gr, 3),
        },
        "dr24_outbursts": ob_list,
        "sep2025_eruption": sep2025,
        "alerce_alerts": alerce_2026,
        "global_split_half": {
            "odd_r_ptp_mag": round(float(np.max(odd_r) - np.min(odd_r)), 3),
            "even_r_ptp_mag": round(float(np.max(even_r) - np.min(even_r)), 3),
        },
        "lomb_scargle": {
            "zr_max_power": round(float(np.max(pr)), 4),
            "zr_best_period_d": round(float(1.0 / fr[int(np.argmax(pr))]), 3),
            "zg_max_power": round(float(np.max(pg)), 4),
            "zg_best_period_d": round(float(1.0 / fg[int(np.argmax(pg))]), 3),
        },
        "ps1_dr2": {
            "objID": PS1_MEAN["objID"],
            "objName": PS1_MEAN["objName"],
            "n_epochs_total": int(len(ps1_df)),
            "mjd_min": round(float(ps1_df["mjd"].min()), 2),
            "mjd_max": round(float(ps1_df["mjd"].max()), 2),
            "median_psf_minus_kron": PS1_MEAN["median_psf_minus_kron"],
            "bands": ps1_bands,
            "jul2010_eruption": ps1_2010_epochs,
        },
        "astrometry_kinematics": {
            "dt_gaia_minus_ps1_yr": round(dt_yr, 2),
            "pm_tot_mas_yr": round(pm_tot_mas_yr, 3),
            "pred_ddec_arcsec": round(pred_ddec_arcsec, 4),
            "obs_ddec_arcsec": round(obs_ddec_arcsec, 4),
            "pm_residual_arcsec": round(abs(obs_ddec_arcsec - pred_ddec_arcsec), 4),
            "nominal_dist_kpc": round(dist_kpc, 2),
            "nominal_vtan_kms": round(v_tan_kms, 1),
            "nominal_abs_mg": round(abs_mg, 2),
        },
        "neighbor_control": nb_summary,
        "plot_series": {
            "zr": [[round(float(r.mjd), 3), round(float(r.mag), 3)] for r in nr.itertuples()],
            "zg": [[round(float(r.mjd), 3), round(float(r.mag), 3)] for r in ng.itertuples()],
            "zi": [[round(float(r.mjd), 3), round(float(r.mag), 3)] for r in ni.itertuples()],
        },
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
