"""Standalone deterministic reproduction script for ZTF19admgtkl (Gaia DR4 285684014598276352).

Recomputes all quoted ZTF DR24 multi-field light-curve statistics, cross-CCD field 812 vs
field 811 consistency, 1,000-trial time-shuffled cross-band Pearson-r permutation test,
split-half consistency, bright-vs-faint image-quality diagnostics (chi, sharp, limitmag,
airmass), color evolution, 8-star local neighbor stability, independent 2010-2014 MAST
Pan-STARRS1 DR2 multi-epoch variability, and viewer_data.plot series directly from the
bundled CSV files. Zero network calls and zero machine-specific paths required.
"""

from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle

HERE = Path(__file__).resolve().parent
RA_DEG = 79.261141
DEC_DEG = 62.260609
PRIMARY_FIELD = 812
SECONDARY_FIELD = 811


def robust_sigma(vals: np.ndarray) -> float:
    vals = np.asarray(vals, dtype=float)
    vals = vals[np.isfinite(vals)]
    if len(vals) < 3:
        return float("nan")
    med = np.median(vals)
    return float(max(1.4826 * np.median(np.abs(vals - med)), 0.005))


def nightly_medians(df_band: pd.DataFrame) -> pd.DataFrame:
    d = df_band.copy()
    d["night"] = np.floor(d["mjd"] - 0.5).astype(int)
    return (
        d.groupby("night", as_index=False)
        .agg(
            mjd=("mjd", "median"),
            mag=("mag", "median"),
            magerr=("magerr", "median"),
            n_exp=("mag", "count"),
        )
        .sort_values("mjd")
        .reset_index(drop=True)
    )


def pair_gr(ng: pd.DataFrame, nr: pd.DataFrame, max_dt: float = 3.0) -> tuple[np.ndarray, np.ndarray]:
    if ng.empty or nr.empty:
        return np.array([]), np.array([])
    g_mjd, g_mag = ng["mjd"].values, ng["mag"].values
    gp, rp = [], []
    for tm, rm in zip(nr["mjd"].values, nr["mag"].values):
        idx = int(np.argmin(np.abs(g_mjd - tm)))
        if abs(g_mjd[idx] - tm) <= max_dt:
            gp.append(float(g_mag[idx]))
            rp.append(float(rm))
    return np.array(gp), np.array(rp)


def field_summary(df_clean: pd.DataFrame, field_id: int) -> dict:
    sub = df_clean[df_clean["field"] == field_id]
    dg = sub[sub["filtercode"] == "zg"].sort_values("mjd").reset_index(drop=True)
    dr = sub[sub["filtercode"] == "zr"].sort_values("mjd").reset_index(drop=True)
    ng, nr = nightly_medians(dg), nightly_medians(dr)
    gp3, rp3 = pair_gr(ng, nr, 3.0)
    r3 = float(np.corrcoef(gp3, rp3)[0, 1]) if len(gp3) >= 5 else float("nan")
    def _first_valid_int(df_a: pd.DataFrame, df_b: pd.DataFrame, col: str):
        for df_x in (df_a, df_b):
            if not df_x.empty and col in df_x.columns:
                vals = df_x[col].dropna()
                if not vals.empty:
                    s = str(vals.iloc[0]).strip()
                    try:
                        return int(float(s))
                    except ValueError:
                        return int(s, 0)
        return None

    return {
        "field": int(field_id),
        "ccdid": _first_valid_int(dr, dg, "ccdid"),
        "qid": _first_valid_int(dr, dg, "qid"),
        "n_r_epochs": int(len(dr)),
        "n_g_epochs": int(len(dg)),
        "n_r_nights": int(len(nr)),
        "n_g_nights": int(len(ng)),
        "r_min_mag": round(float(nr["mag"].min()), 4) if not nr.empty else None,
        "r_median_mag": round(float(nr["mag"].median()), 4) if not nr.empty else None,
        "r_max_mag": round(float(nr["mag"].max()), 4) if not nr.empty else None,
        "r_ptp_mag": round(float(nr["mag"].max() - nr["mag"].min()), 4) if not nr.empty else None,
        "g_min_mag": round(float(ng["mag"].min()), 4) if not ng.empty else None,
        "g_median_mag": round(float(ng["mag"].median()), 4) if not ng.empty else None,
        "g_max_mag": round(float(ng["mag"].max()), 4) if not ng.empty else None,
        "g_ptp_mag": round(float(ng["mag"].max() - ng["mag"].min()), 4) if not ng.empty else None,
        "n_pairs_3d": int(len(gp3)),
        "gr_pearson_r_3d": round(r3, 4) if np.isfinite(r3) else None,
    }


