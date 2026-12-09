#!/usr/bin/env python3
"""Step 3b: Clean queries to NOIRLab DESI DR1/EDR, SPARCL spectrum, SIMBAD, VizieR, LS DR10, and Gaia DR4."""
import csv
import io
import json
import pathlib
import requests

OUT_DIR = pathlib.Path(__file__).resolve().parent
RA = 180.19616921157305
DEC = 78.7947139278077
GAIA_ID = 1717410430709663616
DESI_ID = 2305843022006328308
HEADERS = {"User-Agent": "AstrophysicsForensicAudit/1.0"}


def tap_csv(url, adql, timeout=45):
    resp = requests.post(
        url,
        data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql},
        headers=HEADERS,
        timeout=timeout,
    )
    resp.raise_for_status()
    txt = resp.text.strip()
    if txt.startswith("<?xml") or txt.startswith("<VOTABLE"):
        raise RuntimeError(f"TAP XML error: {txt[:200]}")
    return list(csv.DictReader(io.StringIO(txt)))


out = {}
DATALAB_TAP = "https://datalab.noirlab.edu/tap/sync"

print("1. Querying NOIRLab Data Lab DESI DR1 & EDR...")
for tbl in [
    "desi_dr1.zpix",
    "desi_dr1.ztile",
    "desi_dr1.mws",
    "desi_dr1.target",
    "desi_dr1.fiberassign",
    "desi_dr1.potential",
    "desi_dr1.photometry",
    "desi_edr.zpix",
    "desi_edr.ztile",
]:
    try:
        rows = tap_csv(DATALAB_TAP, f"SELECT * FROM {tbl} WHERE targetid = {DESI_ID}", timeout=40)
        out[f"{tbl}_tid"] = rows
        print(f"  {tbl} (tid): {len(rows)} rows")
    except Exception as e:
        print(f"  {tbl} (tid) err: {str(e)[:120]}")

# Coordinate cone search on desi_dr1.zpix, desi_dr1.ztile, desi_dr1.mws (10 arcsec)
for tbl, rcol, dcol in [
    ("desi_dr1.zpix", "mean_fiber_ra", "mean_fiber_dec"),
    ("desi_dr1.ztile", "mean_fiber_ra", "mean_fiber_dec"),
    ("desi_dr1.mws", "target_ra", "target_dec"),
    ("desi_dr1.fiberassign", "target_ra", "target_dec"),
]:
    try:
        rows = tap_csv(
            DATALAB_TAP,
            f"SELECT * FROM {tbl} WHERE q3c_radial_query({rcol}, {dcol}, {RA}, {DEC}, 0.003)",
            timeout=40,
        )
        out[f"{tbl}_cone"] = rows
        print(f"  {tbl} (cone 10.8\"): {len(rows)} rows")
    except Exception as e:
        print(f"  {tbl} (cone) err: {str(e)[:120]}")

# Check ALL exposures on tile 40135
for tbl in ["desi_dr1.exposure", "desi_dr1.frame", "desi_dr1.tile"]:
    try:
        rows = tap_csv(DATALAB_TAP, f"SELECT * FROM {tbl} WHERE tileid = 40135", timeout=30)
        out[f"{tbl}_tile40135"] = rows
        print(f"  {tbl} (tile 40135): {len(rows)} rows")
    except Exception as e:
        print(f"  {tbl} err: {str(e)[:120]}")

# Legacy Survey DR10 tractor
for ls_tbl in ["ls_dr10.tractor", "ls_dr9.tractor"]:
    try:
        rows = tap_csv(
            DATALAB_TAP,
            f"SELECT ra, dec, type, mag_g, mag_r, mag_i, mag_z, mag_w1, mag_w2, "
            f"flux_g, flux_r, flux_z, flux_w1, flux_w2, ebv, nobs_g, nobs_r, nobs_z, "
            f"gaia_phot_g_mean_mag, parallax, pmra, pmdec "
            f"FROM {ls_tbl} WHERE q3c_radial_query(ra, dec, {RA}, {DEC}, 0.001)",
            timeout=30,
        )
        out[f"{ls_tbl}_cone"] = rows
        print(f"  {ls_tbl}: {len(rows)} rows")
        if rows:
            break
    except Exception as e:
        print(f"  {ls_tbl} err: {str(e)[:120]}")

print("\n2. Querying SPARCL API for raw DESI spectrum...")
try:
    sf_resp = requests.post(
        "https://astrosparcl.datalab.noirlab.edu/sparc/find/",
        json={
            "outfields": [
                "sparcl_id", "data_release", "targetid", "ra", "dec",
                "redshift", "redshift_err", "redshift_warning", "spectype", "specprimary", "survey", "program"
            ],
            "search": [
                ["ra", RA - 0.002, RA + 0.002],
                ["dec", DEC - 0.002, DEC + 0.002],
            ],
        },
        headers=HEADERS,
        timeout=60,
    )
    sf_resp.raise_for_status()
    sf = sf_resp.json()
    out["sparcl_find"] = sf
    recs = sf.get("records", sf) if isinstance(sf, dict) else sf
    print(f"  SPARCL find: {len(recs)} records")
    for r in recs:
        print("   ", r)
    sids = [r["sparcl_id"] for r in recs if isinstance(r, dict) and "sparcl_id" in r]
    if sids:
        sr_resp = requests.post(
            "https://astrosparcl.datalab.noirlab.edu/sparc/retrieve/",
            json={
                "include": "wavelength,flux,ivar,mask,model,sparcl_id,data_release,targetid,redshift,spectype,specprimary",
                "ids": sids,
            },
            headers=HEADERS,
            timeout=90,
        )
        sr_resp.raise_for_status()
        (OUT_DIR / "sparcl_spectrum.json").write_text(sr_resp.text)
        sr = sr_resp.json()
        print(f"  SPARCL retrieved {len(sr)} spectrum record(s)! Saved sparcl_spectrum.json")
        out["sparcl_retrieved_count"] = len(sr)
