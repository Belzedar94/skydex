"""Download everything the XP blue-excess test needs into a cache directory outside Git.

    python -I fetch.py --cache /path/outside/git [--try-dr4]

Sources (all anonymous):
  * Gaia TAP (ESA)        gaiadr4.gaia_source, gaiadr4.ap_xp, gaiadr4.ap_rvs, gaiadr4.xp_summary,
                          gaiadr4.nss_* (control vetting), gaiadr4.all_source_rvs, gaiadr3.synthetic_photometry_gspc
  * VizieR (CfA mirror)   I/355/xpsample  = Gaia DR3 xp_sampled_mean_spectrum (336-1020 nm, 2 nm steps)
                          I/259/tyc2, II/246/out (2MASS), II/328/allwise
  * Gaia data server      DR4 MEAN_SPECTRUM_XP / EPOCH_SPECTRUM_XP (only with --try-dr4; returned HTTP 503
                          on every attempt on 9 Dec 2026, see README)
  * STScI CDBS            Castelli-Kurucz CK04 model spectra ([M/H] = 0.0 and -0.5)
  * SVO filter service    Tycho, Gaia DR3, 2MASS, WISE passbands
"""
import argparse
import time
import urllib.parse
import urllib.request
from pathlib import Path

TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
VIZ = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
DS = "https://gea.esac.esa.int/data-server/data"
CK04 = "https://archive.stsci.edu/hlsps/reference-atlases/cdbs/grid/ck04models/ck{z}/ck{z}_{t}.fits"
SVO = "https://svo2.cab.inta-csic.es/theory/fps/fps.php?ID={fid}"

TARGET = 180549365585406848
# Control K giants. Candidate pool: Gaia DR4 gaia_source within 12 deg of the target, G 8-9.6, BP-RP 1.65-2.05,
# GSP-Phot Teff 4100-4650 K, log g 1.3-2.1, A_G 0.6-1.4, RUWE < 1.25 (the 60 nearest on the sky).
# Kept: NON_VARIABLE, no row in any gaiadr4.nss_* table, Gaia RV amplitude < 3 km/s, GSP-Spec Teff present.
# "Core" controls: the ten hand-picked closest matches (HD 35547 = 3446959577168370176 was named in the task).
CORE = [3446959577168370176, 156461397985725568, 156150377931888512, 3422695039169659008,
        3446475448453598464, 3446805989138085248, 157144302083290240, 184512005493868928,
        3447731262531473280, 157501261107966592]
SELECT = ("SELECT TOP 60 g.source_id, DISTANCE(POINT(g.ra,g.dec),POINT(77.9225486,31.6452033)) AS sep, "
          "g.phot_variable_flag FROM gaiadr4.gaia_source g JOIN gaiadr4.ap_xp a ON a.source_id=g.source_id "
          "WHERE 1=CONTAINS(POINT(g.ra,g.dec),CIRCLE(77.9225486,31.6452033,12)) AND g.phot_g_mean_mag BETWEEN 8.0 AND 9.6 "
          "AND g.bp_rp BETWEEN 1.65 AND 2.05 AND a.teff_gspphot BETWEEN 4100 AND 4650 AND a.logg_gspphot BETWEEN 1.3 AND 2.1 "
          "AND a.ag_gspphot BETWEEN 0.6 AND 1.4 AND g.ruwe < 1.25 ORDER BY sep")
FILTERS = ["TYCHO/TYCHO.B", "TYCHO/TYCHO.V", "GAIA/GAIA3.Gbp", "GAIA/GAIA3.G", "GAIA/GAIA3.Grp",
           "2MASS/2MASS.J", "2MASS/2MASS.H", "2MASS/2MASS.Ks", "WISE/WISE.W1", "WISE/WISE.W2", "WISE/WISE.W3"]


def http(url, data=None, tries=8, pause=10, timeout=200, ok=lambda b: len(b) > 0):
    last = None
    for _ in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "research-script"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                body = r.read()
            if ok(body):
                return body
            last = "empty or invalid body"
        except Exception as exc:  # noqa: BLE001
            last = repr(exc)
        time.sleep(pause)
    raise RuntimeError(f"giving up on {url}: {last}")


def tap(query, path):
    if not path.exists():
        data = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": query}).encode()
        path.write_bytes(http(TAP, data=data, ok=lambda b: b.startswith(b"source_id") or b.startswith(b"g")))


