"""Known-object check for the six KBonus habitable-zone signals, with positive controls.

Per host: NASA Exoplanet Archive (ps, cumulative KOI, DR25 supplemental KOI, Q1-Q12/Q1-Q16/DR24/DR25 TCE, toi; each
table downloaded once, through TAP or the legacy API when TAP fails) within 30 arcsec (KOIs and TOIs within 120 arcsec)
and by KIC for the host and the Kepler target whose pixels carry it; the Kepler stellar table (whether the host was a
Kepler target); ExoFOP TOI and CTOI lists within 120 arcsec; the Kepler Eclipsing Binary Catalog (Kirk+ 2016) within
120 arcsec and by KIC; SIMBAD, VSX and ZTF periodic variables (Chen+ 2020) within 30 arcsec; Gaia DR3 variability,
non-single-star orbits and neighbours within 10 arcsec (VizieR I/355, I/357, I/358); TIC 8.2 counterpart and the TESS
sectors that cover the position (TESScut).

Usage: python3 known_check.py
Needs only the standard library. Writes known_check.json next to this file. A table that neither NASA service returns is
recorded as "table unavailable", never as an empty match.
"""
import csv
import datetime as dt
import io
import json
import math
import pathlib
import sys
import time
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
UA = {"User-Agent": "kbonus-known-check/1.0"}
NEAR, WIDE = 30.0, 120.0
NASA = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?"
TAP_UP = [True]
LEGACY = "https://exoplanetarchive.ipac.caltech.edu/cgi-bin/nstedAPI/nph-nstedAPI?"
SIMBAD = "https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?"
VIZIER = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?"
TCE = ("q1_q12_tce", "q1_q16_tce", "q1_q17_dr24_tce", "q1_q17_dr25_tce")


def get(url, data=None, timeout=180, tries=8):
    for attempt in range(tries):
        try:
            t = time.time()
            req = urllib.request.Request(url, data=data, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                text = r.read().decode("utf-8", "replace")
            print(f"  {time.time() - t:5.1f}s {url[:110]}", file=sys.stderr)
            return text
        except (TimeoutError, OSError) as e:
            print(f"  retry {attempt + 1}: {e} {url[:110]}", file=sys.stderr)
            time.sleep(10 * (attempt + 1))
    raise RuntimeError(url)


def csv_rows(text):
    return list(csv.DictReader(io.StringIO(text)))


def nasa(table, cols, where=None):
    adql = f"select {cols} from {table}" + (f" where {where}" if where else "")
    try:
        if not TAP_UP[0]:
            raise RuntimeError("TAP down")
        return csv_rows(get(NASA + urllib.parse.urlencode({"query": adql, "format": "csv"}), tries=3))
    except RuntimeError:
        TAP_UP[0] = False
        q = {"table": table, "select": cols, "format": "csv"} | ({"where": where} if where else {})
        try:
            text = get(LEGACY + urllib.parse.urlencode(q), tries=3)
        except RuntimeError:
            return None
        if text.lstrip().startswith(("error", "<", "ERROR")):
            return None
        return [r for r in csv_rows(text) if not list(r.values())[0].strip().startswith("20")]


def tap(base, adql):
    return csv_rows(get(base + urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql})))


def vizier(source, ra, de, radius, cols):
    q = {"-source": source, "-c": f"{ra} {de:+}", "-c.rs": radius, "-out": ",".join(cols) + ",_r", "-out.max": 200,
         "-sort": "_r"}
    lines = [l for l in get(VIZIER + urllib.parse.urlencode(q)).splitlines() if l and not l.startswith("#")]
    if len(lines) < 3:
        return []
    head = [h.strip() for h in lines[0].split("\t")]
    return [dict(zip(head, [v.strip() for v in l.split("\t")])) for l in lines[3:]]


def sep(ra1, de1, ra2, de2):
    r = math.radians
    c = math.sin(r(de1)) * math.sin(r(de2)) + math.cos(r(de1)) * math.cos(r(de2)) * math.cos(r(ra1 - ra2))
    return math.degrees(math.acos(max(-1.0, min(1.0, c)))) * 3600


FIELD = "((ra between 279 and 302 and dec between 36 and 53) or (ra between 96.9 and 97.3 and dec between -65.7 and -65.5))"