except Exception as e:
    print("  SPARCL error:", e)
    out["sparcl_error"] = str(e)

print("\n3. Querying SIMBAD sim-script (30 arcsec)...")
try:
    r = requests.get(
        "https://simbad.cds.unistra.fr/simbad/sim-script",
        params={"script": f'output console=off script=off\nformat object "%IDLIST(1) | %OTYPE | %COO(d;A D) | %RV | %SP"\nquery coo {RA} {DEC} radius=30s'},
        headers=HEADERS,
        timeout=30,
    )
    print(f"  SIMBAD status={r.status_code}: {r.text.strip()[:300]}")
    out["simbad_script"] = r.text.strip()
except Exception as e:
    print("  SIMBAD err:", e)

print("\n4. Querying VizieR TAP for multi-wavelength & spectroscopic catalogs...")
VIZ_TAP = "https://tapvizier.cds.unistra.fr/TAPVizieR/tap/sync"
viz_queries = {
    "2MASS": f'SELECT * FROM "II/246/out" WHERE 1=CONTAINS(POINT(\'ICRS\', RAJ2000, DEJ2000), CIRCLE(\'ICRS\', {RA}, {DEC}, 0.0014))',
    "AllWISE": f'SELECT * FROM "II/328/allwise" WHERE 1=CONTAINS(POINT(\'ICRS\', RAJ2000, DEJ2000), CIRCLE(\'ICRS\', {RA}, {DEC}, 0.0014))',
    "CatWISE2020": f'SELECT * FROM "II/365/catwise" WHERE 1=CONTAINS(POINT(\'ICRS\', RA_ICRS, DE_ICRS), CIRCLE(\'ICRS\', {RA}, {DEC}, 0.0014))',
    "GALEX_AIS": f'SELECT * FROM "II/335/galex_ais" WHERE 1=CONTAINS(POINT(\'ICRS\', RAJ2000, DEJ2000), CIRCLE(\'ICRS\', {RA}, {DEC}, 0.0014))',
    "LAMOST_DR7_LRS": f'SELECT * FROM "V/156/dr7lrs" WHERE 1=CONTAINS(POINT(\'ICRS\', RAJ2000, DEJ2000), CIRCLE(\'ICRS\', {RA}, {DEC}, 0.002))',
    "SDSS_DR16": f'SELECT * FROM "V/154/sdss16" WHERE 1=CONTAINS(POINT(\'ICRS\', RA_ICRS, DE_ICRS), CIRCLE(\'ICRS\', {RA}, {DEC}, 0.0014))',
    "BailerJones_DR3": f'SELECT * FROM "I/352/gedr3dis" WHERE Source = {GAIA_ID}',
}
for name, q in viz_queries.items():
    try:
        rows = tap_csv(VIZ_TAP, q, timeout=30)
        out[f"vizier_{name}"] = rows
        print(f"  VizieR {name}: {len(rows)} rows")
    except Exception as e:
        print(f"  VizieR {name} err: {str(e)[:120]}")

print("\n5. Querying additional Gaia DR4 tables...")
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
for tbl in [
    "gaiadr4.all_source_astrometry",
    "gaiadr4.all_source_photometry",
    "gaiadr4.all_source_flags",
    "gaiadr4.ap_xp",
    "gaiadr4.ap_xp_supp",
    "gaiadr4.ap_class",
    "gaiadr4.ap_chem",
    "gaiadr4.bh_two_body_orbit",
    "gaiadr4.vari_summary",
]:
    try:
        rows = tap_csv(GAIA_TAP, f"SELECT * FROM {tbl} WHERE source_id = {GAIA_ID}", timeout=45)
        out[tbl] = rows
        print(f"  {tbl}: {len(rows)} rows")
    except Exception as e:
        print(f"  {tbl} err: {str(e)[:120]}")

# Try Gaia DR4 DataLink specifically for EPOCH_PHOTOMETRY and EPOCH_ASTROMETRY
print("\n6. Trying Gaia DR4 DataLink specific products...")
for rtype in ["EPOCH_PHOTOMETRY", "EPOCH_ASTROMETRY", "RVS"]:
    try:
        r = requests.get(
            "https://gea.esac.esa.int/data-server/data",
            params={"ID": f"Gaia DR4 {GAIA_ID}", "RETRIEVAL_TYPE": rtype, "FORMAT": "csv"},
            headers=HEADERS,
            timeout=60,
        )
        print(f"  DataLink {rtype}: HTTP {r.status_code}, len={len(r.content)}, content-type={r.headers.get('Content-Type')}")
        if r.status_code == 200 and len(r.content) > 50:
            (OUT_DIR / f"gaia_dr4_{rtype.lower()}.dat").write_bytes(r.content)
            out[f"gaia_dr4_dl_{rtype}"] = {"status": r.status_code, "len": len(r.content), "ct": r.headers.get("Content-Type")}
    except Exception as e:
        print(f"  DataLink {rtype} err: {e}")

(OUT_DIR / "03_desi_sparcl_gaia.json").write_text(json.dumps(out, indent=2, default=str))
print("\nSaved 03_desi_sparcl_gaia.json")
