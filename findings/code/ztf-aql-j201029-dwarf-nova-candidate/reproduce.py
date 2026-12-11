"""Standalone deterministic reproduction script for ZTF21acabijj (PSO J302.6223-02.1462).

Recomputes every quoted ZTF DR24 light-curve statistic, outburst peak list, dual-band
correlation, 1,000-trial time-shuffled cross-band permutation test, split-half check,
Lomb-Scargle aperiodicity test, PSF image-quality diagnostics, outburst-matched local
CCD neighbor stability, and independent 2010-2014 MAST Pan-STARRS1 DR2 outburst metrics
directly from the bundled CSV files. Zero network calls and zero local paths required.
"""

from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle

HERE = Path(__file__).resolve().parent
RA_DEG = 302.622346
DEC_DEG = -2.146220
PRIMARY_FIELD = 439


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

    dg_all = clean[clean["filtercode"] == "zg"].sort_values("mjd").reset_index(drop=True)
    dr_all = clean[clean["filtercode"] == "zr"].sort_values("mjd").reset_index(drop=True)
    ng_all = nightly_medians(dg_all)
    nr_all = nightly_medians(dr_all)

    p_clean = clean[clean["field"] == PRIMARY_FIELD]
    dg = p_clean[p_clean["filtercode"] == "zg"].sort_values("mjd").reset_index(drop=True)
    dr = p_clean[p_clean["filtercode"] == "zr"].sort_values("mjd").reset_index(drop=True)
    ng = nightly_medians(dg)
    nr = nightly_medians(dr)

    # Quiescent baseline (75th percentile) & brightest peak
    r_q = float(np.percentile(nr_all["mag"], 75))
    g_q = float(np.percentile(ng_all["mag"], 75))
    r_pk_row = nr_all.loc[nr_all["mag"].idxmin()]
    g_pk_row = ng_all.loc[ng_all["mag"].idxmin()]

    # Cross-band correlation & same-night color
    gp3, rp3 = pair_gr(ng_all, nr_all, 3.0)
    gr_r = float(np.corrcoef(gp3, rp3)[0, 1])
    sn_g, sn_r = pair_gr(ng_all, nr_all, 0.6)
    dg_dr = float(np.polyfit(sn_r, sn_g, 1)[0]) if len(sn_r) >= 5 else float("nan")
    ob_mask = sn_r < 19.6
    qu_mask = sn_r > 20.8
    ob_gr = float(np.median((sn_g - sn_r)[ob_mask])) if np.any(ob_mask) else float("nan")
    qu_gr = float(np.median((sn_g - sn_r)[qu_mask])) if np.any(qu_mask) else float("nan")

    # 1,000-trial time-shuffled permutation test on cross-band Pearson r
    rng = np.random.default_rng(42)
    shuf_ge = sum(1 for _ in range(1000) if float(np.corrcoef(rng.permutation(gp3), rp3)[0, 1]) >= gr_r)

    # Distinct outbursts (r < 19.6 separated by >= 30 days)
    ob_nights = nr_all[nr_all["mag"] < 19.6].sort_values("mjd")
    outbursts = []
    for row in ob_nights.itertuples():
        if not outbursts or (row.mjd - outbursts[-1]["t_end"]) >= 30.0:
            outbursts.append({"t_start": round(float(row.mjd), 3), "t_end": round(float(row.mjd), 3), "peak_mjd": round(float(row.mjd), 3), "peak_r": round(float(row.mag), 3), "n_r_nights": 1})
        else:
            outbursts[-1]["t_end"] = round(float(row.mjd), 3)
            outbursts[-1]["n_r_nights"] += 1
            if row.mag < outbursts[-1]["peak_r"]:
                outbursts[-1]["peak_r"] = round(float(row.mag), 3)
                outbursts[-1]["peak_mjd"] = round(float(row.mjd), 3)
    # Match concurrent zg peak within +/- 5d for each outburst
    for ob in outbursts:
        subg = ng_all[(ng_all["mjd"] >= ob["t_start"] - 5.0) & (ng_all["mjd"] <= ob["t_end"] + 5.0) & (ng_all["mag"] < 19.8)]
        ob["n_g_nights"] = int(len(subg))
        ob["peak_g"] = round(float(subg["mag"].min()), 3) if not subg.empty else None

    # Split-half odd/even peak-to-peak
    odd_r = dr_all.iloc[0::2]["mag"].values
    even_r = dr_all.iloc[1::2]["mag"].values

    # Lomb-Scargle periodogram (0.5 - 1000 d)
    fr, pr = LombScargle(dr_all["mjd"].values, dr_all["mag"].values, dr_all["magerr"].values).autopower(minimum_frequency=1.0/1000.0, maximum_frequency=2.0, samples_per_peak=10)
    fg, pg = LombScargle(dg_all["mjd"].values, dg_all["mag"].values, dg_all["magerr"].values).autopower(minimum_frequency=1.0/1000.0, maximum_frequency=2.0, samples_per_peak=10)

    # Image quality on official IRSA rows (outburst r < 19.6 vs quiescent r > 20.8)
    iq = {}
    ob_exp = dr_all["mag"] < 19.6
    qu_exp = dr_all["mag"] > 20.8
    for col in ("chi", "sharp", "limitmag", "airmass"):
        if col in dr_all.columns:
            b = dr_all.loc[ob_exp, col].dropna()
            q = dr_all.loc[qu_exp, col].dropna()
            if len(b) and len(q):
                iq[col] = {"outburst_median": round(float(b.median()), 4), "quiescent_median": round(float(q.median()), 4)}

    # Neighbor control
    nb_df = pd.read_csv(HERE / "neighbors.csv")
    nb_summary = {
        "n_neighbors": int(len(nb_df)),
        "r_mag_range": [round(float(nb_df["r_median"].min()), 3), round(float(nb_df["r_median"].max()), 3)],
        "max_abs_median_offset_mag": round(float(nb_df["ev_median_offset"].abs().max()), 4),
        "median_abs_offset_mag": round(float(nb_df["ev_median_offset"].abs().median()), 4),
        "max_single_night_offset_mag": round(float(nb_df["ev_max_abs_offset"].max()), 4),
    }

    # Independent 2010-2014 Pan-STARRS1 DR2 epochs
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
        "primary_field": PRIMARY_FIELD,
        "n_raw_rows": n_raw,
        "n_catflags_nonzero_dropped": n_flagged,
        "n_clean_rows": int(len(clean)),
        "combined_clean": {
            "n_r_epochs": int(len(dr_all)),
            "n_g_epochs": int(len(dg_all)),
            "n_r_nights": int(len(nr_all)),
            "n_g_nights": int(len(ng_all)),
            "mjd_min": round(float(min(nr_all["mjd"].min(), ng_all["mjd"].min())), 3),
            "mjd_max": round(float(max(nr_all["mjd"].max(), ng_all["mjd"].max())), 3),
            "r_quiescent_p75": round(r_q, 4),
            "g_quiescent_p75": round(g_q, 4),
            "r_min_mag": round(float(nr_all["mag"].min()), 4),
            "r_max_mag": round(float(nr_all["mag"].max()), 4),
            "r_ptp_mag": round(float(nr_all["mag"].max() - nr_all["mag"].min()), 4),
            "r_amp_from_p75": round(float(r_q - nr_all["mag"].min()), 4),
            "g_min_mag": round(float(ng_all["mag"].min()), 4),
            "g_max_mag": round(float(ng_all["mag"].max()), 4),
            "g_ptp_mag": round(float(ng_all["mag"].max() - ng_all["mag"].min()), 4),
            "g_amp_from_p75": round(float(g_q - ng_all["mag"].min()), 4),
            "r_brightest_mjd": round(float(r_pk_row["mjd"]), 3),
            "g_brightest_mjd": round(float(g_pk_row["mjd"]), 3),
            "n_pairs_3d": int(len(gp3)),
            "gr_pearson_r_3d": round(gr_r, 4),
            "n_same_night_pairs": int(len(sn_r)),
            "outburst_median_g_minus_r": round(ob_gr, 3) if np.isfinite(ob_gr) else None,
            "quiescent_median_g_minus_r": round(qu_gr, 3) if np.isfinite(qu_gr) else None,
            "dg_dr_slope": round(dg_dr, 3) if np.isfinite(dg_dr) else None,
            "split_half_odd_r_ptp": round(float(odd_r.max() - odd_r.min()), 3),
            "split_half_even_r_ptp": round(float(even_r.max() - even_r.min()), 3),
        },
        "primary_field_439": {
            "n_r_nights": int(len(nr)),
            "n_g_nights": int(len(ng)),
            "r_min_mag": round(float(nr["mag"].min()), 4),
            "r_max_mag": round(float(nr["mag"].max()), 4),
            "r_ptp_mag": round(float(nr["mag"].max() - nr["mag"].min()), 4),
            "g_min_mag": round(float(ng["mag"].min()), 4),
            "g_max_mag": round(float(ng["mag"].max()), 4),
            "g_ptp_mag": round(float(ng["mag"].max() - ng["mag"].min()), 4),
        },
        "n_distinct_outbursts_r_lt_19p6": len(outbursts),
        "outbursts": outbursts,
        "permutation_null_1000": {
            "trials": 1000,
            "exceedances": shuf_ge,
            "p_value": round((shuf_ge + 1) / 1001.0, 5),
        },
        "lomb_scargle_0p5_1000d": {
            "r_best_period_days": round(float(1.0 / fr[int(np.argmax(pr))]), 3),
            "r_max_power": round(float(np.max(pr)), 4),
            "g_best_period_days": round(float(1.0 / fg[int(np.argmax(pg))]), 3),
            "g_max_power": round(float(np.max(pg)), 4),
        },
        "image_quality_r": iq,
        "neighbor_control_outburst_matched": nb_summary,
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