def nasa_tables():
    t = {"ps": nasa("ps", "pl_name,ra,dec", FIELD),
         "cumulative": nasa("cumulative", "kepoi_name,kepid,koi_disposition,koi_period,ra,dec"),
         "q1_q17_dr25_sup_koi": nasa("q1_q17_dr25_sup_koi", "kepoi_name,kepid,ra,dec"),
         "toi": nasa("toi", "toi,ra,dec", FIELD)}
    for name in TCE:
        t[name] = nasa(name, "kepid,tce_plnt_num,tce_period,ra,dec")
    return t


def near(rows, ra, de, radius):
    if rows is None:
        return None
    out = []
    for r in rows:
        if r.get("ra") and r.get("dec"):
            d = sep(ra, de, float(r["ra"]), float(r["dec"]))
            if d < radius:
                out.append(r | {"sep_arcsec": round(d, 1)})
    return sorted(out, key=lambda r: r["sep_arcsec"])


def fmt(rows, f):
    return "table unavailable" if rows is None else [f(r) for r in rows]


def radec(ra, dec):
    if ":" not in str(ra):
        return float(ra), float(dec)
    a = [float(x) for x in ra.split(":")]
    d = [float(x) for x in dec.replace("+", "").replace("-", "").split(":")]
    sign = -1 if dec.strip().startswith("-") else 1
    return 15 * (a[0] + a[1] / 60 + a[2] / 3600), sign * (d[0] + d[1] / 60 + d[2] / 3600)


def tess(ra, de):
    tic = vizier("IV/39/tic82", ra, de, 3, ["TIC", "Tmag", "GAIA", "KIC"])
    sectors = json.loads(get("https://mast.stsci.edu/tesscut/api/v0.1/sector?" + urllib.parse.urlencode(
        {"ra": ra, "dec": de, "radius": "0.01d"})))["results"]
    return {"tic": [f'TIC {t["TIC"]} (Tmag {t["Tmag"]}, {t["_r"]}")' for t in tic],
            "tesscut_sectors": sorted(int(s["sector"]) for s in sectors)}


def gaia(ra, de, gaia_id):
    rows = vizier("I/355/gaiadr3", ra, de, 10, ["Source", "Gmag", "Plx", "RUWE", "VarFlag", "NSS"])
    host = [r for r in rows if r["Source"] == str(gaia_id)]
    if not host:
        return {"found": False}
    g = host[0]
    out = {k: g[k] for k in ("Gmag", "Plx", "RUWE", "VarFlag", "NSS")}
    out["vari_class"] = [r["Class"] for r in vizier("I/358/vclassre", ra, de, 2, ["Source", "Class"]) if r["Source"] == str(gaia_id)]
    out["nss_orbit"] = [f'{r["NSSmodel"]} P={r["Per"]}' for r in vizier("I/357/tboasb1c", ra, de, 2, ["Source", "NSSmodel", "Per"])
                        if r["Source"] == str(gaia_id)]
    out["neighbours_10as"] = [f'{float(r["_r"]):.2f}" dG={float(r["Gmag"]) - float(g["Gmag"]):+.2f}'
                              for r in rows if r["Source"] != str(gaia_id) and r["Gmag"]]
    return out


