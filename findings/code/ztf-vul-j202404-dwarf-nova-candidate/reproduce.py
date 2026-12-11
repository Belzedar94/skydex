"""Standalone deterministic reproduction script for ZTF20aacdugl (Gaia DR4 1829299998132187008).

Recomputes every quoted ZTF DR24 light-curve statistic, outburst peak list, June 2025
superoutburst metrics, dual-band correlation, 1,000-trial time-shuffled permutation null
test, split-half odd/even check, Lomb-Scargle aperiodicity test, PSF image-quality
diagnostics, and outburst-matched local CCD neighbor stability directly from the bundled
CSV files. Zero network calls and zero local paths required.
"""

from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle

HERE = Path(__file__).resolve().parent
RA_DEG = 306.018005
DEC_DEG = 22.511382
PRIMARY_FIELD = 641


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

    r_q = float(np.percentile(nr_all["mag"], 75))
    g_q = float(np.percentile(ng_all["mag"], 75))
    r_pk_row = nr_all.loc[nr_all["mag"].idxmin()]
    g_pk_row = ng_all.loc[ng_all["mag"].idxmin()]

    gp3, rp3 = pair_gr(ng_all, nr_all, 3.0)
    gr_r = float(np.corrcoef(gp3, rp3)[0, 1])
    sn_g, sn_r = pair_gr(ng_all, nr_all, 0.6)
    dg_dr = float(np.polyfit(sn_r, sn_g, 1)[0]) if len(sn_r) >= 5 else float("nan")
    ob_mask = sn_r < 19.5
    qu_mask = sn_r > 21.0
    ob_gr = float(np.median((sn_g - sn_r)[ob_mask])) if np.any(ob_mask) else float("nan")
    qu_gr = float(np.median((sn_g - sn_r)[qu_mask])) if np.any(qu_mask) else float("nan")

    # 1,000-trial time-shuffled permutation null test on cross-band Pearson r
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
    for ob in outbursts:
        subg = ng_all[(ng_all["mjd"] >= ob["t_start"] - 5.0) & (ng_all["mjd"] <= ob["t_end"] + 5.0) & (ng_all["mag"] < 19.8)]
        ob["n_g_nights"] = int(len(subg))
        ob["peak_g"] = round(float(subg["mag"].min()), 3) if not subg.empty else None

    # June 2025 flagship outburst window (MJD 60840 - 60862)
    j25_r = nr_all[(nr_all["mjd"] >= 60840.0) & (nr_all["mjd"] <= 60862.0) & (nr_all["mag"] < 20.5)]
    j25_g = ng_all[(ng_all["mjd"] >= 60840.0) & (ng_all["mjd"] <= 60862.0) & (ng_all["mag"] < 20.5)]
    j25_r_exp = dr_all[(dr_all["mjd"] >= 60840.0) & (dr_all["mjd"] <= 60862.0) & (dr_all["mag"] < 20.5)]
    june2025 = {
        "t_start": round(float(min(j25_r["mjd"].min(), j25_g["mjd"].min())), 3),
        "t_end": round(float(max(j25_r["mjd"].max(), j25_g["mjd"].max())), 3),
        "span_days": round(float(max(j25_r["mjd"].max(), j25_g["mjd"].max()) - min(j25_r["mjd"].min(), j25_g["mjd"].min())), 2),
        "n_r_nights": int(len(j25_r)),
        "n_g_nights": int(len(j25_g)),
        "peak_r_mag": round(float(j25_r["mag"].min()), 4),
        "peak_g_mag": round(float(j25_g["mag"].min()), 4),
        "amp_r_from_p75": round(float(r_q - j25_r["mag"].min()), 3),
        "amp_g_from_p75": round(float(g_q - j25_g["mag"].min()), 3),
        "split_half_odd_r_amp": round(float(r_q - j25_r_exp.iloc[0::2]["mag"].min()), 3),
        "split_half_even_r_amp": round(float(r_q - j25_r_exp.iloc[1::2]["mag"].min()), 3),
    }

    # Global split-half & Lomb-Scargle
    odd_r = dr_all.iloc[0::2]["mag"].values
    even_r = dr_all.iloc[1::2]["mag"].values
    fr, pr = LombScargle(dr_all["mjd"].values, dr_all["mag"].values, dr_all["magerr"].values).autopower(minimum_frequency=1.0/1000.0, maximum_frequency=2.0, samples_per_peak=10)
    fg, pg = LombScargle(dg_all["mjd"].values, dg_all["mag"].values, dg_all["magerr"].values).autopower(minimum_frequency=1.0/1000.0, maximum_frequency=2.0, samples_per_peak=10)

    # Image quality on official IRSA rows
    iq = {}
    ob_exp = dr_all["mag"] < 19.5
    qu_exp = dr_all["mag"] > 21.0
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
    ps1_bright = ps1_df[ps1_df["psf_mag"] < 20.0].sort_values("mjd")
    ps1_outburst_epochs = [
        {"filter": str(r.filter), "mjd": round(float(r.mjd), 3), "psf_mag": round(float(r.psf_mag), 3)}
        for r in ps1_bright.itertuples()
    ]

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
        "june_2025_superoutburst": june2025,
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
        "panstarrs1_dr2_2009_2013": {
            "objid": 135013060180324162,
            "n_total_epochs": int(len(ps1_df)),
            "mjd_min": round(float(ps1_df["mjd"].min()), 2),
            "mjd_max": round(float(ps1_df["mjd"].max()), 2),
            "bands": ps1_bands,
            "bright_outburst_epochs_lt_20": ps1_outburst_epochs,
        },
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