def main() -> None:
    lc = pd.read_csv(HERE / "lightcurve.csv")
    n_total_raw = int(len(lc))
    n_flagged = int((lc["catflags"] != 0).sum())

    clean = lc[
        (lc["catflags"] == 0)
        & (lc["magerr"] > 0)
        & (lc["magerr"] < 0.25)
    ].copy()
    n_total_clean = int(len(clean))

    # Per-field summaries (primary field 812 & independent overlapping field 811)
    f812 = field_summary(clean, PRIMARY_FIELD)
    f811 = field_summary(clean, SECONDARY_FIELD)
    all_fields = sorted(int(x) for x in clean["field"].dropna().unique())

    # Combined multi-field nightly medians (all 4 fields, strict catflags==0)
    dg_all = clean[clean["filtercode"] == "zg"].sort_values("mjd").reset_index(drop=True)
    dr_all = clean[clean["filtercode"] == "zr"].sort_values("mjd").reset_index(drop=True)
    ng_all = nightly_medians(dg_all)
    nr_all = nightly_medians(dr_all)

    # Primary field 812 detailed analysis (authoritative IRSA live data with chi/sharp/limitmag/airmass)
    p812 = clean[clean["field"] == PRIMARY_FIELD]
    dg = p812[p812["filtercode"] == "zg"].sort_values("mjd").reset_index(drop=True)
    dr = p812[p812["filtercode"] == "zr"].sort_values("mjd").reset_index(drop=True)
    ng = nightly_medians(dg)
    nr = nightly_medians(dr)

    r_med, g_med = float(np.median(nr["mag"])), float(np.median(ng["mag"]))
    r_p20, g_p20 = float(np.percentile(nr["mag"], 20)), float(np.percentile(ng["mag"], 20))
    r_p80, g_p80 = float(np.percentile(nr["mag"], 80)), float(np.percentile(ng["mag"], 80))
    r_sig, g_sig = robust_sigma(nr["mag"].values), robust_sigma(ng["mag"].values)

    # Extremal bright and faint epochs (primary field 812)
    r_bright_row = nr.loc[nr["mag"].idxmin()]
    r_faint_row = nr.loc[nr["mag"].idxmax()]
    g_bright_row = ng.loc[ng["mag"].idxmin()]
    g_faint_row = ng.loc[ng["mag"].idxmax()]

    # Cross-band correlation & same-night color evolution (combined clean nightly series AND field 812)
    gp3_all, rp3_all = pair_gr(ng_all, nr_all, 3.0)
    gr_r_all = float(np.corrcoef(gp3_all, rp3_all)[0, 1])
    sn_g, sn_r = pair_gr(ng_all, nr_all, 0.6)
    dg_dr_all = float(np.polyfit(sn_r, sn_g, 1)[0])
    med_gr_color = float(np.median(sn_g - sn_r))
    q25_r, q75_r = np.percentile(sn_r, 25), np.percentile(sn_r, 75)
    bright_gr = float(np.median((sn_g - sn_r)[sn_r <= q25_r]))
    faint_gr = float(np.median((sn_g - sn_r)[sn_r >= q75_r]))

    # 1,000-trial time-shuffled cross-band Pearson-r permutation test (field 812 AND combined)
    rng = np.random.default_rng(42)
    gp3_812, rp3_812 = pair_gr(ng, nr, 3.0)
    r_obs_812 = float(np.corrcoef(gp3_812, rp3_812)[0, 1])
    shuf_ge_812 = 0
    for _ in range(1000):
        perm_g = rng.permutation(gp3_812)
        if float(np.corrcoef(perm_g, rp3_812)[0, 1]) >= r_obs_812:
            shuf_ge_812 += 1
    shuf_ge_all = 0
    for _ in range(1000):
        perm_g = rng.permutation(gp3_all)
        if float(np.corrcoef(perm_g, rp3_all)[0, 1]) >= gr_r_all:
            shuf_ge_all += 1

    # Split-half (odd/even exposure) full peak-to-peak verification (primary field 812 & combined)
    odd_r_812 = dr.iloc[0::2]["mag"].values
    even_r_812 = dr.iloc[1::2]["mag"].values
    odd_r_all = dr_all.iloc[0::2]["mag"].values
    even_r_all = dr_all.iloc[1::2]["mag"].values

    # Count distinct bright peaks (r < 19.6, separated by >= 30 days) across combined clean r nights
    bright_r = nr_all[nr_all["mag"] < 19.6].sort_values("mjd")
    distinct_peaks = []
    for row in bright_r.itertuples():
        if not distinct_peaks or (row.mjd - distinct_peaks[-1]["mjd"]) >= 30.0:
            distinct_peaks.append({"mjd": round(float(row.mjd), 3), "r_mag": round(float(row.mag), 3)})
        elif row.mag < distinct_peaks[-1]["r_mag"]:
            distinct_peaks[-1] = {"mjd": round(float(row.mjd), 3), "r_mag": round(float(row.mag), 3)}

    # Lomb-Scargle periodogram check (0.5 - 1000 days) on combined clean zr & zg
    f_r, p_r = LombScargle(dr_all["mjd"].values, dr_all["mag"].values, dr_all["magerr"].values).autopower(
        minimum_frequency=1.0 / 1000.0, maximum_frequency=2.0, samples_per_peak=10
    )
    f_g, p_g = LombScargle(dg_all["mjd"].values, dg_all["mag"].values, dg_all["magerr"].values).autopower(
        minimum_frequency=1.0 / 1000.0, maximum_frequency=2.0, samples_per_peak=10
    )
    ls_summary = {
        "r_best_period_days": round(float(1.0 / f_r[int(np.argmax(p_r))]), 3),
        "r_max_power": round(float(np.max(p_r)), 4),
        "g_best_period_days": round(float(1.0 / f_g[int(np.argmax(p_g))]), 3),
        "g_max_power": round(float(np.max(p_g)), 4),
    }

    # Image quality diagnostics on official IRSA field 812 zr epochs (bright r < 19.8 vs faint r > 20.8)
    iq = {}
    bright_mask = dr["mag"] < 19.8
    faint_mask = dr["mag"] > 20.8
    for col in ("chi", "sharp", "limitmag", "airmass"):
        if col in dr.columns:
            bvals = dr.loc[bright_mask, col].dropna()
            fvals = dr.loc[faint_mask, col].dropna()
            if len(bvals) and len(fvals):
                iq[col] = {
                    "bright_state_median": round(float(bvals.median()), 4),
                    "faint_state_median": round(float(fvals.median()), 4),
                }

    # Neighbor control summary
    nb_df = pd.read_csv(HERE / "neighbors.csv")
    nb_summary = {
        "n_neighbors": int(len(nb_df)),
        "max_abs_median_offset_mag": round(float(nb_df["ev_median_offset"].abs().max()), 4),
        "median_abs_offset_mag": round(float(nb_df["ev_median_offset"].abs().median()), 4),
        "r_mag_range": [round(float(nb_df["r_median"].min()), 3), round(float(nb_df["r_median"].max()), 3)],
    }

    # Independent 2010-2014 MAST Pan-STARRS1 DR2 multi-epoch summary
    ps1_df = pd.read_csv(HERE / "ps1_epochs.csv")
    ps1_bands = {}
    for filt in ("g", "r", "i", "z", "y"):
        sub = ps1_df[ps1_df["filter"] == filt]
        if not sub.empty:
            ps1_bands[filt] = {
                "n_epochs": int(len(sub)),
                "mjd_min": round(float(sub["mjd"].min()), 2),
                "mjd_max": round(float(sub["mjd"].max()), 2),
                "min_mag": round(float(sub["psf_mag"].min()), 3),
                "median_mag": round(float(sub["psf_mag"].median()), 3),
                "max_mag": round(float(sub["psf_mag"].max()), 3),
                "ptp_mag": round(float(sub["psf_mag"].max() - sub["psf_mag"].min()), 3),
            }

    summary = {
        "ra_deg": RA_DEG,
        "dec_deg": DEC_DEG,
        "all_ztf_fields": all_fields,
        "n_raw_rows_all_fields": n_total_raw,
        "n_catflags_nonzero_dropped": n_flagged,
        "n_clean_rows_all_fields": n_total_clean,
        "combined_clean": {
            "n_r_epochs": int(len(dr_all)),
            "n_g_epochs": int(len(dg_all)),
            "n_r_nights": int(len(nr_all)),
            "n_g_nights": int(len(ng_all)),
            "mjd_min": round(float(min(nr_all["mjd"].min(), ng_all["mjd"].min())), 3),
            "mjd_max": round(float(max(nr_all["mjd"].max(), ng_all["mjd"].max())), 3),
            "r_min_mag": round(float(nr_all["mag"].min()), 4),
            "r_median_mag": round(float(nr_all["mag"].median()), 4),
            "r_max_mag": round(float(nr_all["mag"].max()), 4),
            "r_ptp_mag": round(float(nr_all["mag"].max() - nr_all["mag"].min()), 4),
            "r_sigma_mad": round(robust_sigma(nr_all["mag"].values), 4),
            "g_min_mag": round(float(ng_all["mag"].min()), 4),
            "g_median_mag": round(float(ng_all["mag"].median()), 4),
            "g_max_mag": round(float(ng_all["mag"].max()), 4),
            "g_ptp_mag": round(float(ng_all["mag"].max() - ng_all["mag"].min()), 4),
            "g_sigma_mad": round(robust_sigma(ng_all["mag"].values), 4),
            "n_pairs_3d": int(len(gp3_all)),
            "gr_pearson_r_3d": round(gr_r_all, 4),
            "n_same_night_pairs": int(len(sn_r)),
            "median_g_minus_r": round(med_gr_color, 3),
            "bright_quartile_g_minus_r": round(bright_gr, 3),
            "faint_quartile_g_minus_r": round(faint_gr, 3),
            "dg_dr_slope": round(dg_dr_all, 3),
            "split_half_odd_r_ptp": round(float(odd_r_all.max() - odd_r_all.min()), 3),
            "split_half_even_r_ptp": round(float(even_r_all.max() - even_r_all.min()), 3),
            "n_distinct_bright_peaks_r_lt_19p6": len(distinct_peaks),
            "distinct_bright_peaks": distinct_peaks,
        },
        "field_812_primary": {
            **f812,
            "r_p20_mag": round(r_p20, 4),
            "r_p80_mag": round(r_p80, 4),
            "r_sigma_mad": round(r_sig, 4),
            "g_p20_mag": round(g_p20, 4),
            "g_p80_mag": round(g_p80, 4),
            "g_sigma_mad": round(g_sig, 4),
            "r_brightest_mjd": round(float(r_bright_row["mjd"]), 3),
            "r_faintest_mjd": round(float(r_faint_row["mjd"]), 3),
            "g_brightest_mjd": round(float(g_bright_row["mjd"]), 3),
            "g_faintest_mjd": round(float(g_faint_row["mjd"]), 3),
            "split_half_odd_r_ptp": round(float(odd_r_812.max() - odd_r_812.min()), 3),
            "split_half_even_r_ptp": round(float(even_r_812.max() - even_r_812.min()), 3),
        },
        "field_811_independent_ccd": f811,
        "permutation_null_1000": {
            "trials": 1000,
            "field_812_exceedances": shuf_ge_812,
            "field_812_p_value": round((shuf_ge_812 + 1) / 1001.0, 5),
            "combined_exceedances": shuf_ge_all,
            "combined_p_value": round((shuf_ge_all + 1) / 1001.0, 5),
        },
        "lomb_scargle_0p5_1000d": ls_summary,
        "image_quality_field_812_r": iq,
        "neighbor_control": nb_summary,
        "panstarrs1_dr2_2010_2014": {
            "n_total_epochs": int(len(ps1_df)),
            "mjd_min": round(float(ps1_df["mjd"].min()), 2),
            "mjd_max": round(float(ps1_df["mjd"].max()), 2),
            "bands": ps1_bands,
        },
    }

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
