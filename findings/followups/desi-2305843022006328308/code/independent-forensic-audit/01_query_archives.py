#!/usr/bin/env python3
"""Step 1: Query ESA Gaia DR3/DR4, NOIRLab DESI DR1, SIMBAD, VizieR, IRSA ZTF, and OpenAlex."""
import json
import pathlib
import requests
from urllib.parse import urlencode

OUT_DIR = pathlib.Path(__file__).resolve().parent
OUT_DIR.mkdir(parents=True, exist_ok=True)

RA = 180.19616921157305
DEC = 78.7947139278077
GAIA_ID = 1717410430709663616
DESI_ID = 2305843022006328308

HEADERS = {"User-Agent": "AstrophysicsForensicAudit/1.0"}


def tap_query(url, adql, timeout=60):
    resp = requests.post(
        url,
        data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": adql},
        headers=HEADERS,
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json()


def tap_to_dicts(res):
    cols = [m["name"] for m in res.get("metadata", [])]
    rows = res.get("data", [])
    return [dict(zip(cols, r)) for r in rows]


results = {}

# 1. ESA Gaia TAP: discover gaiadr4 tables and query DR3 & DR4
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
print("Querying ESA Gaia TAP schemas/tables...")
try:
    t_res = tap_query(
        GAIA_TAP,
        "SELECT schema_name, table_name FROM tap_schema.tables "
        "WHERE schema_name IN ('gaiadr3', 'gaiadr4') ORDER BY schema_name, table_name",
    )
    tables = tap_to_dicts(t_res)
    results["gaia_tables"] = tables
    dr4_tables = [t["table_name"] for t in tables if t["schema_name"] == "gaiadr4"]
    dr3_tables = [t["table_name"] for t in tables if t["schema_name"] == "gaiadr3"]
    print(f"Found {len(dr3_tables)} gaiadr3 tables, {len(dr4_tables)} gaiadr4 tables")
    print("DR4 tables sample:", dr4_tables[:30])
except Exception as e:
    print("Gaia table list error:", e)
    results["gaia_tables_error"] = str(e)
    dr4_tables = []

# Query gaiadr3.gaia_source, astrophysical_parameters, vari_summary, nss_two_body_orbit
for tbl in [
    "gaiadr3.gaia_source",
    "gaiadr3.astrophysical_parameters",
    "gaiadr3.vari_summary",
    "gaiadr3.nss_two_body_orbit",
    "gaiadr3.nss_acceleration_astro",
    "gaiadr3.nss_non_linear_spectro",
]:
    try:
        r = tap_query(GAIA_TAP, f"SELECT * FROM {tbl} WHERE source_id = {GAIA_ID}")
        rows = tap_to_dicts(r)
        results[tbl] = rows
        print(f"  {tbl}: {len(rows)} rows")
    except Exception as e:
        print(f"  {tbl} error: {e}")
        results[f"{tbl}_error"] = str(e)

# Query gaiadr4 tables if present
if dr4_tables:
    # Check key DR4 tables
    candidate_dr4 = [
        t for t in dr4_tables
        if any(k in t.lower() for k in [
            "gaia_source", "astrophysical", "vari_summary", "nss_", "rv", "epoch", "binary", "xp_summary"
        ])
    ]
    print("Checking DR4 candidate tables:", candidate_dr4)
    for tbl in candidate_dr4:
        full_tbl = tbl if "." in tbl else f"gaiadr4.{tbl}"
        try:
            r = tap_query(GAIA_TAP, f"SELECT * FROM {full_tbl} WHERE source_id = {GAIA_ID}", timeout=30)
            rows = tap_to_dicts(r)
            results[full_tbl] = rows
            if rows:
                print(f"  HIT {full_tbl}: {len(rows)} rows")
            else:
                print(f"  {full_tbl}: 0 rows")
        except Exception as e:
            print(f"  {full_tbl} skipped/err: {str(e)[:120]}")

# Check Gaia DR3/DR4 10-arcmin cone for wide comoving companions
source_tbl = "gaiadr4.gaia_source" if "gaiadr4.gaia_source" in results and results["gaiadr4.gaia_source"] else "gaiadr3.gaia_source"
print(f"Checking 10-arcmin cone in {source_tbl} for comoving companions & neighbors...")
try:
    q_cone = f"""
    SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax, parallax_error,
           pmra, pmra_error, pmdec, pmdec_error, ruwe, radial_velocity, radial_velocity_error,
           DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {RA}, {DEC})) * 3600.0 AS sep_arcsec
    FROM {source_tbl}
    WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {RA}, {DEC}, 0.166667))
    ORDER BY sep_arcsec ASC
    """
    cone_rows = tap_to_dicts(tap_query(GAIA_TAP, q_cone))
    results["gaia_10arcmin_count"] = len(cone_rows)
    results["gaia_nearest_15"] = cone_rows[:15]
    # Filter comoving candidates within 2 mas/yr of (-4.18, +4.02)
    comoving = []
    for row in cone_rows:
        if row["source_id"] == GAIA_ID:
            continue
        pmra = row.get("pmra")
        pmdec = row.get("pmdec")
        if pmra is not None and pmdec is not None:
            dpm = ((pmra - (-4.1839))**2 + (pmdec - 4.0223)**2)**0.5
            if dpm < 2.0:
                row["dpm_masyr"] = dpm
                comoving.append(row)
    results["gaia_comoving_2masyr"] = comoving
    print(f"  10-arcmin cone: {len(cone_rows)} sources; {len(comoving)} within 2 mas/yr of target PM")
except Exception as e:
    print("Gaia cone error:", e)
    results["gaia_cone_error"] = str(e)

# 2. NOIRLab Astro Data Lab TAP: DESI DR1 / EDR / DR2
DATALAB_TAP = "https://datalab.noirlab.edu/tap/sync"
print("\nQuerying NOIRLab Data Lab TAP for DESI schemas/tables...")
try:
    d_res = tap_query(
        DATALAB_TAP,
        "SELECT schema_name, table_name FROM tap_schema.tables "
        "WHERE schema_name LIKE 'desi%' ORDER BY schema_name, table_name",
    )
    desi_tables = tap_to_dicts(d_res)
    results["datalab_desi_tables"] = desi_tables
    print(f"Found {len(desi_tables)} DESI tables across schemas:", sorted(set(t["schema_name"] for t in desi_tables)))
    for t in desi_tables:
        if "rv" in t["table_name"].lower() or "zpix" in t["table_name"].lower() or "zall" in t["table_name"].lower() or "exp" in t["table_name"].lower() or "mws" in t["table_name"].lower():
            print(f"    {t['schema_name']}.{t['table_name']}")
except Exception as e:
    print("DataLab table list error:", e)
    results["datalab_error"] = str(e)
    desi_tables = []

# Query DESI DR1 zpix, zall_pix, zall_tile, exposures, fibermap, and any rv/mws tables by targetid and coords
for schema in sorted(set(t["schema_name"] for t in desi_tables)):
    tbls = [t["table_name"] for t in desi_tables if t["schema_name"] == schema]
    for tbl in tbls:
        if tbl in ("zpix", "zall_pix", "zall_tile", "fibermap", "rvpix", "rvtab", "mwsall", "zcat"):
            full = f"{schema}.{tbl}"
            try:
                r = tap_query(DATALAB_TAP, f"SELECT * FROM {full} WHERE targetid = {DESI_ID}", timeout=45)
                rows = tap_to_dicts(r)
                results[f"datalab_{full}_tid"] = rows
                print(f"  {full} (targetid): {len(rows)} rows")
            except Exception as e:
                print(f"  {full} (targetid) err: {str(e)[:100]}")
            # Also cone search 5 arcsec on zpix/zall_pix/zall_tile
            if tbl in ("zpix", "zall_pix", "zall_tile"):
                try:
                    rc = tap_query(
                        DATALAB_TAP,
                        f"SELECT targetid, survey, program, healpix, spectype, subtype, z, zerr, zwarn, deltachi2, "
                        f"coadd_fiberstatus, mean_fiber_ra, mean_fiber_dec, coadd_numexp, coadd_exptime "
                        f"FROM {full} WHERE q3c_radial_query(mean_fiber_ra, mean_fiber_dec, {RA}, {DEC}, 0.002)",
                        timeout=45,
                    )
                    rows_c = tap_to_dicts(rc)
                    results[f"datalab_{full}_cone"] = rows_c
                    print(f"  {full} (cone 7.2\"): {len(rows_c)} rows")
                except Exception as e:
                    print(f"  {full} (cone) err: {str(e)[:100]}")

# Also check if there are any other tables in desi_dr1 with 'rv' or 'mws' or 'exp'
for t in desi_tables:
    full = f"{t['schema_name']}.{t['table_name']}"
    if any(k in t["table_name"].lower() for k in ("rv", "mws", "exp")) and f"datalab_{full}_tid" not in results:
        try:
            r = tap_query(DATALAB_TAP, f"SELECT * FROM {full} WHERE targetid = {DESI_ID}", timeout=30)
            rows = tap_to_dicts(r)
            results[f"datalab_{full}_tid"] = rows
            if rows:
                print(f"  HIT {full}: {len(rows)} rows")
        except Exception as e:
            pass

# 3. SIMBAD TAP (10 arcsec cone)
print("\nQuerying SIMBAD TAP...")
try:
    sim_res = tap_query(
        "https://simbad.cds.unistra.fr/simbad/sim-tap/sync",
        f"SELECT main_id, otype, ra, dec, rvz_radvel, rvz_err, sp_type, "
        f"DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {RA}, {DEC})) * 3600.0 AS sep_arcsec "
        f"FROM basic WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {RA}, {DEC}, 0.01)) = 1",
    )
    results["simbad_36arcsec"] = tap_to_dicts(sim_res)
    print(f"  SIMBAD (36\"): {len(results['simbad_36arcsec'])} rows")
except Exception as e:
    print("SIMBAD error:", e)

# 4. IRSA ZTF Lightcurve API
print("\nQuerying IRSA ZTF Lightcurve API...")
try:
    ztf_url = f"https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+{RA}+{DEC}+0.0005556&FORMAT=CSV"
    zresp = requests.get(ztf_url, headers=HEADERS, timeout=60)
    zresp.raise_for_status()
    ztf_path = OUT_DIR / "ztf_lightcurve.csv"
    ztf_path.write_text(zresp.text)
    lines = [l for l in zresp.text.splitlines() if l.strip()]
    print(f"  ZTF CSV saved: {len(lines)-1} total rows")
    results["ztf_total_rows"] = len(lines) - 1
except Exception as e:
    print("ZTF error:", e)
    results["ztf_error"] = str(e)

# 5. IRSA NEOWISE-R Single Exposure TAP
print("\nQuerying IRSA NEOWISE-R TAP...")
try:
    neo_res = tap_query(
        "https://irsa.ipac.caltech.edu/TAP/sync",
        f"SELECT ra, dec, mjd, w1mpro, w1sigmpro, w2mpro, w2sigmpro, qual_frame, qi_fact, saa_sep, moon_masked "
        f"FROM neowiser_p1bs_psd "
        f"WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {RA}, {DEC}, 0.000833)) = 1",
        timeout=60,
    )
    neo_rows = tap_to_dicts(neo_res)
    results["neowise_count"] = len(neo_rows)
    (OUT_DIR / "neowise_epochs.json").write_text(json.dumps(neo_rows, indent=2))
    print(f"  NEOWISE-R epochs: {len(neo_rows)}")
except Exception as e:
    print("NEOWISE error:", e)
    results["neowise_error"] = str(e)

# 6. OpenAlex exact ID search
print("\nQuerying OpenAlex...")
for q in [str(GAIA_ID), str(DESI_ID), "J120047.08+784740.9"]:
    try:
        oresp = requests.get(
            "https://api.openalex.org/works",
            params={"search": f'"{q}"', "per-page": 5},
            headers=HEADERS,
            timeout=30,
        )
        oresp.raise_for_status()
        od = oresp.json()
        results[f"openalex_{q}"] = {
            "count": od.get("meta", {}).get("count", 0),
            "titles": [w.get("title") for w in od.get("results", [])],
        }
        print(f"  OpenAlex '{q}': {results[f'openalex_{q}']['count']} hits")
    except Exception as e:
        print(f"  OpenAlex '{q}' err: {e}")

(OUT_DIR / "01_archive_results.json").write_text(json.dumps(results, indent=2, default=str))
print("\nSaved 01_archive_results.json")
