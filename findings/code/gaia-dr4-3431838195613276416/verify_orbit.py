#!/usr/bin/env python3
"""Independent verification & eccentric orbital fit for Gaia DR4 3431838195613276416 (ZTF18abzbdvf).

Pulls public archival data live from ESA Gaia DR4 (TAP + bulk EpochPhotometry CDN),
Caltech ZTF IRSA light curves, and ALeRCE ZTF alert detections. Runs:
  1. Gaia DR4 15" neighbor & flux-dilution bound check (asserts exact target source_id)
  2. Per-ZTF-oid baseline normalization (controls for per-field/CCD zero-point offsets)
  3. Blind coarse period scan over [0.5, 60] d on eclipse nights followed by fine eccentric fit + bootstrap
  4. Odd vs even cycle check (rules out 2P = 60.8 d)
  5. 1,000-permutation conditional phase-alignment check at the fitted ephemeris
  6. Writes compact results.json (every quoted number in the finding markdown derives from this file).
"""

from __future__ import annotations

import io
import json
import math
import os
from pathlib import Path

import numpy as np
import pandas as pd
import requests

SOURCE_ID = 3431838195613276416
ZTF_OID = "ZTF18abzbdvf"
REGION = "5331"
RA_DEG = 95.16876
DEC_DEG = 25.36728
DIP_SPAN_THRESH_MAG = 0.12
UA = {"User-Agent": "skydex-gaia-3431838195613276416/1.1"}


def fetch_gaia_source_and_neighbors() -> tuple[dict, list[dict]]:
    q = (
        "SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax, parallax_error, ruwe, "
        "ipd_frac_multi_peak, ipd_frac_odd_win, ipd_gof_harmonic_amplitude, "
        "teff, logg, mh, ag, phot_variable_flag, "
        f"DISTANCE(POINT(ra, dec), POINT({RA_DEG}, {DEC_DEG}))*3600 AS sep_arcsec "
        "FROM gaiadr4.gaia_source "
        f"WHERE 1=CONTAINS(POINT(ra, dec), CIRCLE({RA_DEG}, {DEC_DEG}, 0.0042)) ORDER BY sep_arcsec"
    )
    r = requests.post(
        "https://gea.esac.esa.int/tap-server/tap/sync",
        data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": q},
        timeout=45,
        headers=UA,
    )
    r.raise_for_status()
    d = r.json()
    cols = [m["name"] for m in d["metadata"]]
    rows = [dict(zip(cols, row, strict=True)) for row in d["data"]]
    target = next((row for row in rows if int(row["source_id"]) == SOURCE_ID), None)
    if target is None:
        raise RuntimeError(f"Target Gaia DR4 {SOURCE_ID} not found in TAP cone query")
    others = [row for row in rows if int(row["source_id"]) != SOURCE_ID]
    return target, others


def fetch_gaia_epoch_photometry(cache_parquet: Path | None = None) -> pd.DataFrame:
    if cache_parquet is not None and cache_parquet.exists():
        ep = pd.read_parquet(cache_parquet)
    else:
        url = (
            "https://cdn.gea.esac.esa.int/Gaia/gdr4/Photometry/EpochPhotometry/"
            f"data/region={REGION}/sector_001/EpochPhotometry_{REGION}_001_001.parquet"
        )
        r = requests.get(url, timeout=180, headers=UA)
        r.raise_for_status()
        ep = pd.read_parquet(io.BytesIO(r.content))
    sub = ep[ep["source_id"] == SOURCE_ID].sort_values("g_obs_time").copy()
    # Gaia TCB days since JD 2455197.5 -> MJD = t_gaia + 55197.0
    sub["mjd"] = sub["g_obs_time"].to_numpy(float) + 55197.0
    sub["dg"] = sub["g_mag"] - float(np.nanmedian(sub["g_mag"]))
    sub["dbp"] = sub["bp_mag"] - float(np.nanmedian(sub["bp_mag"]))
    sub["drp"] = sub["rp_mag"] - float(np.nanmedian(sub["rp_mag"]))
    return sub


def fetch_ztf_irsa() -> pd.DataFrame:
    r = requests.get(
        "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves",
        params={"POS": f"CIRCLE {RA_DEG} {DEC_DEG} 0.00055", "BAD_CATFLAGS_MASK": "32768", "FORMAT": "CSV"},
        timeout=60,
        headers=UA,
    )
    r.raise_for_status()
    df = pd.read_csv(io.StringIO(r.text))
    df = df[df["catflags"] == 0].copy()
    # Normalize per ZTF oid (unique field + CCD + filter) so inter-field zero-point offsets cancel out
    for oid_val, grp in df.groupby("oid"):
        df.loc[grp.index, "dmag"] = grp["mag"] - float(grp["mag"].median())
    return df


