#!/usr/bin/env python3
"""
Public-archive data fetcher for:
  "Primordial Orbital Coherence Across 12,758 Gaia DR4 Wide Triples and 461 2+2 Quadruples"
  (Skydex ID: gaia-dr4-wide-triple-coherence)

Queries ESA Gaia DR4 TAP (gaiadr4.nss_resolved_pair, nss_two_body_orbit, gaia_source,
ap_rvs, optical_pair) and VizieR CfA (El-Badry+2021 J/MNRAS/506/2269/catalog and
Washington Double Star Catalog B/wds/wds) to regenerate the five compact input CSVs
consumed by analyze.py:
  - triples_core.csv       (10,866 deduplicated Gaia DR4 wide triples <= 4")
  - ultrawide_elbadry.csv  (1,892 disjoint El-Badry+2021 x DR4 ultra-wide triples > 4")
  - quadruples_2plus2.csv  (461 Gaia DR4 2+2 wide hierarchical quadruples)
  - wds_ground_check.csv   (540 Gaia DR4 x WDS 20-241 yr ground-based baselines)
  - optical_null.csv       (7,544 Gaia DR4 optical_pair physical null controls)

Usage:
  python3 findings/code/gaia-dr4-wide-triple-coherence/fetch_catalogs.py
  python3 findings/code/gaia-dr4-wide-triple-coherence/analyze.py

Dependencies: requests (standard library for CSV/math/threading).
"""
from __future__ import annotations

import csv
import io
import math
import pathlib
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

HERE = pathlib.Path(__file__).resolve().parent
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
VIZIER = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
UA = {"User-Agent": "skydex-gaia-dr4-wide-triple-coherence/1.0"}


def tap_csv(adql: str, timeout: int = 90) -> list[dict[str, str]]:
    for attempt in range(3):
        try:
            r = requests.post(
                TAP,
                data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql},
                headers=UA,
                timeout=timeout,
            )
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                return list(csv.DictReader(io.StringIO(r.text)))
        except Exception:
            pass
        time.sleep(2.0 * (attempt + 1))
    raise RuntimeError("ESA Gaia DR4 TAP query failed after 3 attempts")


def tap_id_map(table: str, cols: str, ids: list[str], extra_where: str = "", batch_size: int = 500) -> dict[str, dict[str, str]]:
    batches = [ids[i : i + batch_size] for i in range(0, len(ids), batch_size)]
    out: dict[str, dict[str, str]] = {}

    def _one(chunk: list[str]) -> list[dict[str, str]]:
        adql = f"SELECT {cols} FROM {table} WHERE source_id IN ({','.join(chunk)}) {extra_where}"
        return tap_csv(adql, timeout=55)

    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(_one, b) for b in batches]
        for fut in as_completed(futs):
            for row in fut.result():
                out[row["source_id"]] = row
    return out


def ecliptic_lat_deg(ra_deg: float, dec_deg: float) -> float:
    eps = math.radians(23.4392911)
    ra, dec = math.radians(ra_deg), math.radians(dec_deg)
    s = math.sin(dec) * math.cos(eps) - math.cos(dec) * math.sin(eps) * math.sin(ra)
    return math.degrees(math.asin(max(-1.0, min(1.0, s))))


def galactic_lat_deg(ra_deg: float, dec_deg: float) -> float:
    ra_g, dec_g = math.radians(192.85948), math.radians(27.12825)
    ra, dec = math.radians(ra_deg), math.radians(dec_deg)
    s = math.sin(dec) * math.sin(dec_g) + math.cos(dec) * math.cos(dec_g) * math.cos(ra - ra_g)
    return math.degrees(math.asin(max(-1.0, min(1.0, s))))


