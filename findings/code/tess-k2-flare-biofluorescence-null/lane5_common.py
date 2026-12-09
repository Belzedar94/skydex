"""Shared I/O, ephemerides and detrending helpers for Lane 5 (time-domain)."""
from __future__ import annotations

import json
import urllib.parse
import urllib.request
from dataclasses import dataclass, asdict
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lane5_timedomain"
RESULTS = ROOT / "results"
REPORTS = ROOT / "reports"
FIGS = ROOT / "figures"

AU_KM = 1.495978707e8
REARTH_KM = 6371.0
C_KMS = 299792.458

# Quality bits treated as bad (TESS/Kepler "default" style; keeps ImpulsiveOutlier 512
# and cosmic-ray bits so that genuine flare peaks are NOT discarded).
BAD_BITS_TESS = 1 | 2 | 4 | 8 | 16 | 32 | 128 | 16384 | 32768
BAD_BITS_KEPLER = 1 | 2 | 4 | 8 | 32 | 128 | 2048 | 32768 | 65536
# K2: additionally thruster firings (bits 20, 21 -> 524288 | 1048576)
BAD_BITS_K2 = BAD_BITS_KEPLER | 524288 | 1048576


@dataclass
class LC:
    target: str
    mission: str
    sector: int
    cadence_s: float
    t: np.ndarray  # BJD_TDB
    f: np.ndarray  # normalised PDCSAP
    e: np.ndarray
    path: str


def load_lc(path: Path, target: str, flux_col: str = "PDCSAP_FLUX") -> LC | None:
    with fits.open(path, memmap=False) as h:
        hdr0 = h[0].header
        d = h[1].data
        hdr1 = h[1].header
        tel = hdr0.get("TELESCOP", "")
        mission = hdr0.get("MISSION", tel)
        t = np.array(d["TIME"], float)
        f = np.array(d[flux_col], float)
        e = np.array(d[flux_col + "_ERR"], float)
        q = np.array(d["QUALITY"] if "QUALITY" in d.columns.names else d["SAP_QUALITY"], int)
        bjdref = hdr1.get("BJDREFI", 0) + hdr1.get("BJDREFF", 0.0)
        if "TESS" in str(tel):
            bad = BAD_BITS_TESS
            sector = int(hdr0.get("SECTOR", -1))
            mission = "TESS"
        elif str(mission).upper().startswith("K2"):
            bad = BAD_BITS_K2
            sector = int(hdr0.get("CAMPAIGN", -1))
            mission = "K2"
        else:
            bad = BAD_BITS_KEPLER
            sector = int(hdr0.get("QUARTER", -1))
            mission = "Kepler"
        cad = float(hdr1.get("TIMEDEL", np.nan)) * 86400.0
    m = np.isfinite(t) & np.isfinite(f) & np.isfinite(e) & ((q & bad) == 0)
    if m.sum() < 100:
        return None
    t, f, e = t[m] + bjdref, f[m], e[m]
    med = np.nanmedian(f)
    return LC(target, mission, sector, round(cad, 1), t, f / med, e / med, str(path))


def load_target(target: str, kind: str | None = None, flux_col: str = "PDCSAP_FLUX") -> list[LC]:
    """kind: '120' (TESS 2-min), '20' (TESS 20-s), 'kepler_lc', 'k2_sc', 'k2_lc'."""
    out = []
    for p in sorted((DATA / target).glob("*.fits")):
        n = p.name
        if kind == "120" and not n.endswith("-s_lc.fits"):
            continue
        if kind == "20" and not n.endswith("fast-lc.fits"):
            continue
        if kind == "kepler_lc" and not n.endswith("_llc.fits"):
            continue
        if kind == "k2_sc" and not n.endswith("_slc.fits"):
            continue
        lc = load_lc(p, target, flux_col)
        if lc is not None:
            out.append(lc)
    out.sort(key=lambda x: x.t[0])
    return out


def split_segments(t: np.ndarray, gap_days: float) -> list[slice]:
    br = np.where(np.diff(t) > gap_days)[0] + 1
    edges = np.concatenate([[0], br, [len(t)]])
    return [slice(a, b) for a, b in zip(edges[:-1], edges[1:]) if b - a > 0]


def robust_std(x: np.ndarray) -> float:
    x = x[np.isfinite(x)]
    return 1.4826 * np.median(np.abs(x - np.median(x))) if len(x) else np.nan