def check(label, ra, de, kic, tpf_kic, gaia_id, exofop, t, targets):
    h = {"id": label, "ra_deg": ra, "dec_deg": de, "kic": kic, "tpf_kic": tpf_kic}
    ps = near(t["ps"], ra, de, NEAR)
    h["nasa_ps_30as"] = "table unavailable" if ps is None else sorted({r["pl_name"] for r in ps})
    h["koi_cumulative_120as"] = fmt(near(t["cumulative"], ra, de, WIDE),
                                    lambda r: f'{r["kepoi_name"]} {r["koi_disposition"]} P={float(r["koi_period"]):.4f} ({r["sep_arcsec"]}")')
    h["koi_dr25_sup_30as"] = fmt(near(t["q1_q17_dr25_sup_koi"], ra, de, NEAR), lambda r: r["kepoi_name"])
    h["tce_30as"] = {n: fmt(near(t[n], ra, de, NEAR), lambda r: f'KIC {r["kepid"]}.{r["tce_plnt_num"]} P={float(r["tce_period"]):.4f} ({r["sep_arcsec"]}")')
                     for n in TCE}
    kebc = vizier("J/AJ/151/68/catalog", ra, de, WIDE, ["KIC", "Per"])
    h["by_kic"] = {}
    for k in [k for k in (kic, tpf_kic) if k]:
        h["by_kic"][str(k)] = {
            "koi": fmt([r for r in t["cumulative"] if r["kepid"] == str(k)] if t["cumulative"] is not None else None,
                       lambda r: f'{r["kepoi_name"]} {r["koi_disposition"]} P={float(r["koi_period"]):.4f}'),
            "tce": {n: fmt([r for r in t[n] if r["kepid"] == str(k)] if t[n] is not None else None,
                           lambda r: f'{r["tce_plnt_num"]} P={float(r["tce_period"]):.4f}') for n in TCE},
            "kepler_target": str(k) in targets,
            "kebc": [f'KIC {r["KIC"]} P={r["Per"]}' for r in kebc if int(r["KIC"]) == k]}
    h["nasa_toi_120as"] = fmt(near(t["toi"], ra, de, WIDE), lambda r: f'TOI {r["toi"]} ({r["sep_arcsec"]}")')
    h["exofop_toi_120as"] = [f'TOI {r["TOI"]}' for r in exofop["toi"] if r.get("RA") and sep(ra, de, *radec(r["RA"], r["Dec"])) < WIDE]
    h["exofop_ctoi_120as"] = [f'CTOI {r["CTOI"]}' for r in exofop["ctoi"] if r.get("RA") and sep(ra, de, float(r["RA"]), float(r["Dec"])) < WIDE]
    h["kebc_120as"] = [f'KIC {r["KIC"]} P={r["Per"]} ({float(r["_r"]):.1f}")' for r in kebc]
    cone = f"CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},{NEAR / 3600}))=1"
    sim = tap(SIMBAD, f"SELECT main_id, otype, DISTANCE(POINT('ICRS',ra,dec),POINT('ICRS',{ra},{de}))*3600 AS d FROM basic WHERE {cone} ORDER BY d")
    h["simbad_30as"] = [f'{r["main_id"]} ({r["otype"]}, {float(r["d"]):.1f}")' for r in sim]
    h["vsx_30as"] = [f'{r["Name"]} {r["Type"]} P={r["Period"]} ({r["_r"]}")' for r in vizier("B/vsx/vsx", ra, de, NEAR, ["Name", "Type", "Period"])]
    h["ztf_periodic_30as"] = [f'{r["ID"]} {r["Type"]} P={r["Per"]} ({r["_r"]}")' for r in vizier("J/ApJS/249/18/table2", ra, de, NEAR, ["ID", "Type", "Per"])]
    if gaia_id:
        h["gaia_dr3"] = gaia(ra, de, gaia_id)
    h["tess"] = tess(ra, de)
    return h


def main():
    rows = list(csv.DictReader(open(HERE / "catalog.csv")))
    exofop = {"toi": csv_rows(get("https://exofop.ipac.caltech.edu/tess/download_toi.php?sort=toi&output=csv")),
              "ctoi": csv_rows(get("https://exofop.ipac.caltech.edu/tess/download_ctoi.php?sort=ctoi&output=csv"))}
    t = nasa_tables()
    kics = sorted({int(r[c]) for r in rows for c in ("kic", "origin_tpf_kic") if int(r[c]) > 0} | {11904151, 10417986})
    targets = {r["kepid"] for r in nasa("keplerstellar", "distinct kepid", f"kepid in ({','.join(map(str, kics))})") or []}
    out = {"date_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "near_arcsec": NEAR, "wide_arcsec": WIDE,
           "exofop_rows": {k: len(v) for k, v in exofop.items()}, "nasa_rows": {k: (len(v) if v is not None else "unavailable") for k, v in t.items()}, "hosts": [], "positive_controls": []}
    for r in rows:
        out["hosts"].append(check(r["boi"], float(r["ra_deg"]), float(r["dec_deg"]), int(r["kic"]), int(r["origin_tpf_kic"]),
                                  r["gaia_dr3"], exofop, t, targets))
    controls = (("Kepler-10", 285.679422, 50.241306, 11904151, 0, "2132155017099178624"),
                ("TOI-700", 97.096787, -65.579336, 0, 0, None),
                ("KIC 10417986 (KEBC)", 296.74875, 47.54381, 10417986, 0, None))
    for c in controls:
        out["positive_controls"].append(check(*c, exofop, t, targets))
    json.dump(out, open(HERE / "known_check.json", "w"), indent=1)
    for h in out["hosts"] + out["positive_controls"]:
        print(json.dumps(h))


if __name__ == "__main__":
    main()