def viz(params, path):
    if not path.exists():
        path.write_bytes(http(VIZ + "?" + urllib.parse.urlencode(params)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--try-dr4", action="store_true", help="also try the Gaia data server for DR4 XP spectra")
    a = ap.parse_args()
    c = Path(a.cache).resolve()
    for sub in ("tap", "vizier", "ck04", "svo", "dr4"):
        (c / sub).mkdir(parents=True, exist_ok=True)
    import csv
    tap(SELECT, c / "tap" / "candidates.csv")
    cand = [int(r["source_id"]) for r in csv.DictReader(open(c / "tap" / "candidates.csv"))
            if r["phot_variable_flag"] == "NON_VARIABLE"]
    cand = [TARGET] + sorted(set(cand) | set(CORE))
    ids = ",".join(map(str, cand))
    for t in ("nss_two_body_orbit", "nss_acceleration_astro", "nss_non_linear_spectro", "nss_multiple_orbits"):
        tap(f"SELECT source_id FROM gaiadr4.{t} WHERE source_id IN ({ids})", c / "tap" / f"in_{t}.csv")
    tap("SELECT source_id, rv_amplitude, rv_std_dev, rv_nb_transits FROM gaiadr4.all_source_rvs "
        f"WHERE source_id IN ({ids})", c / "tap" / "rvs.csv")
    tap("SELECT source_id, teff_gspspec_calib, logg_gspspec_calib, mh_gspspec_calib FROM gaiadr4.ap_rvs "
        f"WHERE source_id IN ({ids})", c / "tap" / "ap_rvs.csv")
    nss = set()
    for t in ("nss_two_body_orbit", "nss_acceleration_astro", "nss_non_linear_spectro", "nss_multiple_orbits"):
        nss |= {int(r["source_id"]) for r in csv.DictReader(open(c / "tap" / f"in_{t}.csv"))}
    rva = {int(r["source_id"]): float(r["rv_amplitude"] or "nan") for r in csv.DictReader(open(c / "tap" / "rvs.csv"))}
    sp = {int(r["source_id"]) for r in csv.DictReader(open(c / "tap" / "ap_rvs.csv")) if r["teff_gspspec_calib"]}
    controls = [k for k in cand if k != TARGET and k not in nss and rva.get(k, 99) < 3.0 and k in sp]
    with open(c / "controls.csv", "w") as fh:
        fh.write("source_id,core\n" + "".join(f"{k},{int(k in CORE)}\n" for k in controls))
    ALL = [TARGET] + controls
    ids = ",".join(map(str, ALL))

    tap("SELECT g.source_id, g.ra, g.dec, g.l, g.b, g.phot_g_mean_mag, g.phot_bp_mean_mag, g.phot_rp_mean_mag, "
        "g.bp_rp, g.ruwe, g.parallax, g.parallax_error, g.phot_variable_flag, a.teff_gspphot, a.logg_gspphot, "
        "a.mh_gspphot, a.ag_gspphot, a.ebpminrp_gspphot, a.distance_gspphot "
        f"FROM gaiadr4.gaia_source g JOIN gaiadr4.ap_xp a ON a.source_id = g.source_id WHERE g.source_id IN ({ids})",
        c / "tap" / "stars.csv")
    tap(f"SELECT * FROM gaiadr4.xp_summary WHERE source_id IN ({ids})", c / "tap" / "xp_summary.csv")
    tap(f"SELECT * FROM gaiadr3.synthetic_photometry_gspc WHERE source_id IN ({ids})", c / "tap" / "dr3_gspc.csv")

    stars = {int(r["source_id"]): r for r in csv.DictReader(open(c / "tap" / "stars.csv"))}
    for sid in ALL:
        ra, dec = float(stars[sid]["ra"]), float(stars[sid]["dec"])
        pos = f"{ra:.6f} {dec:+.6f}"
        viz({"-source": "I/355/xpsample", "-c": pos, "-c.rs": "3", "-out": "_r,Source,lambda,Flux,e_Flux",
             "-out.max": "2000"}, c / "vizier" / f"xpsample_{sid}.tsv")
        for src, cols in (("I/259/tyc2", "BTmag,e_BTmag,VTmag,e_VTmag"),
                          ("II/246/out", "Jmag,e_Jmag,Hmag,e_Hmag,Kmag,e_Kmag,Qflg"),
                          ("II/328/allwise", "W1mag,e_W1mag,W2mag,e_W2mag,W3mag,e_W3mag,qph")):
            viz({"-source": src, "-c": pos, "-c.rs": "6", "-out": "_r," + cols, "-sort": "_r", "-out.max": "1"},
                c / "vizier" / f"{sid}_{src.replace('/', '_')}.tsv")

    for z in ("p00", "m05"):
        for t in range(3750, 10001, 250):
            p = c / "ck04" / f"ck{z}_{t}.fits"
            if not p.exists():
                p.write_bytes(http(CK04.format(z=z, t=t)))
    for fid in FILTERS:
        p = c / "svo" / (fid.replace("/", "_") + ".xml")
        if not p.exists():
            p.write_bytes(http(SVO.format(fid=fid)))

    if a.try_dr4:
        for rtype, idl in (("MEAN_SPECTRUM_XP", ",".join(map(str, [TARGET] + CORE))), ("EPOCH_SPECTRUM_XP", str(TARGET))):
            p = c / "dr4" / f"{rtype}.zip"
            if p.exists():
                continue
            data = urllib.parse.urlencode({"RETRIEVAL_TYPE": rtype, "ID": idl, "RELEASE": "Gaia DR4",
                                           "DATA_STRUCTURE": "DATAMODEL_GAIA", "FORMAT": "csv",
                                           "USE_ZIP_ALWAYS": "true", "VALID_DATA": "false"}).encode()
            try:
                p.write_bytes(http(DS, data=data, tries=3, pause=30, ok=lambda b: b[:2] == b"PK"))
            except RuntimeError as exc:
                print("DR4 data server:", exc)


if __name__ == "__main__":
    main()