def running_median_detrend(t, f, window_days, cadence_s, n_iter=3, clip_hi=3.0, clip_lo=6.0):
    """Iterative sigma-clipped running median. Returns trend and mask of points used."""
    w = max(5, int(round(window_days * 86400.0 / cadence_s)))
    if w % 2 == 0:
        w += 1
    good = np.ones(len(f), bool)
    trend = np.full(len(f), np.median(f))
    for _ in range(n_iter):
        if good.sum() < 10:
            break
        idx = np.arange(len(f))
        ff = np.interp(idx, idx[good], f[good])
        ww = min(w, (len(f) // 2) * 2 - 1) if len(f) > 5 else 3
        trend = median_filter(ff, size=max(ww, 3), mode="reflect")
        r = f - trend
        s = robust_std(r[good])
        newgood = (r < clip_hi * s) & (r > -clip_lo * s)
        # dilate exclusions by a few cadences on each side (flare wings)
        bad = ~newgood
        if bad.any():
            k = 3
            badd = np.convolve(bad.astype(int), np.ones(2 * k + 1, int), mode="same") > 0
            newgood = ~badd
        if np.array_equal(newgood, good):
            break
        good = newgood
    return trend, good


# ---------------------------------------------------------------- ephemerides
TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"


def tap(query: str) -> list[dict]:
    url = TAP + "?" + urllib.parse.urlencode({"query": query, "format": "json"})
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.loads(r.read().decode())


# Hosts and planets used. For RV-only planets the archive gives a reference epoch in
# pl_orbtper (circular fits => conjunction/periastron degenerate); we adopt it as the
# inferior-conjunction epoch and FLAG it as an RV-only phase reference.
RV_EPOCH_ROWS = {
    # planet: (refname substring, field)
    "Proxima Cen b": ("Mascare", "pl_orbtper"),
    "Proxima Cen d": ("Mascare", "pl_orbtper"),
    "Wolf 1069 b": ("Kossakowski", "pl_orbtper"),
    "Teegarden's Star b": ("Zechmeister", "pl_orbtper"),
    "Teegarden's Star c": ("Zechmeister", "pl_orbtper"),
    "GJ 1061 c": ("Dreizler et al. 2020", "pl_orbtper"),
    "GJ 1061 d": ("Dreizler et al. 2020", "pl_orbtper"),
}

HOST_PLANETS = {
    "Proxima": ["Proxima Cen b", "Proxima Cen d"],
    "TRAPPIST-1": [f"TRAPPIST-1 {x}" for x in "bcdefgh"],
    "TRAPPIST-1_K2": [f"TRAPPIST-1 {x}" for x in "bcdefgh"],
    "LP890-9": ["LP 890-9 b", "LP 890-9 c"],
    "L98-59": [f"L 98-59 {x}" for x in "bcdef"],
    "TOI-700": [f"TOI-700 {x}" for x in "bcde"],
    "LHS1140": ["LHS 1140 b", "LHS 1140 c"],
    "Wolf1069": ["Wolf 1069 b"],
    "GJ12": ["Gliese 12 b"],
    "Teegarden": ["Teegarden's Star b", "Teegarden's Star c", "Teegarden's Star d"],
    "GJ1061": ["GJ 1061 b", "GJ 1061 c", "GJ 1061 d"],
    "Ross128": ["Ross 128 b"],
    "HAT-P-7": ["HAT-P-7 b"],
    "KELT-9": ["KELT-9 b"],
    "Kepler-62": [f"Kepler-62 {x}" for x in "bcdef"],
    "Kepler-186": [f"Kepler-186 {x}" for x in "bcdef"],
    "Kepler-442": ["Kepler-442 b"],
}

# Designated habitable-zone (or HZ-edge) planet per system for the stacked test
HZ_PLANETS = {
    "Proxima": "Proxima Cen b",
    "TRAPPIST-1": "TRAPPIST-1 e",
    "TRAPPIST-1_K2": "TRAPPIST-1 e",
    "LP890-9": "LP 890-9 c",
    "L98-59": "L 98-59 d",
    "TOI-700": "TOI-700 d",
    "LHS1140": "LHS 1140 b",
    "Wolf1069": "Wolf 1069 b",
    "GJ12": "Gliese 12 b",
    "Teegarden": "Teegarden's Star b",
    "GJ1061": "GJ 1061 d",
    "Ross128": "Ross 128 b",
}


def get_ephemerides(cache: Path | None = None, refresh: bool = False) -> dict:
    cache = cache or (DATA / "ephemerides.json")
    if cache.exists() and not refresh:
        return json.loads(cache.read_text())
    names = sorted({p for v in HOST_PLANETS.values() for p in v})
    q = (
        "select pl_name,hostname,pl_orbper,pl_orbpererr1,pl_tranmid,pl_tranmiderr1,pl_orbsmax,"
        "pl_rade,pl_orbincl,pl_orbeccen,pl_trandur,st_rad,st_teff,sy_dist,tic_id "
        "from pscomppars where pl_name in (" + ",".join("'" + n.replace("'", "''") + "'" for n in names) + ")"
    )
    comp = {r["pl_name"]: r for r in tap(q)}
    q2 = (
        "select pl_name,pl_refname,pl_orbper,pl_orbpererr1,pl_orbtper,pl_orbtpererr1,pl_tranmid,pl_tranmiderr1 "
        "from ps where pl_name in (" + ",".join("'" + n.replace("'", "''") + "'" for n in RV_EPOCH_ROWS) + ")"
    )
    psrows = tap(q2)
    eph = {}
    for n in names:
        if n not in comp:
            eph[n] = {"pl_name": n, "missing": True}
            continue
        r = comp[n]
        e = {
            "pl_name": n,
            "P": r["pl_orbper"],
            "P_err": r["pl_orbpererr1"],
            "T0": r["pl_tranmid"],
            "T0_err": r["pl_tranmiderr1"],
            "a_AU": r["pl_orbsmax"],
            "Rp_Re": r["pl_rade"],
            "incl": r["pl_orbincl"],
            "ecc": r["pl_orbeccen"],
            "T14_h": r["pl_trandur"],
            "Rs": r["st_rad"],
            "transiting": r["pl_tranmid"] is not None and (r["pl_orbincl"] or 0) > 85,
            "epoch_source": "pscomppars pl_tranmid" if r["pl_tranmid"] is not None else None,
            "rv_phase_reference": False,
        }
        if n in RV_EPOCH_ROWS:
            sub, field = RV_EPOCH_ROWS[n]
            for pr in psrows:
                if pr["pl_name"] == n and sub in (pr["pl_refname"] or "") and pr[field] is not None:
                    e["T0"] = pr[field]
                    e["T0_err"] = pr[field + "err1"]
                    e["epoch_source"] = f"ps {field} ({sub})"
                    e["rv_phase_reference"] = True
                    break
        eph[n] = e
    cache.write_text(json.dumps(eph, indent=1))
    return eph


def phase_sigma(e: dict, t_mid: float) -> float:
    if e.get("T0") is None or e.get("P") is None:
        return np.inf
    n = abs(t_mid - e["T0"]) / e["P"]
    s = np.hypot(e.get("T0_err") or 0.0, n * (e.get("P_err") or 0.0))
    return float(s / e["P"])


def lambert_phase_function(phi: np.ndarray, incl_deg: float | None) -> np.ndarray:
    """phi=0 inferior conjunction (transit, 'new'), phi=0.5 superior conjunction ('full')."""
    si = np.sin(np.radians(incl_deg if incl_deg else 90.0))
    cosa = np.clip(-si * np.cos(2 * np.pi * phi), -1, 1)
    a = np.arccos(cosa)
    return (np.sin(a) + (np.pi - a) * np.cos(a)) / np.pi


def echo_delay_s(phi, a_AU, incl_deg):
    si = np.sin(np.radians(incl_deg if incl_deg else 90.0))
    return a_AU * AU_KM / C_KMS * (1 - si * np.cos(2 * np.pi * phi))


def geom_factor(e: dict) -> float:
    """(Rp/a)^2: planet/star contrast per unit geometric albedo at full phase."""
    if not e.get("Rp_Re") or not e.get("a_AU"):
        return np.nan
    return float((e["Rp_Re"] * REARTH_KM / (e["a_AU"] * AU_KM)) ** 2)


def jsonable(o):
    if isinstance(o, dict):
        return {str(k): jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [jsonable(v) for v in o]
    if isinstance(o, (np.floating,)):
        v = float(o)
        return None if not np.isfinite(v) else v
    if isinstance(o, float):
        return None if not np.isfinite(o) else o
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    if isinstance(o, np.ndarray):
        return jsonable(o.tolist())
    return o
