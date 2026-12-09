#!/usr/bin/env python
"""Lane 15: Gaia DR3 + AllWISE + 2MASS mid-IR / colour-anomaly sweep.

Stages
  fetch    query NASA Exoplanet Archive, Gaia DR3 TAP (with its AllWISE/2MASS
           best-neighbour crossmatches) and IRSA AllWISE TAP; write raw CSVs to
           data/lane15_cosmic_anomalies/
  analyze  build an empirical main-sequence colour locus from a 100 pc Gaia
           reference sample, compute colour residual z-scores for every target,
           apply contamination vetoes, and write
           results/lane15_cosmic_anomalies.json

Target groups
  hz_host        host stars (< 100 pc) of temperate planets in pscomppars
  hephaistos     Project Hephaistos candidates A-J (Suazo+2024 Table 5;
                 H/I/J from Ren+2026 arXiv:2607.03619)
  contardo_hogg  the 53 FGK MIR-excess candidates of Contardo & Hogg 2024
  torlakcik2026  Gaia DR3 2981818948336660224 (arXiv:2609.12034)

Usage
  python scripts/lane15_cosmic_anomalies.py fetch
  python scripts/lane15_cosmic_anomalies.py analyze
"""
from __future__ import annotations

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import pyvo
from astropy.table import Table

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lane15_cosmic_anomalies"
RESULTS = ROOT / "results" / "lane15_cosmic_anomalies.json"
DATA.mkdir(parents=True, exist_ok=True)

GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap"
IRSA_TAP = "https://irsa.ipac.caltech.edu/TAP"
NEA_TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP"

# Suazo et al. 2024 (MNRAS 531, 695) Table 5 and Ren et al. 2026
# (arXiv:2607.03619v7) for H, I, J.
HEPHAISTOS = {
    "A": 3496509309189181184,
    "B": 4843191593270342656,
    "C": 4649396037451459712,
    "D": 2660349163149053824,
    "E": 3190232820489766656,
    "F": 2956570141274256512,
    "G": 2644370304260053376,
    "H": 2437221214075471744,
    "I": 3854090071297359616,
    "J": 651765552072217216,
}
TORLAKCIK = 2981818948336660224

# Temperate definition: instellation 0.2-2.0 S_earth, or Teq 175-330 K when
# instellation is missing.
NEA_QUERY = """
SELECT pl_name, hostname, gaia_dr3_id, sy_dist, pl_insol, pl_eqt, pl_rade,
       pl_bmasse, pl_orbper, st_spectype, st_teff, st_rad, st_mass,
       discoverymethod, disc_year
FROM pscomppars
WHERE sy_dist < 100
  AND ((pl_insol >= 0.2 AND pl_insol <= 2.0)
       OR (pl_insol IS NULL AND pl_eqt >= 175 AND pl_eqt <= 330))
"""

GAIA_SRC_COLS = """
 g.source_id, g.ra, g.dec, g.ref_epoch, g.parallax, g.parallax_error,
 g.parallax_over_error, g.pmra, g.pmdec, g.phot_g_mean_mag, g.phot_bp_mean_mag,
 g.phot_rp_mean_mag, g.bp_rp, g.ruwe, g.phot_bp_rp_excess_factor,
 g.ipd_frac_multi_peak, g.ipd_gof_harmonic_amplitude, g.non_single_star,
 g.teff_gspphot, g.phot_variable_flag
"""
ALLWISE_COLS = """
 awb.source_id, aw.designation AS allwise_designation, awb.angular_distance AS allwise_sep_arcsec,
 awb.number_of_neighbours AS allwise_xm_nn, awb.number_of_mates AS allwise_xm_mates,
 aw.w1mpro, aw.w1mpro_error, aw.w2mpro, aw.w2mpro_error, aw.w3mpro,
 aw.w3mpro_error, aw.w4mpro, aw.w4mpro_error, aw.cc_flags, aw.ext_flag,
 aw.var_flag, aw.ph_qual AS allwise_ph_qual
"""
TMASS_COLS = """
 tmb.source_id, tm.designation AS tmass_designation, tmb.angular_distance AS tmass_sep_arcsec,
 tmb.number_of_mates AS tmass_xm_mates, tm.j_m, tm.j_msigcom, tm.h_m, tm.h_msigcom,
 tm.ks_m, tm.ks_msigcom, tm.ph_qual AS tmass_ph_qual
"""
# Gaia's TAP planner times out on one 5-table LEFT JOIN, so the three pieces
# are queried separately (each uses indexed keys) and merged on source_id.
ALLWISE_FROM = """
FROM gaiadr3.allwise_best_neighbour AS awb
JOIN gaiadr1.allwise_original_valid AS aw ON aw.allwise_oid = awb.allwise_oid
"""
TMASS_FROM = """
FROM gaiadr3.tmass_psc_xsc_best_neighbour AS tmb
JOIN gaiadr1.tmass_original_valid AS tm ON tm.designation = tmb.original_ext_source_id
"""
# Reference sample for the empirical main-sequence locus: every Gaia DR3
# source within 100 pc with a precise parallax and a clean single-star
# astrometric solution; AllWISE/2MASS cleanliness cuts are applied in analyze().
REF_CUT = """g.parallax > 10 AND g.parallax_over_error > 20 AND g.ruwe < 1.2
  AND g.phot_bp_mean_mag IS NOT NULL AND g.phot_rp_mean_mag IS NOT NULL"""
REF_QUERIES = {
    "gaia": "SELECT " + GAIA_SRC_COLS + " FROM gaiadr3.gaia_source AS g WHERE " + REF_CUT,
    "allwise": "SELECT " + ALLWISE_COLS + ALLWISE_FROM
               + " JOIN gaiadr3.gaia_source AS g ON g.source_id = awb.source_id WHERE " + REF_CUT,
    "tmass": "SELECT " + TMASS_COLS + TMASS_FROM
             + " JOIN gaiadr3.gaia_source AS g ON g.source_id = tmb.source_id WHERE " + REF_CUT,
}
MAXREC = 3_000_000


def merged(parts: dict) -> pd.DataFrame:
    out = parts["gaia"]
    for k in ("allwise", "tmass"):
        out = out.merge(parts[k], on="source_id", how="left")
    return out


# Per-target cone (the batched self-join times out on the Gaia TAP planner).
NEIGHBOUR_CONE = """
SELECT n.source_id AS nb_source_id,
       DISTANCE(POINT({ra}, {dec}), POINT(n.ra, n.dec)) * 3600.0 AS sep_arcsec,
       n.phot_g_mean_mag AS nb_g, n.bp_rp AS nb_bp_rp, n.parallax AS nb_parallax,
       n.parallax_error AS nb_parallax_error, n.pmra AS nb_pmra, n.pmdec AS nb_pmdec,
       n.astrometric_params_solved AS nb_params_solved,
       gc.source_id AS nb_galaxy_candidate, qc.source_id AS nb_qso_candidate,
       gc.classprob_dsc_combmod_galaxy AS nb_p_galaxy
FROM gaiadr3.gaia_source AS n
LEFT JOIN gaiadr3.galaxy_candidates AS gc ON gc.source_id = n.source_id
LEFT JOIN gaiadr3.qso_candidates AS qc ON qc.source_id = n.source_id
WHERE 1 = CONTAINS(POINT(n.ra, n.dec), CIRCLE({ra}, {dec}, 12.0 / 3600.0))
  AND n.source_id <> {sid}
"""

# IRSA's ADQL parser rejects DISTANCE() and JOIN ... ON with uploads; use an
# implicit join and compute separations locally.
IRSA_QUERY = """
SELECT t.target_id, t.ra_aw, t.dec_aw, a.designation, a.ra, a.dec,
       a.w1mpro, a.w1sigmpro, a.w1snr, a.w2mpro, a.w2sigmpro, a.w2snr,
       a.w3mpro, a.w3sigmpro, a.w3snr, a.w3rchi2, a.w4mpro, a.w4sigmpro, a.w4snr,
       a.w4rchi2, a.nb, a.na, a.cc_flags, a.ext_flg, a.var_flg, a.ph_qual,
       a.w1sat, a.w2sat, a.w3sat, a.w4sat, a.moon_lev
FROM allwise_p3as_psd AS a, TAP_UPLOAD.t AS t
WHERE 1 = CONTAINS(POINT('ICRS', a.ra, a.dec), CIRCLE('ICRS', t.ra_aw, t.dec_aw, 0.0033333333))
"""