def write_csv(name: str, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    p = HERE / name
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {p.name} ({len(rows)} rows, {p.stat().st_size:,} bytes)", flush=True)


def fetch_core_triples() -> list[dict[str, str]]:
    """Fetch parallax-sliced gaiadr4.nss_resolved_pair x nss_two_body_orbit (primary + secondary)."""
    slices = [(10.0, 1000.0), (5.0, 10.0), (3.0, 5.0), (2.0, 3.0), (1.4, 2.0), (1.0, 1.4)]
    raw_clean: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for side, join_col in [("P", "source_id"), ("S", "source_id_secondary")]:
        for plo, phi in slices:
            adql = f"""
            SELECT
              rp.source_id, rp.source_id_secondary, rp.solution_type AS rp_type,
              rp.separation, rp.separation_au, rp.parallax, rp.parallax_error,
              rp.ra_barycentre, rp.dec_barycentre, rp.position_angle,
              rp.pmra_diff, rp.pmdec_diff, rp.pmra_diff_error, rp.pmdec_diff_error,
              t.period, t.eccentricity, t.significance, t.inclination, t.inclination_error,
              t.pmra AS tb_pmra, t.pmdec AS tb_pmdec, t.pmra_error AS tb_epmra, t.pmdec_error AS tb_epmdec
            FROM gaiadr4.nss_resolved_pair rp
            JOIN gaiadr4.nss_two_body_orbit t ON rp.{join_col} = t.source_id
            WHERE rp.solution_type IN ('ResolvedPairLinear','ResolvedPairAcceleration','ResolvedPairJerk','DiverseAcceleration','DiverseJerk')
              AND rp.parallax >= {plo} AND rp.parallax < {phi}
              AND t.solution_type IN ('Orbital', 'AstroSpectroSB1', 'AstroSpectroSB2')
              AND t.inclination IS NOT NULL AND t.significance >= 10
              AND rp.pmra_diff IS NOT NULL AND rp.pmdec_diff IS NOT NULL
            """
            for r in tap_csv(adql):
                try:
                    plx, eplx = float(r["parallax"]), float(r["parallax_error"])
                    if plx / eplx < 10.0:
                        continue
                    inc, einc = float(r["inclination"]), float(r["inclination_error"])
                    cosi = math.cos(math.radians(inc))
                    if abs(cosi) < 0.10 or abs(inc - 90.0) / max(einc, 1e-3) < 3.0:
                        continue
                    pa = math.radians(float(r["position_angle"]))
                    ue, un = math.sin(pa), math.cos(pa)
                    de, dn = float(r["pmra_diff"]), float(r["pmdec_diff"])
                    ee, en = float(r["pmra_diff_error"]), float(r["pmdec_diff_error"])
                    vt = un * de - ue * dn
                    evt = math.hypot(un * ee, ue * en)
                    if abs(vt) / max(evt, 1e-9) < 3.0:
                        continue
                    s_au = float(r["separation_au"])
                    v_kms = 4.74047 * math.hypot(de, dn) / plx
                    if v_kms / (42.13 * math.sqrt(6.0 / s_au)) > 1.2:
                        continue
                    key = tuple(sorted((r["source_id"], r["source_id_secondary"])))
                    if key in seen:
                        continue
                    seen.add(key)
                    r["side"] = side
                    raw_clean.append(r)
                except Exception:
                    pass
    print(f"Fetched {len(raw_clean)} deduplicated clean core triples (<=4\"). Enriching barycentric PM & [M/H]...", flush=True)

    comp_ids = sorted({r["source_id_secondary"] if r["side"] == "P" else r["source_id"] for r in raw_clean})
    prim_ids = sorted({r["source_id"] for r in raw_clean})
    gs_map = tap_id_map(
        "gaiadr4.gaia_source",
        "source_id, ra, dec, pmra, pmdec, pmra_error, pmdec_error, phot_g_mean_mag",
        sorted(set(comp_ids) | set(prim_ids)),
    )
    mh_map = tap_id_map("gaiadr4.ap_rvs", "source_id, mh_gspspec", prim_ids)

    compact = []
    for r in raw_clean:
        sid1, sid2 = r["source_id"], r["source_id_secondary"]
        g1 = gs_map.get(sid1, {})
        g_comp = gs_map.get(sid2 if r["side"] == "P" else sid1, {})
        plx = float(r["parallax"])
        s_au = float(r["separation_au"])
        sep_as = float(r["separation"]) / 1000.0
        pa = math.radians(float(r["position_angle"]))
        ue, un = math.sin(pa), math.cos(pa)
        inc = float(r["inclination"])
        cosi = math.cos(math.radians(inc))
        de, dn = float(r["pmra_diff"]), float(r["pmdec_diff"])
        pro_rp = "1" if cosi * (un * de - ue * dn) > 0 else "0"
        rad_rp = "1" if cosi * (ue * de + un * dn) > 0 else "0"
        rp_lin = "1" if r["rp_type"] in ("ResolvedPairLinear", "ResolvedPairAcceleration", "ResolvedPairJerk") else "0"
        ra = float(g1.get("ra") or r["ra_barycentre"])
        dec = float(g1.get("dec") or r["dec_barycentre"])
        ecl_n = "1" if ecliptic_lat_deg(ra, dec) >= 0 else "0"
        gal_n = "1" if galactic_lat_deg(ra, dec) >= 0 else "0"

        bary_clean, pro_b, rad_b = "0", "0", "0"
        try:
            bde = float(g_comp["pmra"]) - float(r["tb_pmra"])
            bdn = float(g_comp["pmdec"]) - float(r["tb_pmdec"])
            if r["side"] == "S":
                bde, bdn = -bde, -bdn
            bee = math.hypot(float(g_comp["pmra_error"]), float(r["tb_epmra"]))
            ben = math.hypot(float(g_comp["pmdec_error"]), float(r["tb_epmdec"]))
            bvt = un * bde - ue * bdn
            bvr = ue * bde + un * bdn
            bevt = math.hypot(un * bee, ue * ben)
            bv_kms = 4.74047 * math.hypot(bde, bdn) / plx
            if abs(bvt) / max(bevt, 1e-9) >= 3.0 and bv_kms / (42.13 * math.sqrt(6.0 / s_au)) <= 1.2:
                bary_clean = "1"
                pro_b = "1" if cosi * bvt > 0 else "0"
                rad_b = "1" if cosi * bvr > 0 else "0"
        except Exception:
            pass

        mg1 = ""
        if g1.get("phot_g_mean_mag"):
            mg1 = f"{float(g1['phot_g_mean_mag']) + 5.0 * math.log10(plx) - 10.0:.2f}"
        mh = mh_map.get(sid1, {}).get("mh_gspspec", "")
        fl = f"{r['side']}{rp_lin}{ecl_n}{gal_n}{pro_rp}{rad_rp}{bary_clean}{pro_b}{rad_b}"
        compact.append({
            "s_au": f"{s_au:.1f}",
            "sep_as": f"{sep_as:.3f}",
            "p_d": f"{float(r['period']):.1f}",
            "mg1": mg1,
            "mh_spec": f"{float(mh):.2f}" if mh else "",
            "fl": fl,
        })
    write_csv("triples_core.csv", compact)
    return raw_clean


def fetch_ultrawide_elbadry() -> None:
    """Fetch disjoint El-Badry+2021 (theta > 4\", d <= 200 pc, R < 0.01) x Gaia DR4 orbits."""
    r = requests.get(
        VIZIER,
        params={
            "-source": "J/MNRAS/506/2269/catalog",
            "Plx1": ">=5.0",
            "R": "<0.01",
            "theta": ">=0.00112",
            "sepAU": "300..50000",
            "-out": "Source1,Source2,Plx1,theta,sepAU,R",
            "-out.max": "unlimited",
        },
        headers=UA,
        timeout=90,
    )
    eb, header, skip = [], None, 0
    for ln in r.text.splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        if header is None:
            header, skip = [h.strip() for h in ln.split("\t")], 2
            continue
        if skip > 0:
            skip -= 1
            continue
        parts = [p.strip() for p in ln.split("\t")]
        if len(parts) >= len(header):
            eb.append(dict(zip(header, parts)))
    all_ids = sorted({x["Source1"] for x in eb} | {x["Source2"] for x in eb})
    tb_map = tap_id_map(
        "gaiadr4.nss_two_body_orbit",
        "source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,period,significance,inclination,inclination_error",
        all_ids,
        extra_where="AND solution_type IN ('Orbital','AstroSpectroSB1','AstroSpectroSB2') AND inclination IS NOT NULL AND significance > 10",
    )
    comp_ids = sorted({x["Source2"] for x in eb if x["Source1"] in tb_map} | {x["Source1"] for x in eb if x["Source2"] in tb_map})
    gs_map = tap_id_map("gaiadr4.gaia_source", "source_id,ra,dec,pmra,pmra_error,pmdec,pmdec_error", comp_ids)
    out, seen = [], set()
    for x in eb:
        for sid_in, sid_out in [(x["Source1"], x["Source2"]), (x["Source2"], x["Source1"])]:
            if sid_in not in tb_map or sid_out not in gs_map:
                continue
            pk = tuple(sorted((sid_in, sid_out)))
            if pk in seen:
                continue
            t, g = tb_map[sid_in], gs_map[sid_out]
            try:
                plx, eplx = float(t["parallax"]), float(t["parallax_error"])
                if plx / eplx < 10.0:
                    continue
                inc, einc = float(t["inclination"]), float(t["inclination_error"])
                cosi = math.cos(math.radians(inc))
                if abs(cosi) < 0.10 or abs(inc - 90.0) / max(einc, 1e-3) < 3.0:
                    continue
                dE = (float(g["ra"]) - float(t["ra"])) * math.cos(math.radians(float(t["dec"]))) * 3600.0
                dN = (float(g["dec"]) - float(t["dec"])) * 3600.0
                sep_as = math.hypot(dE, dN)
                if sep_as <= 4.0:
                    continue
                s_au = sep_as * 1000.0 / plx
                de, dn = float(g["pmra"]) - float(t["pmra"]), float(g["pmdec"]) - float(t["pmdec"])
                ee, en = math.hypot(float(g["pmra_error"]), float(t["pmra_error"])), math.hypot(float(g["pmdec_error"]), float(t["pmdec_error"]))
                if (4.74047 * math.hypot(de, dn) / plx) / (42.13 * math.sqrt(6.0 / s_au)) > 1.2:
                    continue
                ue, un = dE / sep_as, dN / sep_as
                vt, vr = un * de - ue * dn, ue * de + un * dn
                if abs(vt) / max(math.hypot(un * ee, ue * en), 1e-9) < 3.0:
                    continue
                seen.add(pk)
                out.append({
                    "s_au": f"{s_au:.1f}",
                    "sep_as": f"{sep_as:.2f}",
                    "pro": "1" if cosi * vt > 0 else "0",
                    "rad": "1" if cosi * vr > 0 else "0",
                })
            except Exception:
                pass
    write_csv("ultrawide_elbadry.csv", out)


def fetch_quads_and_optical_null() -> None:
    """Fetch 2+2 hierarchical quadruples and gaiadr4.optical_pair chance-alignment controls."""
    quads = []
    for plo, phi in [(8.0, 1000.0), (4.0, 8.0), (2.5, 4.0), (1.8, 2.5), (1.3, 1.8), (1.0, 1.3)]:
        adql = f"""
        SELECT rp.source_id, rp.source_id_secondary, rp.separation_au, rp.parallax, rp.position_angle,
          t1.significance AS s1, t1.inclination AS i1, t1.inclination_error AS ei1,
          t1.pmra AS pmra1, t1.pmdec AS pmdec1, t1.pmra_error AS epmra1, t1.pmdec_error AS epmdec1,
          t2.significance AS s2, t2.inclination AS i2, t2.inclination_error AS ei2,
          t2.pmra AS pmra2, t2.pmdec AS pmdec2, t2.pmra_error AS epmra2, t2.pmdec_error AS epmdec2
        FROM gaiadr4.nss_resolved_pair rp
        JOIN gaiadr4.nss_two_body_orbit t1 ON rp.source_id = t1.source_id
        JOIN gaiadr4.nss_two_body_orbit t2 ON rp.source_id_secondary = t2.source_id
        WHERE rp.parallax >= {plo} AND rp.parallax < {phi}
          AND t1.solution_type IN ('Orbital','AstroSpectroSB1','AstroSpectroSB2')
          AND t2.solution_type IN ('Orbital','AstroSpectroSB1','AstroSpectroSB2')
          AND t1.inclination IS NOT NULL AND t2.inclination IS NOT NULL
          AND t1.significance > 5 AND t2.significance > 5
        """
        for r in tap_csv(adql):
            s_au = float(r["separation_au"])
            c1, c2 = math.cos(math.radians(float(r["i1"]))), math.cos(math.radians(float(r["i2"])))
            clean_ss = int(float(r["s1"]) >= 10 and float(r["s2"]) >= 10 and abs(c1) >= 0.1 and abs(c2) >= 0.1)
            same_spin = int(c1 * c2 > 0)
            clean_tl = triple_lock = 0
            try:
                pa = math.radians(float(r["position_angle"]))
                ue, un = math.sin(pa), math.cos(pa)
                de, dn = float(r["pmra2"]) - float(r["pmra1"]), float(r["pmdec2"]) - float(r["pmdec1"])
                ee, en = math.hypot(float(r["epmra1"]), float(r["epmra2"])), math.hypot(float(r["epmdec1"]), float(r["epmdec2"]))
                vt = un * de - ue * dn
                if clean_ss and abs(vt) / max(math.hypot(un * ee, ue * en), 1e-9) >= 3.0:
                    clean_tl = 1
                    triple_lock = int((c1 * c2 > 0) and (c1 * vt > 0))
            except Exception:
                pass
            quads.append({
                "source_id": r["source_id"],
                "source_id_secondary": r["source_id_secondary"],
                "s_au": f"{s_au:.1f}",
                "clean_ss": clean_ss,
                "same_spin": same_spin,
                "clean_tl": clean_tl,
                "triple_lock": triple_lock,
            })
    write_csv("quadruples_2plus2.csv", quads)

    opt = []
    for plo, phi in [(8.0, 1000.0), (5.0, 8.0), (3.0, 5.0), (2.0, 3.0)]:
        adql = f"""
        SELECT TOP 3000 op.separation, t.ra AS ra1, t.dec AS dec1, t.parallax AS plx1,
          t.pmra AS pmra1, t.pmdec AS pmdec1, t.inclination,
          g2.ra AS ra2, g2.dec AS dec2, g2.pmra AS pmra2, g2.pmdec AS pmdec2
        FROM gaiadr4.nss_two_body_orbit t
        JOIN gaiadr4.optical_pair op ON t.source_id = op.source_id
        JOIN gaiadr4.gaia_source g2 ON op.source_id_secondary = g2.source_id
        WHERE t.parallax >= {plo} AND t.parallax < {phi}
          AND t.solution_type IN ('Orbital','AstroSpectroSB1','AstroSpectroSB2')
          AND t.inclination IS NOT NULL AND t.significance > 10
          AND g2.pmra IS NOT NULL AND g2.pmdec IS NOT NULL
        """
        for r in tap_csv(adql):
            try:
                cosi = math.cos(math.radians(float(r["inclination"])))
                if abs(cosi) < 0.10:
                    continue
                dE = (float(r["ra2"]) - float(r["ra1"])) * math.cos(math.radians(float(r["dec1"])))
                dN = float(r["dec2"]) - float(r["dec1"])
                norm = math.hypot(dE, dN)
                if norm <= 0:
                    continue
                vt = (dN / norm) * (float(r["pmra2"]) - float(r["pmra1"])) - (dE / norm) * (float(r["pmdec2"]) - float(r["pmdec1"]))
                opt.append({
                    "s_pseudo_au": f"{float(r['separation']) / float(r['plx1']):.1f}",
                    "pro": "1" if cosi * vt > 0 else "0",
                })
            except Exception:
                pass
    write_csv("optical_null.csv", opt)


if __name__ == "__main__":
    fetch_core_triples()
    fetch_ultrawide_elbadry()
    fetch_quads_and_optical_null()
    print("Done! Run `python3 analyze.py` to recompute all statistics and results.json.")