def fetch_alerce_detections() -> list[dict]:
    r = requests.get(f"https://api.alerce.online/ztf/v1/objects/{ZTF_OID}/detections", timeout=30, headers=UA)
    r.raise_for_status()
    return r.json()


def blind_coarse_period_search(ecl_centers: np.ndarray) -> float:
    """Blind frequency scan across [0.5, 60] d maximizing Rayleigh phase concentration of eclipse nights.

    For an eccentric binary with primary + secondary eclipses near half-period separation, the single-eclipse
    Rayleigh peak lands at P/2 (~15.20 d); doubling recovers the full orbital period (~30.40 d).
    """
    dt = ecl_centers - ecl_centers[0]
    freqs = np.linspace(1.0 / 60.0, 1.0 / 0.5, 180000)
    best_r = -1.0
    best_f = 1.0 / 15.2
    for i0 in range(0, len(freqs), 20000):
        fc = freqs[i0 : i0 + 20000]
        r1 = np.abs(np.mean(np.exp(2j * np.pi * np.outer(fc, dt)), axis=1))
        bi = int(np.argmax(r1))
        if float(r1[bi]) > best_r:
            best_r = float(r1[bi])
            best_f = float(fc[bi])
    return float(1.0 / best_f)


def refine_eccentric_period(
    dip_t: np.ndarray,
    p_init: float,
    t_anchor: float,
    half_width: float = 0.02,
) -> tuple[float, float, float]:
    """Local refinement around `p_init` minimizing combined primary + secondary eclipse phase RMS."""
    ps = np.linspace(p_init - half_width, p_init + half_width, 20001)
    best_p, best_rms = p_init, 1e9
    for p in ps:
        ph = ((dip_t - t_anchor) / p) % 1.0
        d_pri = np.minimum(ph, 1.0 - ph)
        sec_mask = (ph > 0.3) & (ph < 0.7)
        sec_c = float(np.median(ph[sec_mask])) if sec_mask.any() else 0.475
        d_sec = np.abs(ph - sec_c)
        rms = float(np.sqrt(np.mean(np.minimum(d_pri, d_sec) ** 2)))
        if rms < best_rms:
            best_rms = rms
            best_p = float(p)
    ph = ((dip_t - t_anchor) / best_p) % 1.0
    pri_pts = ph[(ph < 0.1) | (ph > 0.9)]
    pri_off = float(np.mean(np.where(pri_pts > 0.5, pri_pts - 1.0, pri_pts)))
    t0 = t_anchor + pri_off * best_p
    ph_c = ((dip_t - t0) / best_p) % 1.0
    sec_ph = float(np.median(ph_c[(ph_c > 0.3) & (ph_c < 0.7)]))
    return best_p, t0, sec_ph