ALLWISE_EPOCH = 2010.5  # mid-point of the AllWISE (cryo + post-cryo) baseline


def log(msg: str) -> None:
    print(f"[{datetime.now(timezone.utc):%H:%M:%S}] {msg}", flush=True)


def run_tap(url: str, query: str, uploads=None, async_=True, maxrec=None) -> pd.DataFrame:
    svc = pyvo.dal.TAPService(url)
    for attempt in range(4):
        try:
            if async_:
                # pyvo's run_async() raises "Job is not active" on Gaia's UWS;
                # drive the job explicitly instead.
                job = svc.submit_job(query, uploads=uploads, maxrec=maxrec)
                job.run()
                t0 = time.time()
                while (ph := job.phase) not in ("COMPLETED", "ERROR", "ABORTED"):
                    if time.time() - t0 > 3600:
                        raise RuntimeError(f"job {job.url} still {ph} after 1 h")
                    time.sleep(5)
                if ph != "COMPLETED":
                    raise RuntimeError(f"job {job.url} ended {ph}")
                res = job.fetch_result()
            else:
                res = svc.run_sync(query, uploads=uploads, maxrec=maxrec)
            df = res.to_table().to_pandas()
            for c in df.columns:
                if df[c].dtype == object:
                    df[c] = df[c].apply(lambda v: v.decode() if isinstance(v, bytes) else v)
            return df
        except Exception as exc:  # noqa: BLE001 - network retries
            log(f"TAP error ({url}) attempt {attempt + 1}: {exc}")
            time.sleep(10 * (attempt + 1))
    raise RuntimeError(f"TAP query failed after retries: {url}")


def fetch() -> None:
    meta = {"fetched_utc": datetime.now(timezone.utc).isoformat(), "queries": {}}

    if "--ref-only" in sys.argv:
        return fetch_reference(meta)
    log("NASA Exoplanet Archive: temperate planets < 100 pc")
    nea = run_tap(NEA_TAP, NEA_QUERY, async_=False)
    nea.to_csv(DATA / "nea_temperate_planets_lt100pc.csv", index=False)
    meta["queries"]["nea"] = NEA_QUERY
    log(f"  {len(nea)} planets, {nea.hostname.nunique()} hosts")

    host_ids = nea.assign(source_id=nea.gaia_dr3_id.astype("string").str.extract(r"(\d+)$")[0])
    host_ids = host_ids.dropna(subset=["source_id"]).astype({"source_id": "int64"})
    targets = []
    for sid, grp in host_ids.groupby("source_id"):
        targets.append({"source_id": sid, "group": "hz_host", "label": grp.hostname.iloc[0]})
    for lab, sid in HEPHAISTOS.items():
        targets.append({"source_id": sid, "group": "hephaistos", "label": f"Hephaistos-{lab}"})
    ch_ids = [int(x) for x in (DATA / "contardo_hogg_2024_53_gaia_dr3_ids.txt").read_text().split()]
    for sid in ch_ids:
        targets.append({"source_id": sid, "group": "contardo_hogg", "label": f"CH24-{sid}"})
    targets.append({"source_id": TORLAKCIK, "group": "torlakcik2026", "label": "Torlakcik2026"})
    tdf = pd.DataFrame(targets)
    tdf.to_csv(DATA / "targets.csv", index=False)
    missing_gaia = sorted(set(nea.hostname) - set(host_ids.hostname))
    meta["hz_hosts_without_gaia_dr3_id"] = missing_gaia
    log(f"  {len(tdf)} targets ({len(missing_gaia)} HZ hosts lack gaia_dr3_id)")

    ids = ",".join(str(s) for s in tdf.source_id.unique())
    tq = {
        "gaia": "SELECT " + GAIA_SRC_COLS + f" FROM gaiadr3.gaia_source AS g WHERE g.source_id IN ({ids})",
        "allwise": "SELECT " + ALLWISE_COLS + ALLWISE_FROM + f" WHERE awb.source_id IN ({ids})",
        "tmass": "SELECT " + TMASS_COLS + TMASS_FROM + f" WHERE tmb.source_id IN ({ids})",
    }
    log("Gaia DR3 TAP: target photometry (gaia_source + AllWISE + 2MASS best neighbours)")
    phot = merged({k: run_tap(GAIA_TAP, q, async_=False, maxrec=MAXREC) for k, q in tq.items()})
    phot.to_csv(DATA / "gaia_allwise_2mass_targets.csv", index=False)
    phot = pd.read_csv(DATA / "gaia_allwise_2mass_targets.csv")
    meta["queries"]["gaia_targets"] = tq
    log(f"  {len(phot)} rows")

    log("Gaia DR3 TAP: Gaia neighbours within 12 arcsec (per-target cones, 8 threads)")
    from concurrent.futures import ThreadPoolExecutor

    def cone(r):
        q = NEIGHBOUR_CONE.format(ra=repr(float(r.ra)), dec=repr(float(r.dec)), sid=int(r.source_id))
        d = run_tap(GAIA_TAP, q, async_=False, maxrec=MAXREC)
        d.insert(0, "target_id", int(r.source_id))
        return d

    nb_path = DATA / "gaia_neighbours_12arcsec.csv"
    if nb_path.exists() and "--refresh" not in sys.argv:
        nb = pd.read_csv(nb_path)
        log("  (cached)")
    else:
        with ThreadPoolExecutor(8) as ex:
            parts = list(ex.map(cone, phot.drop_duplicates("source_id").itertuples()))
        nb = pd.concat(parts, ignore_index=True)
        nb.to_csv(nb_path, index=False)
    meta["queries"]["gaia_neighbours"] = NEIGHBOUR_CONE
    log(f"  {len(nb)} neighbour rows")

    log("IRSA AllWISE TAP: all AllWISE sources within 12 arcsec of epoch-2010.5 position")
    p = phot.copy()
    dt = ALLWISE_EPOCH - p.ref_epoch
    pmra = p.pmra.fillna(0.0)
    pmdec = p.pmdec.fillna(0.0)
    p["dec_aw"] = p.dec + pmdec * dt / 3.6e6
    p["ra_aw"] = p.ra + pmra * dt / 3.6e6 / np.cos(np.radians(p.dec))
    up = Table.from_pandas(p[["source_id", "ra_aw", "dec_aw"]].rename(columns={"source_id": "target_id"}))
    aw = run_tap(IRSA_TAP, IRSA_QUERY, uploads={"t": up}, async_=False, maxrec=MAXREC)
    d1, d2 = np.radians(aw.dec), np.radians(aw.dec_aw)
    h = (np.sin((d1 - d2) / 2) ** 2
         + np.cos(d1) * np.cos(d2) * np.sin(np.radians(aw.ra - aw.ra_aw) / 2) ** 2)
    aw["sep_arcsec"] = np.degrees(2 * np.arcsin(np.sqrt(h))) * 3600.0
    aw.to_csv(DATA / "irsa_allwise_12arcsec.csv", index=False)
    meta["queries"]["irsa_allwise"] = IRSA_QUERY
    log(f"  {len(aw)} AllWISE rows")

    fetch_reference(meta)


def fetch_reference(meta: dict) -> None:
    log("Gaia DR3 TAP: 100 pc main-sequence reference sample")
    # Full-sky joins get ABORTED by the Gaia server under load; run 16
    # source_id (HEALPix-ordered) ranges per table as async jobs and cache
    # each chunk so retries resume.
    from concurrent.futures import ThreadPoolExecutor

    cdir = DATA / "ref_chunks"
    cdir.mkdir(exist_ok=True)
    edges = np.linspace(0, 6_917_528_997_577_384_320, 17).astype("int64")
    jobs = [(k, i, q + f" AND g.source_id >= {lo} AND g.source_id < {hi}")
            for k, q in REF_QUERIES.items() for i, (lo, hi) in enumerate(zip(edges[:-1], edges[1:]))]

    def one(job):
        k, i, q = job
        f = cdir / f"{k}_{i:02d}.parquet"
        if not f.exists():
            run_tap(GAIA_TAP, q, maxrec=MAXREC).to_parquet(f, index=False)
            log(f"  chunk {k} {i} done")
        return k, pd.read_parquet(f)

    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(one, jobs))
    ref = merged({k: pd.concat([d for kk, d in res if kk == k], ignore_index=True)
                  for k in REF_QUERIES})
    ref.to_parquet(DATA / "gaia_allwise_2mass_reference_100pc.parquet", index=False)
    meta["queries"]["gaia_reference"] = REF_QUERIES
    log(f"  {len(ref)} reference stars")

    (DATA / "fetch_meta.json").write_text(json.dumps(meta, indent=2, default=str))
    log("fetch done")


# --------------------------------------------------------------------------
# Analysis stage
# --------------------------------------------------------------------------

# Literature scorecard (sources fetched Dec 2026; see report for links).
HEPHAISTOS_LIT = {
    "A": {"suazo24_T_DS_K": "138±6", "suazo24_gamma": "0.08±0.01", "suazo24_dist_pc": "142.9±1.0",
          "evidence": [
              "Ren, Garrett & Siemion 2024 (RNAAS 8, 145; arXiv:2405.14921): radio source ~4.9 arcsec from Gaia position",
              "Ren et al. 2026 (arXiv:2607.03619v7, accepted MNRAS): 'Suggestive' contamination; RACS-DR1 J124512.7-265206, alpha=0.40±0.35",
              "Target of JWST GO 7199 (MIRI) together with D and E; no published result for A found as of 2026-12-08"],
          "status": "LIKELY_CONTAMINATED_PENDING_JWST"},
    "B": {"suazo24_T_DS_K": "275±40", "suazo24_gamma": "0.06±0.008", "suazo24_dist_pc": "211.6±3.5",
          "evidence": [
              "Ren+2024: radio source ~0.4 arcsec from Gaia position",
              "Ren+2026: 'Strong' contamination; RACS-DR1 J035603.8-403148 (alpha=0.63±0.11); W3/W4 centroids and radio ~3 arcsec E of star; W2 offset >2 sigma vs controls"],
          "status": "KILLED_ARCHIVAL_STRONG"},
    "C": {"suazo24_T_DS_K": "187±16", "suazo24_gamma": "0.14±0.016", "suazo24_dist_pc": "219.4±6.2",
          "evidence": [
              "Ren+2026: 'Strong' contamination; VMC J045603.25-741010.66 (Ks_AB=21.60±0.32, P(galaxy)=0.9) 3.50 arcsec from star, 0.4 arcsec from W3 centroid; radio-quiet"],
          "status": "KILLED_ARCHIVAL_STRONG"},
    "D": {"suazo24_T_DS_K": "178±20", "suazo24_gamma": "0.16±0.03", "suazo24_dist_pc": "211.5±5.8",
          "evidence": [
              "Ren+2026 archival: 'Weak' (no contaminant identified)",
              "Zackrisson et al. 2026, Project Hephaistos IV (arXiv:2607.09460): JWST/MIRI imaging+spectroscopy shows background galaxy within ~1 arcsec, z~0.9, Hot-DOG-like spectrum"],
          "status": "KILLED_JWST_DIRECT"},
    "E": {"suazo24_T_DS_K": "180±26", "suazo24_gamma": "0.08±0.02", "suazo24_dist_pc": "274.7±6.1",
          "evidence": [
              "Ren+2026 archival: 'Weak' (no contaminant identified)",
              "Zackrisson+2026 (Paper IV): JWST/MIRI shows extended background galaxy with knots within ~1 arcsec, z~0.4, dusty-starburst spectrum"],
          "status": "KILLED_JWST_DIRECT"},
    "F": {"suazo24_T_DS_K": "137±16", "suazo24_gamma": "0.03±0.008", "suazo24_dist_pc": "265.0±2.6",
          "evidence": [
              "Ren+2026 archival: 'Weak' (no contaminant identified; MIR centroids coincide with star)",
              "Korn et al. 2026 Project Hephaistos III (arXiv:2607.25701): star is a normal main-sequence M dwarf; excess unexplained",
              "Not in JWST GO 7199 per Ren+2026"],
          "status": "OPEN_UNEXPLAINED"},
    "G": {"suazo24_T_DS_K": "100±9", "suazo24_gamma": "0.13±0.02", "suazo24_dist_pc": "249.9±3.7",
          "evidence": [
              "Ren+2024: radio source ~5.0 arcsec from Gaia position",
              "Ren, Garrett & Siemion 2025 (MNRAS 538, L56; arXiv:2501.05152): e-MERLIN + EVN show AGN J2335-0004 with T_b > 1e8 K; dominates W3/W4"],
          "status": "KILLED_VLBI_DIRECT"},
    "H": {"evidence": [
              "Added by Suazo (2024, thesis) / Korn+2026 (Paper III)",
              "Ren+2026: 'Ambiguous'; faint Legacy source 10995408501213714 ~5 arcsec NE overlapping W4 flux; W3 offset ~2.6 arcsec; W3/W4 S/N ~3"],
          "status": "AMBIGUOUS"},
    "I": {"evidence": [
              "Added by Suazo (2024) / Korn+2026 (Paper III)",
              "Ren+2026: 'Weak'; stripe-like ~2 sigma W3, W4 (>3 sigma) offset ~3.2 arcsec; no optical/NIR counterpart in Legacy or UHS"],
          "status": "OPEN_UNEXPLAINED"},
    "J": {"evidence": [
              "Added by Suazo (2024) / Korn+2026 (Paper III)",
              "Ren+2026: 'Ambiguous'; uncatalogued point-like companion (g 14.8 sigma, r 13.4 sigma) 3.35 arcsec from W3 centroid; EXP galaxy Legacy 10995551421076405 ~5 arcsec; W3/W4 centroids >7 arcsec apart"],
          "status": "AMBIGUOUS"},
}

COLOURS = {
    # name: (blue band, red band, quality requirement)
    "J_Ks": ("j_m", "ks_m"),
    "GRP_J": ("phot_rp_mean_mag", "j_m"),
    "Ks_W1": ("ks_m", "w1mpro"),
    "Ks_W2": ("ks_m", "w2mpro"),
    "W1_W2": ("w1mpro", "w2mpro"),
    "W1_W3": ("w1mpro", "w3mpro"),
    "W1_W4": ("w1mpro", "w4mpro"),
    "Ks_W3": ("ks_m", "w3mpro"),
    "Ks_W4": ("ks_m", "w4mpro"),
    "W3_W4": ("w3mpro", "w4mpro"),  # saturation-robust for the brightest hosts
}
ERR = {"j_m": "j_msigcom", "h_m": "h_msigcom", "ks_m": "ks_msigcom", "w1mpro": "w1mpro_error",
       "w2mpro": "w2mpro_error", "w3mpro": "w3mpro_error", "w4mpro": "w4mpro_error",
       "phot_rp_mean_mag": None}
# Index into ph_qual strings.
QIDX = {"j_m": ("tmass_ph_qual", 0), "h_m": ("tmass_ph_qual", 1), "ks_m": ("tmass_ph_qual", 2),
        "w1mpro": ("allwise_ph_qual", 0), "w2mpro": ("allwise_ph_qual", 1),
        "w3mpro": ("allwise_ph_qual", 2), "w4mpro": ("allwise_ph_qual", 3)}
WISE_BANDS = {"w1mpro": 0, "w2mpro": 1, "w3mpro": 2, "w4mpro": 3}
# WISE saturation onsets (Wright et al. 2010 / AllWISE explanatory supplement)
SAT = {"w1mpro": 8.1, "w2mpro": 6.7, "w3mpro": 3.8, "w4mpro": -0.4}
BIN_EDGES = np.round(np.arange(-0.2, 5.01, 0.1), 2)
MIN_PER_BIN = 25
W3_LAMBDA_UM = 11.56
W3_REF_KS_LIMIT = 10.5  # photospheric W3 ~ Ks-0.3 is S/N>~10 brighter than this
W4_REF_KS_LIMIT = 7.5   # photospheric W4 S/N>~5 brighter than this (W4 quality A or B)  # W3 isophotal wavelength (Wright et al. 2010)


def qual(df: pd.DataFrame, band: str) -> pd.Series:
    if band not in QIDX:
        return pd.Series("A", index=df.index)
    col, i = QIDX[band]
    return df[col].fillna("XXXX").astype(str).str[i]


def band_err(df: pd.DataFrame, band: str) -> pd.Series:
    e = ERR.get(band)
    if e is None:
        return pd.Series(0.01, index=df.index)  # Gaia RP: mmag-level, floor 0.01
    return df[e]