def main() -> dict:
    out_dir = Path(__file__).resolve().parent
    target, other_neighbors = fetch_gaia_source_and_neighbors()
    ztf = fetch_ztf_irsa()
    alerce = fetch_alerce_detections()

    cache_env = os.environ.get("GAIA_EP_PARQUET")
    gaia = fetch_gaia_epoch_photometry(Path(cache_env) if cache_env else None)

    all_t = np.concatenate([ztf["mjd"].to_numpy(float), gaia["mjd"].to_numpy(float)])
    all_dm = np.concatenate([ztf["dmag"].to_numpy(float), gaia["dg"].to_numpy(float)])
    alerce_t = np.array([d["mjd"] for d in alerce], dtype=float)

    # Cluster all deep eclipse timestamps (IRSA dmag >= 0.20 + Gaia dG >= 0.20 + ALeRCE negative alerts) into distinct nights
    dip_t_all = np.sort(np.concatenate([all_t[all_dm >= 0.20], alerce_t]))
    clusters: list[list[float]] = []
    for t in dip_t_all:
        if not clusters or t - clusters[-1][-1] > 0.35:
            clusters.append([float(t)])
        else:
            clusters[-1].append(float(t))
    ecl_centers = np.array([float(np.mean(c)) for c in clusters])

    # Blind coarse period scan over [0.5, 60] d -> hits P/2 (~15.20 d), doubled for full eccentric orbit (~30.40 d)
    p_half_blind = blind_coarse_period_search(ecl_centers)
    p_coarse = 2.0 * p_half_blind

    # Anchor on the deeper primary eclipse night (MJD ~60666.22 -> phase 0.000) and refine locally
    p_fit, t0_pri, sec_ph = refine_eccentric_period(ecl_centers, p_init=p_coarse, t_anchor=60666.2245)

    # Bootstrap uncertainty across all distinct eclipse nights (200 draws)
    rng = np.random.default_rng(42)
    boot_p, boot_sec = [], []
    for _ in range(200):
        sample = rng.choice(ecl_centers, size=len(ecl_centers), replace=True)
        bp, _, bs = refine_eccentric_period(sample, p_init=p_fit, t_anchor=t0_pri, half_width=0.01)
        boot_p.append(bp)
        boot_sec.append(bs)
    p_err = float(np.std(boot_p))
    sec_err = float(np.std(boot_sec))

    # First-order small-eccentricity approximation: e cos(w) ~ (pi/2)*(phi_sec - 0.5) -> strict lower bound e >= |e cos w|
    e_cos_w = (math.pi / 2.0) * (sec_ph - 0.5)
    e_cos_w_err = (math.pi / 2.0) * sec_err
    e_min = abs(e_cos_w)

    # Observed sampled spans where dmag >= DIP_SPAN_THRESH_MAG (0.12 mag) inside core windows (+/-0.012 phase)
    # Note: sparse ZTF sampling means these are sampled point spans, NOT exact contact-to-contact durations.
    ph_all = ((all_t - t0_pri) / p_fit) % 1.0
    ph_wrap = np.where(ph_all > 0.5, ph_all - 1.0, ph_all)
    pri_in = (np.abs(ph_wrap) < 0.012) & (all_dm >= DIP_SPAN_THRESH_MAG)
    sec_in = (np.abs(ph_all - sec_ph) < 0.012) & (all_dm >= DIP_SPAN_THRESH_MAG)
    d_pri_span_hr = float((ph_wrap[pri_in].max() - ph_wrap[pri_in].min()) * p_fit * 24.0)
    d_sec_span_hr = float((ph_all[sec_in].max() - ph_all[sec_in].min()) * p_fit * 24.0)

    # Neighbor flux-dilution bound (closest non-target Gaia DR4 source)
    nb1 = other_neighbors[0] if other_neighbors else None
    max_nb_dip_mag = (
        round(-2.5 * math.log10(1.0 / (1.0 + 10.0 ** (-0.4 * (nb1["phot_g_mean_mag"] - target["phot_g_mean_mag"])))), 4)
        if nb1 is not None
        else 0.0
    )

    # Conditional phase-alignment permutation check at the fitted (P, T0, phi_sec) (1,000 permutations)
    n_perms = 1000
    ecl_mask = (np.abs(ph_wrap) < 0.015) | (np.abs(ph_all - sec_ph) < 0.015)
    out_dm = all_dm[~ecl_mask]
    n_dips_20 = int((all_dm >= 0.20).sum())
    real_in_ecl = int(((all_dm >= 0.20) & ecl_mask).sum())
    ctrl_counts = [int(ecl_mask[rng.choice(len(all_t), size=n_dips_20, replace=False)].sum()) for _ in range(n_perms)]
    n_ge_real = sum(1 for c in ctrl_counts if c >= real_in_ecl)
    p_cond = (n_ge_real + 1) / (n_perms + 1)

    # Odd vs Even cycle counts (rules out 2P = 60.8 d)
    cycles = np.round((all_t - t0_pri) / p_fit).astype(int)
    pri_core = (np.abs(ph_wrap) < 0.008) & (all_dm >= 0.20)
    sec_core = (np.abs(ph_all - sec_ph) < 0.005) & (all_dm >= 0.20)

    # Gaia DR4 eclipse details
    g_dip_i = int(np.nanargmax(gaia["dg"].to_numpy(float)))
    g_dip_row = gaia.iloc[g_dip_i]
    g_dip_ph = float(((float(g_dip_row["mjd"]) - t0_pri) / p_fit) % 1.0)
    if g_dip_ph > 0.5:
        g_dip_ph -= 1.0

    results = {
        "source_id": SOURCE_ID,
        "ztf_oid": ZTF_OID,
        "ra_deg": round(float(target["ra"]), 6),
        "dec_deg": round(float(target["dec"]), 6),
        "phot_g_mean_mag": round(float(target["phot_g_mean_mag"]), 3),
        "bp_rp": round(float(target["bp_rp"]), 3),
        "teff_k": round(float(target["teff"]), 1) if target["teff"] else None,
        "logg": round(float(target["logg"]), 3) if target["logg"] else None,
        "ag_mag": round(float(target["ag"]), 3) if target["ag"] else None,
        "parallax_mas": round(float(target["parallax"]), 4) if target["parallax"] else None,
        "parallax_err_mas": round(float(target["parallax_error"]), 4) if target["parallax_error"] else None,
        "ruwe": round(float(target["ruwe"]), 4),
        "ipd_frac_multi_peak": int(target["ipd_frac_multi_peak"]),
        "ipd_frac_odd_win": int(target["ipd_frac_odd_win"]),
        "ipd_gof_harmonic_amplitude": round(float(target["ipd_gof_harmonic_amplitude"]), 4),
        "gaia_phot_variable_flag": target["phot_variable_flag"],
        "closest_neighbor": {
            "source_id": int(nb1["source_id"]),
            "sep_arcsec": round(float(nb1["sep_arcsec"]), 2),
            "g_mag": round(float(nb1["phot_g_mean_mag"]), 2),
            "delta_mag": round(float(nb1["phot_g_mean_mag"] - target["phot_g_mean_mag"]), 2),
            "max_possible_blend_dip_mag": max_nb_dip_mag,
        }
        if nb1
        else None,
        "n_ztf_irsa_clean": int(len(ztf)),
        "n_ztf_irsa_oids": int(ztf["oid"].nunique()),
        "ztf_irsa_span_yr": round(float((ztf["mjd"].max() - ztf["mjd"].min()) / 365.25), 2),
        "n_ztf_alerce_neg_alerts": int(sum(1 for d in alerce if d["isdiffpos"] == -1)),
        "n_gaia_epochs": int(len(gaia)),
        "n_distinct_eclipse_nights": int(len(ecl_centers)),
        "combined_baseline_yr": round(float((ecl_centers.max() - ecl_centers.min()) / 365.25), 2),
        "blind_coarse_half_period_days": round(p_half_blind, 5),
        "period_days": round(p_fit, 6),
        "period_err_days": round(p_err, 6),
        "t0_primary_mjd": round(t0_pri, 5),
        "secondary_phase": round(sec_ph, 5),
        "secondary_phase_err": round(sec_err, 5),
        "e_cos_omega_first_order": round(e_cos_w, 4),
        "e_cos_omega_err": round(e_cos_w_err, 4),
        "eccentricity_lower_bound": round(e_min, 4),
        "primary_depth_max_mag": round(float(all_dm[pri_in].max()), 3),
        "secondary_depth_max_mag": round(float(all_dm[sec_in].max()), 3),
        "primary_sampled_span_hr_dmag12": round(d_pri_span_hr, 2),
        "secondary_sampled_span_hr_dmag12": round(d_sec_span_hr, 2),
        "gaia_eclipse": {
            "mjd": round(float(g_dip_row["mjd"]), 5),
            "phase_from_primary": round(g_dip_ph, 5),
            "dg_mag": round(float(g_dip_row["dg"]), 3),
            "dbp_mag": round(float(g_dip_row["dbp"]), 3),
            "drp_mag": round(float(g_dip_row["drp"]), 3),
            "g_snr": round(float(g_dip_row["g_flux_over_error"]), 1),
        },
        "odd_even_dips": {
            "primary_even_n": int((pri_core & (cycles % 2 == 0)).sum()),
            "primary_odd_n": int((pri_core & (cycles % 2 != 0)).sum()),
            "secondary_even_n": int((sec_core & (cycles % 2 == 0)).sum()),
            "secondary_odd_n": int((sec_core & (cycles % 2 != 0)).sum()),
        },
        "out_of_eclipse_n": int(len(out_dm)),
        "out_of_eclipse_std_mag": round(float(np.std(out_dm)), 4),
        "conditional_phase_alignment_control": {
            "n_permutations": n_perms,
            "real_dips_in_eclipse_windows": real_in_ecl,
            "total_dips_ge_020": n_dips_20,
            "control_mean": round(float(np.mean(ctrl_counts)), 2),
            "control_max": int(np.max(ctrl_counts)),
            "n_control_ge_real": n_ge_real,
            "empirical_p_conditional": round(p_cond, 6),
        },
    }
    (out_dir / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))
    return results


if __name__ == "__main__":
    main()