def regime(df: pd.DataFrame, c: str) -> pd.Series:
    """Saturation regime: any WISE band in the colour brighter than its onset."""
    b, r = COLOURS[c]
    sat = pd.Series(False, index=df.index)
    for band in (b, r):
        if band in SAT:
            sat |= df[band] < SAT[band]
    return sat.map({True: "sat", False: "unsat"})


def ms_filter(ref: pd.DataFrame) -> pd.DataFrame:
    ref = ref.copy()
    ref["abs_g"] = ref.phot_g_mean_mag + 5 * np.log10(ref.parallax / 100.0)
    ref["cbin"] = pd.cut(ref.bp_rp, BIN_EDGES)
    med = ref.groupby("cbin", observed=True).abs_g.transform("median")
    keep = (ref.abs_g - med).abs() < 1.0
    return ref[keep]


def build_locus(ref: pd.DataFrame) -> dict:
    """Per colour and saturation regime: binned median and robust sigma vs BP-RP."""
    loci = {}
    for c, (b, r) in COLOURS.items():
        okq = ["A", "B"] if "w4mpro" in (b, r) else ["A"]
        m = qual(ref, b).isin(okq) & qual(ref, r).isin(okq) & ref[b].notna() & ref[r].notna()
        # Completeness limits so the 'A'-quality requirement in W3/W4 does not
        # preferentially admit faint stars that scattered bright (Eddington bias).
        if "w3mpro" in (b, r):
            m &= ref.ks_m < W3_REF_KS_LIMIT
        if "w4mpro" in (b, r):
            m &= ref.ks_m < W4_REF_KS_LIMIT
        sub = ref[m].assign(col=lambda d: d[b] - d[r], reg=regime(ref[m], c))
        for reg, g in sub.groupby("reg"):
            # Equal-count bins along BP-RP (adaptive width) so sparse red/blue
            # ends of the main sequence are still covered.
            g = g.sort_values("bp_rp")
            per = max(MIN_PER_BIN, len(g) // 150)
            rows = []
            for start in range(0, len(g) - per + 1, per):
                gg = g.iloc[start:start + per] if start + 2 * per <= len(g) else g.iloc[start:]
                med = float(np.median(gg.col))
                sig = float(1.4826 * np.median(np.abs(gg.col - med)))
                rows.append({"bp_rp_lo": float(gg.bp_rp.min()), "bp_rp_hi": float(gg.bp_rp.max()),
                             "bp_rp_mid": float(gg.bp_rp.median()), "median": med,
                             "robust_sigma": sig, "n": int(len(gg))})
                if start + 2 * per > len(g):
                    break
            if rows:
                loci[f"{c}|{reg}"] = rows
    return loci


def eval_locus(loci: dict, key: str, x: float):
    rows = loci.get(key)
    if not rows or not np.isfinite(x):
        return np.nan, np.nan
    xs = np.array([r["bp_rp_mid"] for r in rows])
    if x < rows[0]["bp_rp_lo"] or x > rows[-1]["bp_rp_hi"]:
        return np.nan, np.nan
    return (float(np.interp(x, xs, [r["median"] for r in rows])),
            float(np.interp(x, xs, [r["robust_sigma"] for r in rows])))


def planck_nu(lam_um: float, T: float) -> float:
    h, c, k = 6.62607015e-34, 2.99792458e8, 1.380649e-23
    nu = c / (lam_um * 1e-6)
    return 2 * h * nu**3 / c**2 / np.expm1(h * nu / (k * T))


def gamma_from_excess(frac: float, teff: float, t_ds: float = 300.0) -> float:
    """Covering factor gamma of a 'Dyson-swarm' re-emitting at t_ds (Suazo+2022 toy model).

    Star dims by (1-gamma) in all bands; swarm re-emits gamma*L* as a blackbody.
    Excess at W3 relative to photosphere (normalised in Ks) = gamma/(1-gamma) * X with
    X = [B_nu(t_ds)/t_ds^4] / [B_nu(teff)/teff^4]. Blackbody photosphere assumed.
    """
    if not (np.isfinite(frac) and np.isfinite(teff)) or frac <= 0:
        return np.nan
    X = (planck_nu(W3_LAMBDA_UM, t_ds) / t_ds**4) / (planck_nu(W3_LAMBDA_UM, teff) / teff**4)
    return float(frac / (X + frac))


def analyze() -> None:
    targets = pd.read_csv(DATA / "targets.csv")
    phot = pd.read_csv(DATA / "gaia_allwise_2mass_targets.csv")
    nb = pd.read_csv(DATA / "gaia_neighbours_12arcsec.csv")
    aw = pd.read_csv(DATA / "irsa_allwise_12arcsec.csv")
    ref = pd.read_parquet(DATA / "gaia_allwise_2mass_reference_100pc.parquet")
    nea = pd.read_csv(DATA / "nea_temperate_planets_lt100pc.csv")
    meta = json.loads((DATA / "fetch_meta.json").read_text())

    log(f"reference sample: {len(ref)} Gaia rows (100 pc, plx/err>20, RUWE<1.2)")
    ref = ref[(ref.cc_flags == "0000") & (ref.ext_flag == 0) & (ref.allwise_xm_mates == 0)
              & (ref.tmass_xm_mates == 0) & ref.j_m.notna()]
    log(f"reference sample: {len(ref)} with clean unique AllWISE + 2MASS")
    ref = ms_filter(ref)
    log(f"reference sample: {len(ref)} rows after |dM_G|<1 main-sequence filter")
    loci = build_locus(ref)

    df = targets.merge(phot, on="source_id", how="left")
    tf = DATA / "irsa_2mass_fallback.csv"
    df["tmass_source"] = np.where(df.j_m.notna(), "gaia_best_neighbour", None)
    if tf.exists() and tf.stat().st_size > 1:
        tfb = pd.read_csv(tf).set_index("source_id")
        for i in df.index[df.j_m.isna() & df.source_id.isin(tfb.index)]:
            t = tfb.loc[df.at[i, "source_id"]]
            df.loc[i, ["j_m", "j_msigcom", "h_m", "h_msigcom", "ks_m", "ks_msigcom", "tmass_ph_qual",
                       "tmass_designation", "tmass_sep_arcsec", "tmass_source"]] = [
                t.j_m, t.j_msigcom, t.h_m, t.h_msigcom, t.k_m, t.k_msigcom, t.ph_qual, t.designation,
                t.sep_arcsec, "irsa_fp_psc_fallback"]
    df["abs_g"] = df.phot_g_mean_mag + 5 * np.log10(df.parallax / 100.0)
    msref = ref.assign(cbin=pd.cut(ref.bp_rp, BIN_EDGES)).groupby("cbin", observed=True).abs_g.median()
    df["dMG_from_MS"] = [
        (row.abs_g - msref.get(pd.Interval(BIN_EDGES[i - 1], BIN_EDGES[i], closed="right"), np.nan))
        if np.isfinite(row.bp_rp) and 0 < (i := int(np.searchsorted(BIN_EDGES, row.bp_rp))) < len(BIN_EDGES)
        else np.nan
        for row in df.itertuples()
    ]

    # --- IRSA AllWISE: primary match + neighbours within 12" ---------------
    aw["designation"] = aw.designation.astype(str).str.replace("AllWISE ", "", regex=False).str.strip()
    df["allwise_designation"] = [v.replace("AllWISE ", "").strip() if isinstance(v, str) else None
                                 for v in df.allwise_designation]
    prim_rows, nbr_summ = [], []
    for row in df.itertuples():
        g = aw[aw.target_id == row.source_id].sort_values("sep_arcsec")
        prim = g[g.designation == row.allwise_designation]
        if prim.empty and isinstance(row.allwise_designation, str):
            pass  # Gaia best neighbour not returned by the 12" cone; leave unmatched
        elif prim.empty:
            # Gaia DR3 has no AllWISE best neighbour (common for bright, high-PM
            # stars): take the nearest AllWISE source within 3" of the
            # epoch-2010.5 position whose W1 is within 1.5 mag of 2MASS Ks.
            cand = g[g.sep_arcsec < 3.0]
            if np.isfinite(row.ks_m):
                cand = cand[(cand.w1mpro - row.ks_m).abs() < 1.5]
            prim = cand.head(1)
        p = prim.iloc[0] if not prim.empty else None
        others = g.drop(prim.index) if p is not None else g
        w3det = others[others.w3snr >= 3]
        prim_rows.append({
            "allwise_source": ("gaia_best_neighbour" if isinstance(row.allwise_designation, str)
                               else ("irsa_cone_fallback" if p is not None else None)),
            "_p": p,
            "irsa_designation": None if p is None else p.designation,
            "irsa_sep_arcsec": np.nan if p is None else p.sep_arcsec,
            "w1snr": np.nan if p is None else p.w1snr, "w2snr": np.nan if p is None else p.w2snr,
            "w3snr": np.nan if p is None else p.w3snr, "w4snr": np.nan if p is None else p.w4snr,
            "w3rchi2": np.nan if p is None else p.w3rchi2, "w4rchi2": np.nan if p is None else p.w4rchi2,
            "allwise_nb": np.nan if p is None else p.nb, "allwise_na": np.nan if p is None else p.na,
            "irsa_cc_flags": None if p is None else p.cc_flags, "irsa_ext_flg": np.nan if p is None else p.ext_flg,
            "n_allwise_nbr_12": int(len(others)),
            "n_allwise_nbr_12_w3snr3": int(len(w3det)),
            "nearest_allwise_nbr_arcsec": float(others.sep_arcsec.min()) if len(others) else np.nan,
            "nearest_w3det_nbr_arcsec": float(w3det.sep_arcsec.min()) if len(w3det) else np.nan,
        })
    df = pd.concat([df.reset_index(drop=True), pd.DataFrame(prim_rows)], axis=1)

    # Fill AllWISE photometry from IRSA where Gaia DR3 had no best neighbour.
    fb = df.allwise_source == "irsa_cone_fallback"
    for i in df.index[fb]:
        p = df.at[i, "_p"]
        for band in ("w1", "w2", "w3", "w4"):
            df.at[i, f"{band}mpro"] = p[f"{band}mpro"]
            df.at[i, f"{band}mpro_error"] = p[f"{band}sigmpro"]
        df.at[i, "cc_flags"] = p.cc_flags
        df.at[i, "ext_flag"] = p.ext_flg
        df.at[i, "allwise_ph_qual"] = p.ph_qual
        df.at[i, "allwise_designation"] = p.designation
        df.at[i, "allwise_sep_arcsec"] = p.sep_arcsec
    df = df.drop(columns="_p")
    log(f"AllWISE photometry from IRSA fallback for {int(fb.sum())} targets")

    # --- colour residuals ---------------------------------------------------
    for c, (b, r) in COLOURS.items():
        col = df[b] - df[r]
        err = np.sqrt(band_err(df, b) ** 2 + band_err(df, r) ** 2)
        qb, qr = qual(df, b), qual(df, r)
        usable = qb.isin(["A", "B"]) & qr.isin(["A", "B"]) & col.notna() & err.notna()
        reg = regime(df, c)
        meds, sigs = zip(*[eval_locus(loci, f"{c}|{rg}", x) for rg, x in zip(reg, df.bp_rp)])
        meds, sigs = np.array(meds), np.array(sigs)
        df[f"{c}"] = col
        df[f"{c}_err"] = err
        df[f"{c}_locus"] = meds
        df[f"{c}_locus_sigma"] = sigs
        df[f"{c}_resid"] = col - meds
        z = (col - meds) / np.sqrt(sigs**2 + err**2)
        df[f"{c}_z"] = np.where(usable, z, np.nan)
        df[f"{c}_regime"] = reg
        # upper-limit flag (U/X quality in the redder band)
        df[f"{c}_qual"] = qb + qr

    # --- Gaia neighbours within 12" ------------------------------------------
    gsum = []
    for row in df.itertuples():
        g = nb[nb.target_id == row.source_id]
        plx_ok = g.nb_parallax.notna() & np.isfinite(row.parallax)
        comov = g[plx_ok & ((g.nb_parallax - row.parallax).abs()
                            < 3 * np.sqrt(g.nb_parallax_error**2 + (row.parallax_error or 0) ** 2) + 0.5)
                  & (np.hypot(g.nb_pmra - row.pmra, g.nb_pmdec - row.pmdec) < 0.2 * np.hypot(row.pmra, row.pmdec) + 5)]
        dg = g.nb_g - row.phot_g_mean_mag
        gsum.append({
            "n_gaia_nbr_12": int(len(g)),
            "n_gaia_nbr_6p5": int((g.sep_arcsec < 6.5).sum()),
            "brightest_gaia_nbr_dG": float(dg.min()) if len(g) else np.nan,
            "brightest_gaia_nbr_sep": float(g.loc[dg.idxmin(), "sep_arcsec"]) if len(g) else np.nan,
            "n_gaia_nbr_bright_dG_lt5_within_6p5": int(((g.sep_arcsec < 6.5) & (dg < 5)).sum()),
            "n_gaia_galaxy_or_qso_cand_12": int((g.nb_galaxy_candidate.notna() | g.nb_qso_candidate.notna()).sum()),
            "n_comoving_companions_12": int(len(comov)),
        })
    df = pd.concat([df, pd.DataFrame(gsum)], axis=1)

    df = legacy_deblend(df, loci)
    from astropy.coordinates import SkyCoord
    import astropy.units as u

    df["gal_b"] = SkyCoord(df.ra.values * u.deg, df.dec.values * u.deg).galactic.b.deg

    # --- contamination flags --------------------------------------------------
    def flags_for(row) -> list[str]:
        f = []
        if not isinstance(row.allwise_designation, str) or row.allwise_designation in ("", "<NA>"):
            f.append("NO_ALLWISE_BEST_NEIGHBOUR")
            return f
        if np.isfinite(row.ruwe) and row.ruwe > 1.4:
            f.append(f"RUWE>1.4({row.ruwe:.2f})")
        cc = str(row.cc_flags)
        for band, i in WISE_BANDS.items():
            if len(cc) > i and cc[i] != "0":
                f.append(f"CC_{band[:2].upper()}={cc[i]}")
        if row.ext_flag and row.ext_flag > 0:
            f.append(f"EXT_FLG={int(row.ext_flag)}")
        if np.isfinite(row.allwise_nb) and row.allwise_nb > 1:
            f.append(f"ALLWISE_BLEND_nb={int(row.allwise_nb)}")
        if np.isfinite(row.allwise_sep_arcsec) and row.allwise_sep_arcsec > 2.0:
            f.append(f"ALLWISE_XM_SEP={row.allwise_sep_arcsec:.1f}arcsec")
        if row.n_gaia_nbr_bright_dG_lt5_within_6p5 > 0:
            f.append("GAIA_NBR_dG<5_WITHIN_6.5arcsec")
        if row.n_gaia_galaxy_or_qso_cand_12 > 0:
            f.append("GAIA_GALAXY/QSO_CANDIDATE_WITHIN_12arcsec")
        if row.n_comoving_companions_12 > 0:
            f.append("COMOVING_COMPANION_WITHIN_12arcsec")
        if np.isfinite(row.nearest_w3det_nbr_arcsec) and row.nearest_w3det_nbr_arcsec < 12:
            f.append(f"ALLWISE_W3_NBR_{row.nearest_w3det_nbr_arcsec:.1f}arcsec")
        if np.isfinite(row.w3rchi2) and row.w3rchi2 > 3:
            f.append(f"W3_RCHI2={row.w3rchi2:.1f}")
        nf3 = getattr(row, "legacy_nbr_w3_flux_over_allwise", np.nan)
        nf4 = getattr(row, "legacy_nbr_w4_flux_over_allwise", np.nan)
        if np.isfinite(nf3) and nf3 > 0.1:
            f.append(f"LEGACY_W3_NBR_FLUX={nf3:.2f}xALLWISE")
        if np.isfinite(nf4) and nf4 > 0.1:
            f.append(f"LEGACY_W4_NBR_FLUX={nf4:.2f}xALLWISE")
        dz = getattr(row, "legacy_deblended_Ks_W3_z", np.nan)
        if np.isfinite(dz) and dz < 3 and np.isfinite(row.Ks_W3_z) and row.Ks_W3_z >= 3:
            f.append(f"W3_EXCESS_VANISHES_WHEN_DEBLENDED(z={dz:.1f})")
        if np.isfinite(row.gal_b) and abs(row.gal_b) < 10:
            f.append(f"LOW_GALACTIC_LATITUDE(b={row.gal_b:+.1f})")
        if row.w1mpro < SAT["w1mpro"]:
            f.append("W1_SATURATED")
        if row.w3mpro < SAT["w3mpro"]:
            f.append("W3_SATURATED")
        if np.isfinite(row.dMG_from_MS) and abs(row.dMG_from_MS) > 1.0:
            f.append(f"OFF_MAIN_SEQUENCE(dMG={row.dMG_from_MS:+.2f})")
        return f

    df["contamination_flags"] = [flags_for(r) for r in df.itertuples()]
    hard = ("RUWE", "CC_W3", "CC_W4", "EXT_FLG", "ALLWISE_BLEND", "ALLWISE_XM_SEP", "GAIA_NBR", "GAIA_GALAXY",
            "ALLWISE_W3_NBR", "COMOVING", "W3_RCHI2", "NO_ALLWISE", "OFF_MAIN", "LEGACY_W3", "LEGACY_W4",
            "W3_EXCESS_VANISHES")
    df["clean"] = [not any(fl.startswith(hard) for fl in fls) for fls in df.contamination_flags]

    # --- excess classification -----------------------------------------------
    def best(row, a, b):
        za, zb = getattr(row, a), getattr(row, b)
        return zb if np.isfinite(zb) else za

    cls = []
    for row in df.itertuples():
        z_w3 = best(row, "W1_W3_z", "Ks_W3_z")  # Ks-W3 preferred (saturation-robust)
        z_w4 = row.Ks_W4_z if np.isfinite(row.Ks_W4_z) else (
            row.W3_W4_z if np.isfinite(row.W3_W4_z) else row.W1_W4_z)
        z_hot = row.W1_W2_z
        tags = []
        if np.isfinite(z_w3) and z_w3 >= 3 and row.w3snr >= 5:
            tags.append("W3_EXCESS")
            if not (np.isfinite(z_hot) and z_hot >= 3):
                tags.append("TEMPERATE_300K_EXCESS_NO_HOT_W2")
        if np.isfinite(z_w4) and z_w4 >= 3 and row.w4snr >= 3:
            tags.append("W4_EXCESS")
        if np.isfinite(z_hot) and z_hot >= 3:
            tags.append("HOT_W1W2_EXCESS")
        if np.isfinite(row.Ks_W2_z) and row.Ks_W2_z >= 3:
            tags.append("KS_W2_EXCESS")
        if np.isfinite(row.GRP_J_z) and abs(row.GRP_J_z) >= 3:
            tags.append("OPT_NIR_SLOPE_ANOMALY(GRP-J)")
        if np.isfinite(row.J_Ks_z) and abs(row.J_Ks_z) >= 3:
            tags.append("NIR_SLOPE_ANOMALY(J-Ks)")
        cls.append(tags)
    df["anomaly_tags"] = cls

    def lane15_verdict(row) -> str:
        has = any(t in row.anomaly_tags for t in ("W3_EXCESS", "W4_EXCESS"))
        w3_ok = np.isfinite(row.Ks_W3_z)
        if not has:
            if not w3_ok:
                q3 = str(row.allwise_ph_qual)[2:3] if isinstance(row.allwise_ph_qual, str) else "?"
                if q3 not in ("A", "B"):
                    return f"NO_CATALOG_W3_EXCESS_TEST (AllWISE W3 ph_qual {q3})"
                return "NO_CATALOG_W3_EXCESS_TEST (missing Ks or colour outside reference locus)"
            return "NO_EXCESS_AT_3SIGMA"
        if "W3_EXCESS" not in row.anomaly_tags:
            nf4 = getattr(row, "legacy_nbr_w4_flux_over_allwise", np.nan)
            note = (f"; Legacy W4 neighbour flux {nf4:.2f}x AllWISE" if np.isfinite(nf4) and nf4 > 0.1 else "")
            return "W4_ONLY_EXCESS (22um; W3 consistent with photosphere)" + note
        if not getattr(row, "legacy_coverage", False):
            return "EXCESS; NO_LEGACY_DEBLENDING_COVERAGE" + ("" if row.clean else "; CATALOG_CONTAMINATION_FLAGS")
        sn = row.legacy_star_w3_snr
        dz = row.legacy_deblended_Ks_W3_z
        nf = row.legacy_nbr_w3_flux_over_allwise
        if not (np.isfinite(sn) and sn >= 3) or (np.isfinite(dz) and dz < 3):
            return "EXCESS_NOT_AT_STAR_IN_LEGACY_DEBLENDING"
        if np.isfinite(nf) and nf > 0.1:
            return "EXCESS_PERSISTS_AT_STAR_BUT_NEIGHBOUR_W3_FLUX"
        return "EXCESS_PERSISTS_AT_STAR (sub-2arcsec blends not excludable)"

    df["lane15_verdict"] = [lane15_verdict(r) for r in df.itertuples()]

    # fractional W3 excess and 300 K swarm covering factor (detection or 3-sigma limit)
    teff_map = (nea.assign(source_id=nea.gaia_dr3_id.astype("string").str.extract(r"(\d+)$")[0])
                .dropna(subset=["source_id"]).astype({"source_id": "int64"})
                .groupby("source_id").st_teff.median())
    df["teff_used"] = [teff_map.get(s, np.nan) if np.isfinite(teff_map.get(s, np.nan)) else t
                       for s, t in zip(df.source_id, df.teff_gspphot)]
    fr, fl, gm, gl = [], [], [], []
    for row in df.itertuples():
        res, sig, err = row.Ks_W3_resid, row.Ks_W3_locus_sigma, row.Ks_W3_err
        ok = np.isfinite(row.Ks_W3_z)
        f_obs = 10 ** (0.4 * res) - 1 if ok else np.nan
        f_lim = 10 ** (0.4 * (max(res, 0) + 3 * np.hypot(sig, err))) - 1 if ok else np.nan
        fr.append(f_obs)
        fl.append(f_lim)
        gm.append(gamma_from_excess(f_obs, row.teff_used))
        gl.append(gamma_from_excess(f_lim, row.teff_used))
    df["W3_excess_frac"] = fr
    df["W3_excess_frac_3sigma_upper"] = fl
    df["gamma300K_implied"] = gm
    df["gamma300K_3sigma_upper"] = gl

    # --- empirical chance-alignment rate of W3-detected AllWISE sources ------
    n_t = df.irsa_designation.notna().sum()
    n_bg = int(df.n_allwise_nbr_12_w3snr3.sum())
    area = n_t * np.pi * 12.0**2
    dens = n_bg / area if area else np.nan  # per arcsec^2
    p_blend3 = 1 - np.exp(-dens * np.pi * 3.0**2)

    lgc = df[df.get("legacy_coverage", pd.Series(False, index=df.index)).fillna(False).astype(bool)]
    legacy_bg = {
        "n_targets_with_legacy_dr10": int(len(lgc)),
        "n_with_w3det_legacy_neighbour_12arcsec": int((lgc.legacy_n_w3det_nbr_12 > 0).sum()),
        "n_with_neighbour_w3_flux_gt_10pct_of_allwise": int((lgc.legacy_nbr_w3_flux_over_allwise > 0.1).sum()),
        "note": "Legacy DR10 was queried only for W3/W4-excess targets plus all Hephaistos and Torlakcik2026, so these fractions are excess-selected and biased high relative to a random star",
    }

    # --- outputs ----------------------------------------------------------------
    keep_cols = [c for c in df.columns if c not in ("cbin",)]
    df[keep_cols].to_csv(DATA / "lane15_targets_scored.csv", index=False)

    def rec(row) -> dict:
        out = {}
        for k, v in row.items():
            if isinstance(v, (np.floating, float)):
                out[k] = None if not np.isfinite(v) else round(float(v), 5)
            elif isinstance(v, (np.integer,)):
                out[k] = int(v)
            elif isinstance(v, (np.bool_,)):
                out[k] = bool(v)
            elif v is pd.NA or (isinstance(v, float) and np.isnan(v)):
                out[k] = None
            else:
                out[k] = v
        return out

    groups = {}
    for gname, g in df.groupby("group"):
        exc = g[g.anomaly_tags.apply(lambda t: "W3_EXCESS" in t or "W4_EXCESS" in t)]
        groups[gname] = {
            "n_targets": int(len(g)),
            "n_with_allwise": int(g.allwise_designation.notna().sum()),
            "n_with_usable_KsW3_or_W1W3_z": int((g.Ks_W3_z.notna() | g.W1_W3_z.notna()).sum()),
            "n_W3_or_W4_excess_z_ge_3": int(len(exc)),
            "n_W3_or_W4_excess_and_clean": int(exc.clean.sum()),
            "n_temperate_300K_no_hot": int(g.anomaly_tags.apply(lambda t: "TEMPERATE_300K_EXCESS_NO_HOT_W2" in t).sum()),
            "n_hot_W1W2_excess": int(g.anomaly_tags.apply(lambda t: "HOT_W1W2_EXCESS" in t).sum()),
            "n_KsW2_excess": int(g.anomaly_tags.apply(lambda t: "KS_W2_EXCESS" in t).sum()),
            "n_opt_nir_slope_anomaly": int(g.anomaly_tags.apply(lambda t: any("SLOPE" in x for x in t)).sum()),
            "n_clean": int(g.clean.sum()),
            "lane15_verdicts": g.lane15_verdict.value_counts().to_dict(),
        }

    heph = []
    for lab, sid in HEPHAISTOS.items():
        row = df[(df.source_id == sid) & (df.group == "hephaistos")]
        entry = {"label": lab, "gaia_dr3_source_id": str(sid), **HEPHAISTOS_LIT[lab]}
        if not row.empty:
            r = row.iloc[0]
            entry["lane15_measured"] = {k: rec(r)[k] for k in (
                "ra", "dec", "parallax", "ruwe", "phot_g_mean_mag", "bp_rp", "j_m", "h_m", "ks_m",
                "w1mpro", "w2mpro", "w3mpro", "w3mpro_error", "w4mpro", "w4mpro_error", "w3snr", "w4snr",
                "allwise_ph_qual", "cc_flags", "ext_flag", "allwise_nb", "allwise_sep_arcsec",
                "W1_W2_z", "Ks_W3_z", "W1_W3_z", "Ks_W4_z", "W1_W4_z", "GRP_J_z", "J_Ks_z",
                "W3_excess_frac", "n_gaia_nbr_12", "n_allwise_nbr_12", "nearest_allwise_nbr_arcsec",
                "gal_b", "legacy_star_w3_vega", "legacy_star_w3_snr", "legacy_deblended_Ks_W3_z",
                "legacy_n_galaxy_nbr_12", "legacy_n_w3det_nbr_12", "legacy_nearest_w3det_nbr",
                "legacy_nbr_w3_flux_over_allwise", "legacy_nbr_w4_flux_over_allwise",
                "contamination_flags", "anomaly_tags", "clean", "lane15_verdict")}
        heph.append(entry)
    statuses = [h["status"] for h in heph]
    orig = [h["status"] for h in heph if h["label"] in "ABCDEFG"]
    scorecard = {
        "as_of": "2026-12-08",
        "original_7_A_to_G": {
            "killed_direct_high_resolution": sum(s in ("KILLED_JWST_DIRECT", "KILLED_VLBI_DIRECT") for s in orig),
            "killed_strong_archival": sum(s == "KILLED_ARCHIVAL_STRONG" for s in orig),
            "likely_contaminated_pending": sum(s == "LIKELY_CONTAMINATED_PENDING_JWST" for s in orig),
            "open_unexplained": sum(s == "OPEN_UNEXPLAINED" for s in orig),
        },
        "extended_10_A_to_J": {s: statuses.count(s) for s in sorted(set(statuses))},
        "confirmed_dyson_spheres": 0,
        "candidates": heph,
    }

    def top(g, n=25):
        g = g.copy()
        g["_score"] = g[["Ks_W3_z", "W1_W3_z", "Ks_W4_z", "W1_W4_z"]].max(axis=1)
        return [rec(r) for _, r in g.sort_values("_score", ascending=False).head(n).drop(columns="_score").iterrows()]

    hz = df[df.group == "hz_host"]
    hz_flagged = hz[hz.anomaly_tags.apply(len) > 0]
    zz = hz.Ks_W3_z.dropna()
    out = {
        "lane": 15,
        "title": "Gaia DR3 + AllWISE + 2MASS mid-IR excess / colour-anomaly sweep; Project Hephaistos audit",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "data_sources": {
            "nasa_exoplanet_archive": f"{NEA_TAP} pscomppars",
            "gaia_dr3": f"{GAIA_TAP} gaiadr3.gaia_source + allwise_best_neighbour + tmass_psc_xsc_best_neighbour (+ gaiadr1.*_original_valid)",
            "irsa_allwise": f"{IRSA_TAP} allwise_p3as_psd",
            "fetch_meta": meta.get("fetched_utc"),
            "vizier_note": "CDS VizieR (unistra) returned an outage page; CfA mirror metadata DB unreachable on 2026-12-08, so VizieR was not used. Contardo & Hogg 53 Gaia IDs taken from arXiv:2403.18941v2 HTML table.",
        },
        "method": {
            "temperate_definition": "pscomppars, sy_dist<100 pc, 0.2<=pl_insol<=2.0 S_earth, or pl_insol null and 175<=pl_eqt<=330 K",
            "reference_locus": "Gaia DR3 parallax>10 mas, parallax_over_error>20, RUWE<1.2, AllWISE cc_flags='0000', ext_flag=0, unique crossmatches, |M_G - median M_G(BP-RP)|<1; per colour only ph_qual 'A' in both bands; W3 colours restricted to Ks<10.5 and W4 colours to Ks<7.5 with W4 ph_qual A or B (completeness / anti-Eddington-bias); equal-count BP-RP bins (>=25 stars, ~150 bins per colour), median and 1.4826*MAD, linear interpolation; separate loci for WISE-saturated (W1<8.1 or W2<6.7 etc.) and unsaturated regimes",
            "z_score": "(colour - locus_median) / sqrt(locus_sigma^2 + phot_err^2); computed only where both bands have ph_qual A or B",
            "excess_rule": "W3_EXCESS: z(Ks-W3) (fallback W1-W3) >= 3 and w3snr>=5; W4_EXCESS: z (Ks-W4, else W3-W4, else W1-W4) >=3 and w4snr>=3; TEMPERATE_300K_EXCESS_NO_HOT_W2 when W3 excess and z(W1-W2)<3",
            "contamination_vetoes": list(hard),
            "covering_factor_model": "gamma/(1-gamma)*X = W3 fractional excess, X=[B_nu(300K)/300^4]/[B_nu(Teff)/Teff^4] at 11.56 um (blackbody photosphere; Suazo+2022-style toy)",
        },
        "reference_sample": {"n_after_ms_filter": int(len(ref))},
        "locus": loci,
        "group_summary": groups,
        "empirical_background": {
            "n_targets_with_irsa_match": int(n_t),
            "n_unrelated_allwise_w3snr3_sources_within_12arcsec": n_bg,
            "surface_density_per_arcsec2": dens,
            "surface_density_per_deg2": dens * 3600**2 if np.isfinite(dens) else None,
            "prob_W3_source_within_3arcsec_per_star": p_blend3,
            "note": "Sources within 12 arcsec of the targets but not the primary match; a lower bound, because a background object within ~3-6 arcsec is usually blended into the primary in W3/W4 and is not catalogued separately",
        },
        "legacy_dr10_deblending": legacy_bg,
        "hz_host_statistics": {
            "n_hz_planets": int(len(nea)),
            "n_hz_hosts": int(nea.hostname.nunique()),
            "n_hosts_scored": int(len(hz)),
            "Ks_W3_z_median": float(zz.median()) if len(zz) else None,
            "Ks_W3_z_robust_sigma": float(1.4826 * np.median(np.abs(zz - zz.median()))) if len(zz) else None,
            "n_Ks_W3_z_ge_3": int((zz >= 3).sum()),
            "expected_gaussian_ge_3": float(len(zz) * 0.00135),
            "median_gamma300K_3sigma_upper_clean": float(hz[hz.clean].gamma300K_3sigma_upper.median()),
            "hosts_without_gaia_dr3_id": meta.get("hz_hosts_without_gaia_dr3_id"),
        },
        "hephaistos_scorecard_2026_12": scorecard,
        "hz_hosts_flagged": [rec(r) for _, r in hz_flagged.iterrows()],
        "hz_hosts_top_by_W3W4_z": top(hz),
        "contardo_hogg_targets": [rec(r) for _, r in df[df.group == "contardo_hogg"].iterrows()],
        "torlakcik2026": [rec(r) for _, r in df[df.group == "torlakcik2026"].iterrows()],
        "all_hz_hosts": [rec(r) for _, r in hz.iterrows()],
    }
    hz_exc = hz[hz.anomaly_tags.apply(lambda t: "W3_EXCESS" in t or "W4_EXCESS" in t)]
    gam = hz.gamma300K_3sigma_upper.dropna()
    out["headline"] = {
        "confirmed_dyson_spheres_or_orbital_biospheres": 0,
        "hz_hosts_scored_KsW3": int(hz.Ks_W3_z.notna().sum()),
        "hz_hosts_W3_or_W4_excess": {r.label: r.lane15_verdict for r in hz_exc.itertuples()},
        "hz_hosts_with_excess_surviving_all_vetoes": int((hz_exc.clean & hz_exc.lane15_verdict.str.startswith("EXCESS_PERSISTS_AT_STAR (")).sum()),
        "gamma300K_3sigma_upper_percentiles_10_50_90": [float(x) for x in np.percentile(gam, [10, 50, 90])] if len(gam) else None,
        "n_hz_hosts_gamma300K_below_1e-3": int((gam < 1e-3).sum()),
        "expected_chance_W3_sources_within_3arcsec_among_scored_hz_hosts": float(p_blend3 * hz.Ks_W3_z.notna().sum()),
        "hephaistos_lane15_verdicts": {h["label"]: h.get("lane15_measured", {}).get("lane15_verdict") for h in heph},
    }
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.write_text(json.dumps(out, indent=1, default=str))
    log(f"wrote {RESULTS}")
    for k, v in groups.items():
        log(f"{k}: {v}")
    log(f"background: {out['empirical_background']}")
    log(f"hz stats: { {k: v for k, v in out['hz_host_statistics'].items() if k != 'hosts_without_gaia_dr3_id'} }")




# Legacy Surveys DR10 Tractor forced WISE photometry deblends WISE sources
# using the optical morphology (Lang 2014 / Dey+2019), unlike AllWISE.
LEGACY_TAP = "https://datalab.noirlab.edu/tap"
AB_MINUS_VEGA = {"w1": 2.699, "w2": 3.339, "w3": 5.174, "w4": 6.620}  # Legacy Surveys docs / Jarrett+2011


def fetch_legacy() -> None:
    """Tractor catalogue within 12" of every target with a W3/W4 excess."""
    scored = pd.read_csv(DATA / "lane15_targets_scored.csv")
    exc = scored[scored.anomaly_tags.str.contains("W3_EXCESS|W4_EXCESS")
                 | scored.group.isin(["hephaistos", "torlakcik2026"])].drop_duplicates("source_id")
    rows = []
    for r in exc.itertuples():
        rad = 12.0 / 3600.0
        dra = rad / np.cos(np.radians(r.dec))
        q = (f"SELECT ra, dec, type, mag_g, mag_r, mag_z, mag_w1, mag_w2, mag_w3, mag_w4, "
             f"snr_w1, snr_w2, snr_w3, snr_w4, pmra, pmdec, ref_cat, ref_id, ls_id FROM ls_dr10.tractor "
             f"WHERE dec BETWEEN {r.dec - rad} AND {r.dec + rad} AND ra BETWEEN {r.ra - dra} AND {r.ra + dra}")
        d = run_tap(LEGACY_TAP, q, async_=False)
        d["sep_arcsec"] = 3600 * np.hypot((d.ra - r.ra) * np.cos(np.radians(r.dec)), d.dec - r.dec)
        d = d[d.sep_arcsec <= 12.0]
        d.insert(0, "target_id", r.source_id)
        rows.append(d)
        log(f"  legacy {r.label}: {len(d)} sources")
    out = pd.concat(rows, ignore_index=True)
    out.to_csv(DATA / "legacy_dr10_tractor_12arcsec_excess_targets.csv", index=False)
    log(f"legacy rows: {len(out)} for {len(exc)} excess targets")


def legacy_deblend(df: pd.DataFrame, loci: dict) -> pd.DataFrame:
    f = DATA / "legacy_dr10_tractor_12arcsec_excess_targets.csv"
    if not f.exists():
        return df
    lg = pd.read_csv(f)
    recs = []
    for row in df.itertuples():
        g = lg[lg.target_id == row.source_id]
        rec = {"legacy_coverage": bool(len(g))}
        if len(g):
            # Tractor source matching the star: Gaia-referenced PSF within 1.5"
            st = g[(g.sep_arcsec < 1.5)].sort_values("sep_arcsec").head(1)
            oth = g.drop(st.index)
            if len(st):
                s0 = st.iloc[0]
                w3v = s0.mag_w3 - AB_MINUS_VEGA["w3"]
                w3e = 1.0857 / s0.snr_w3 if s0.snr_w3 and s0.snr_w3 > 0 else np.nan
                med, sig = eval_locus(loci, "Ks_W3|unsat", row.bp_rp)
                col = row.ks_m - w3v
                rec.update({
                    "legacy_star_type": s0.type, "legacy_star_w3_vega": w3v, "legacy_star_w3_snr": s0.snr_w3,
                    "legacy_star_w4_vega": s0.mag_w4 - AB_MINUS_VEGA["w4"], "legacy_star_w4_snr": s0.snr_w4,
                    "legacy_deblended_Ks_W3_z": (col - med) / np.sqrt(sig**2 + w3e**2 + row.ks_msigcom**2)
                    if np.isfinite(w3e) else np.nan,
                })
            w3n = oth[oth.snr_w3 >= 3]
            w4n = oth[oth.snr_w4 >= 3]
            fl3 = np.sum(10 ** (-0.4 * (w3n.mag_w3 - AB_MINUS_VEGA["w3"])))
            fl4 = np.sum(10 ** (-0.4 * (w4n.mag_w4 - AB_MINUS_VEGA["w4"])))
            rec.update({
                "legacy_n_nbr_12": int(len(oth)),
                "legacy_n_galaxy_nbr_12": int((oth.type.isin(["REX", "EXP", "DEV", "SER"])).sum()),
                "legacy_n_w3det_nbr_12": int(len(w3n)),
                "legacy_nearest_w3det_nbr": float(w3n.sep_arcsec.min()) if len(w3n) else np.nan,
                "legacy_nbr_w3_flux_over_allwise": fl3 / 10 ** (-0.4 * row.w3mpro) if len(w3n) else 0.0,
                "legacy_nbr_w4_flux_over_allwise": fl4 / 10 ** (-0.4 * row.w4mpro) if len(w4n) else 0.0,
            })
        recs.append(rec)
    return pd.concat([df.reset_index(drop=True), pd.DataFrame(recs)], axis=1)




TMASS_EPOCH = 1999.5  # mid-point of 2MASS survey (1997-2001)


def fetch_tmass_fallback() -> None:
    """2MASS PSC from IRSA for targets whose Gaia DR3 2MASS best neighbour is missing."""
    phot = pd.read_csv(DATA / "gaia_allwise_2mass_targets.csv")
    miss = phot[phot.j_m.isna()].drop_duplicates("source_id")
    rows = []
    for r in miss.itertuples():
        dt = TMASS_EPOCH - r.ref_epoch
        dec = r.dec + (r.pmdec if np.isfinite(r.pmdec) else 0) * dt / 3.6e6
        ra = r.ra + (r.pmra if np.isfinite(r.pmra) else 0) * dt / 3.6e6 / np.cos(np.radians(r.dec))
        q = (f"SELECT designation, ra, dec, j_m, j_msigcom, h_m, h_msigcom, k_m, k_msigcom, ph_qual, cc_flg, jdate "
             f"FROM fp_psc WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {6.0 / 3600}))")
        d = run_tap(IRSA_TAP, q, async_=False)
        if len(d):
            d["sep_arcsec"] = 3600 * np.hypot((d.ra - ra) * np.cos(np.radians(dec)), d.dec - dec)
            d = d.sort_values("sep_arcsec").head(1)
            d.insert(0, "source_id", r.source_id)
            rows.append(d)
        log(f"  2MASS fallback {r.source_id}: {len(d)} match")
    out = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
    out.to_csv(DATA / "irsa_2mass_fallback.csv", index=False)


if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "fetch"
    if stage == "fetch":
        fetch()
    elif stage == "tmass":
        fetch_tmass_fallback()
    elif stage == "legacy":
        fetch_legacy()
    elif stage == "analyze":
        analyze()
    else:
        raise SystemExit(__doc__)
