#!/usr/bin/env python3
"""Re-derive the key numbers for HD 241325 = Gaia DR4 180549365585406848 from public data.

Usage (run with an isolated interpreter; downloads are untrusted data):

    python -I reproduce.py --cache /path/outside/git [--out DIR] [--no-figures] [--no-sed] [--blind]

Everything is fetched anonymously:
  * Gaia TAP  https://gea.esac.esa.int/tap-server/tap/sync  (gaiadr4.* and gaiadr3.gaia_source)
  * Gaia data server  https://gea.esac.esa.int/data-server/data  (EPOCH_ASTROMETRY,
    EPOCH_PARAMETERS_RVS_SINGLE, EPOCH_PHOTOMETRY), retried because it often returns empty replies
  * for the SED and UV predictions only: Castelli-Kurucz (CK04) model spectra from STScI and
    filter curves (Swift/UVOT effective areas, Gaia, 2MASS, Tycho) from the SVO Filter Profile Service.

The epoch-astrometry fitter is the sprint's blind-rebuild code (../rebuild/code/eafit.py), imported
by explicit path. Outputs: key-numbers.json (all derived numbers), epoch-rvs.csv, and, unless
--no-figures, fig-orbit.png, fig-mass-vs-m1.png, fig-sed.png in --out (default: this folder).
"""
import argparse
import csv
import io
import json
import math
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

import numpy as np

SID = 180549365585406848
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
DATASERVER = "https://gea.esac.esa.int/data-server/data"
CK04 = "https://archive.stsci.edu/hlsps/reference-atlases/cdbs/grid/ck04models/ckp00/ckp00_{t}.fits"
SVO = "https://svo2.cab.inta-csic.es/theory/fps/fps.php?ID={fid}"
HERE = Path(__file__).resolve().parent
REBUILD_CODE = HERE.parent / "rebuild" / "code"

AU_PER_YR_KMS = 4.740470446  # 1 AU/yr in km/s
DAY_J2017p5_FROM_2010 = 2739.375  # J2017.5 (JD 2457936.875) minus J2010.0 (JD 2455197.5); was 2738.5 before 9 Dec 2026 (see sprint/README.md)
RSUN_PC = 2.25461e-8  # solar radius in pc
LSUN = 3.828e33
SIGMA_SB = 5.670374e-5
RSUN_CM = 6.957e10
PC_CM = 3.0857e18
HC = 6.62607e-27 * 2.99792458e18  # erg * Angstrom

# Approximate rules used by the sprint
M1_NAMED = {
    "FLAME RVS (ap_rvs.mass_flame_spec)": (1.499, 1.443, 1.618),
    "FLAME XP (ap_xp.mass_flame)": (2.047, 2.000, 2.269),
    "GSP-Phot (ap_xp.mass_gspphot)": (2.343, 2.226, 2.593),
    "nss_masses IsocLum (m1)": (3.287, 2.963, 3.612),
}


# ----------------------------------------------------------------------------- download helpers
def http(url, data=None, tries=20, pause=10, timeout=150, check=None):
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "research-script"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                body = r.read()
            if body and (check is None or check(body)):
                return body
            last = "empty or invalid body"
        except Exception as exc:  # noqa: BLE001 - network errors are retried
            last = repr(exc)
        time.sleep(pause)
    raise RuntimeError(f"giving up on {url}: {last}")


def tap(query, cache, name):
    path = cache / f"{name}.csv"
    if not path.exists():
        data = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
                                       "QUERY": query}).encode()
        path.write_bytes(http(TAP, data=data, tries=6))
    rows = list(csv.DictReader(io.StringIO(path.read_text())))
    return rows


def epoch_product(rtype, cache):
    path = cache / f"{rtype}_{SID}.zip"
    if not path.exists():
        data = urllib.parse.urlencode({"RETRIEVAL_TYPE": rtype, "ID": str(SID), "RELEASE": "Gaia DR4",
                                       "DATA_STRUCTURE": "DATAMODEL_GAIA", "FORMAT": "csv",
                                       "USE_ZIP_ALWAYS": "true", "VALID_DATA": "false"}).encode()

        def ok(b):
            try:
                return zipfile.ZipFile(io.BytesIO(b)).testzip() is None
            except zipfile.BadZipFile:
                return False
        path.write_bytes(http(DATASERVER, data=data, tries=25, pause=12, check=ok))
    return path


def zip_csv_rows(path):
    with zipfile.ZipFile(path) as z:
        name = [n for n in z.namelist() if n.lower().endswith(".csv")][0]
        return list(csv.DictReader(io.StringIO(z.read(name).decode())))


def f(row, key):
    v = row.get(key, "")
    return float(v) if v not in ("", None, "null") else float("nan")


# ----------------------------------------------------------------------------- orbit helpers
def kepler_E(M, e):
    E = np.array(M, dtype=float, copy=True)
    for _ in range(60):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return E


def rv_model(t_rel, P, e, omega_deg, Tp, K, gamma):
    M = np.mod(2 * np.pi * (t_rel - Tp) / P, 2 * np.pi)
    E = kepler_E(M, e)
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    w = np.radians(omega_deg)
    return gamma + K * (np.cos(nu + w) + e * np.cos(w))


def thiele_innes(a0, inc, omega, Omega):
    i, w, O = np.radians([inc, omega, Omega])
    A = a0 * (np.cos(w) * np.cos(O) - np.sin(w) * np.sin(O) * np.cos(i))
    B = a0 * (np.cos(w) * np.sin(O) + np.sin(w) * np.cos(O) * np.cos(i))
    F = -a0 * (np.sin(w) * np.cos(O) + np.cos(w) * np.sin(O) * np.cos(i))
    G = -a0 * (np.sin(w) * np.sin(O) - np.cos(w) * np.cos(O) * np.cos(i))
    return A, B, F, G


def solve_m2(fm, m1):
    """Solve M2^3 = fm (M1+M2)^2 for M2 (vectorised Newton)."""
    fm, m1 = np.broadcast_arrays(np.asarray(fm, float), np.asarray(m1, float))
    m2 = np.maximum(fm, 0.0) + m1 + 1.0
    for _ in range(80):
        g = m2 ** 3 - fm * (m1 + m2) ** 2
        dg = 3 * m2 ** 2 - 2 * fm * (m1 + m2)
        m2 = np.maximum(m2 - g / dg, 1e-6)
    return m2


def pct(x, q):
    return float(np.nanpercentile(x, q))


def summ(x):
    return {"median": pct(x, 50), "p16": pct(x, 16), "p84": pct(x, 84),
            "p0.135": pct(x, 0.135), "p99.865": pct(x, 99.865)}


# ----------------------------------------------------------------------------- main-sequence relations
def ms_star(m):
    """Approximate middle-aged main-sequence star of mass m (Msun): L (Lsun), Teff (K), R (Rsun).
    L: Eker et al. 2018 mass-luminosity relation (detached eclipsing binaries).
    Teff: Eker et al. 2015 mass-Teff relation for M >= 1.5; log-linear to the Sun below that.
    Good to roughly 0.1 dex in L; treat companion fluxes as ~30% estimates."""
    lm = math.log10(m)
    if m <= 1.05:
        lL = 4.841 * lm - 0.026
    elif m <= 2.4:
        lL = 4.328 * lm - 0.002
    else:
        lL = 3.962 * lm + 0.120
    if m >= 1.5:
        lT = -0.170 * lm ** 2 + 0.888 * lm + 3.671
    else:
        lT15 = -0.170 * math.log10(1.5) ** 2 + 0.888 * math.log10(1.5) + 3.671
        lT = 3.7613 + (lT15 - 3.7613) * lm / math.log10(1.5)
    T = 10 ** lT
    L = 10 ** lL
    R = math.sqrt(L) / (T / 5772.0) ** 2
    return L, T, R


# ----------------------------------------------------------------------------- extinction (CCM 1989)
def ccm89(wave_A, Av, Rv=3.1):
    x = 1e4 / np.asarray(wave_A, float)
    a = np.zeros_like(x)
    b = np.zeros_like(x)
    ir = (x >= 0.3) & (x < 1.1)
    a[ir] = 0.574 * x[ir] ** 1.61
    b[ir] = -0.527 * x[ir] ** 1.61
    op = (x >= 1.1) & (x < 3.3)
    y = x[op] - 1.82
    a[op] = 1 + 0.17699 * y - 0.50447 * y ** 2 - 0.02427 * y ** 3 + 0.72085 * y ** 4 + 0.01979 * y ** 5 - 0.77530 * y ** 6 + 0.32999 * y ** 7
    b[op] = 1.41338 * y + 2.28305 * y ** 2 + 1.07233 * y ** 3 - 5.38434 * y ** 4 - 0.62251 * y ** 5 + 5.30260 * y ** 6 - 2.09002 * y ** 7
    uv = (x >= 3.3) & (x <= 8.0)
    xu = x[uv]
    fa = np.where(xu >= 5.9, -0.04473 * (xu - 5.9) ** 2 - 0.009779 * (xu - 5.9) ** 3, 0.0)
    fb = np.where(xu >= 5.9, 0.2130 * (xu - 5.9) ** 2 + 0.1207 * (xu - 5.9) ** 3, 0.0)
    a[uv] = 1.752 - 0.316 * xu - 0.104 / ((xu - 4.67) ** 2 + 0.341) + fa
    b[uv] = -3.090 + 1.825 * xu + 1.206 / ((xu - 4.62) ** 2 + 0.263) + fb
    return Av * (a + b / Rv)


# ----------------------------------------------------------------------------- SED machinery
class SED:
    FILTERS = {  # name: (SVO id, observed mag, error, system) -- observed values from VizieR/Gaia, see evidence.md
        "Tycho BT": ("TYCHO/TYCHO.B", 11.347, 0.080),
        "Tycho VT": ("TYCHO/TYCHO.V", 9.476, 0.027),
        "Gaia BP": ("GAIA/GAIA3.Gbp", 9.5017, 0.003),
        "Gaia G": ("GAIA/GAIA3.G", 8.6119, 0.003),
        "Gaia RP": ("GAIA/GAIA3.Grp", 7.6530, 0.004),
        "2MASS J": ("2MASS/2MASS.J", 6.181, 0.023),
        "2MASS H": ("2MASS/2MASS.H", 5.427, 0.040),
        "2MASS Ks": ("2MASS/2MASS.Ks", 5.193, 0.018),
        "WISE W3": ("WISE/WISE.W3", 5.118, 0.015),
    }
    UV = {"UVW2": "Swift/UVOT.UVW2", "UVM2": "Swift/UVOT.UVM2", "UVW1": "Swift/UVOT.UVW1"}
    # Breeveld et al. 2011 AB zero points (mag giving 1 count/s)
    UVOT_ZP_AB = {"UVW2": 19.11, "UVM2": 18.54, "UVW1": 18.95}

    def __init__(self, cache):
        self.cache = cache / "sed"
        self.cache.mkdir(parents=True, exist_ok=True)
        self.temps = list(range(3750, 13001, 250))
        self.models = {}
        from astropy.io import fits  # local import: only needed here
        for t in self.temps:
            p = self.cache / f"ckp00_{t}.fits"
            if not p.exists():
                p.write_bytes(http(CK04.format(t=t), tries=5, pause=5))
            with fits.open(p) as h:
                d = h[1].data
                self.wave = np.array(d["WAVELENGTH"], float)
                self.models[t] = {g: np.array(d[g], float) for g in ("g10", "g15", "g20", "g40", "g45")}
        self.curves = {}
        for name, fid in [(k, v[0]) for k, v in self.FILTERS.items()] + list(self.UV.items()):
            p = self.cache / (fid.replace("/", "_") + ".xml")
            if not p.exists():
                p.write_bytes(http(SVO.format(fid=fid), tries=5, pause=5))
            s = p.read_text()
            arr = np.array(re.findall(r"<TD>([^<]+)</TD>\s*<TD>([^<]+)</TD>", s), float)
            zp = re.search(r'name="ZeroPoint"[^>]*value="([^"]+)"', s)
            piv = re.search(r'name="WavelengthPivot"[^>]*value="([^"]+)"', s)
            self.curves[name] = (arr[:, 0], arr[:, 1], float(zp.group(1)) if zp else np.nan,
                                 float(piv.group(1)) if piv else np.nan)

    def spectrum(self, teff, grav):
        """Surface flux F_lambda (erg/s/cm2/A), linear interpolation in log flux between grid temperatures."""
        ts = np.array(self.temps)
        t0 = ts[ts <= teff].max()
        t1 = ts[ts >= teff].min()
        f0 = self.models[t0][grav]
        f1 = self.models[t1][grav]
        if t0 == t1:
            return f0.copy()
        w = (teff - t0) / (t1 - t0)
        with np.errstate(divide="ignore"):
            lf = (1 - w) * np.log10(np.maximum(f0, 1e-40)) + w * np.log10(np.maximum(f1, 1e-40))
        return 10 ** lf

    def observed(self, teff, grav, R_rsun, d_pc, Av):
        scale = (R_rsun * RSUN_PC / d_pc) ** 2
        return self.spectrum(teff, grav) * scale * 10 ** (-0.4 * ccm89(self.wave, Av))

    def mag(self, flam, band):
        """Vega magnitude from the SVO zero point (Jy) at the pivot wavelength; photon-counting mean flux."""
        lam, T, zp_jy, piv = self.curves[band]
        fl = np.interp(lam, self.wave, flam)
        mean = np.trapezoid(fl * T * lam, lam) / np.trapezoid(T * lam, lam)
        zp_flam = zp_jy * 1e-23 * 2.99792458e18 / piv ** 2
        return -2.5 * np.log10(mean / zp_flam)

    def uvot(self, flam, band):
        """UVOT count rate from the CALDB effective area (cm^2) and the AB magnitude from Breeveld 2011."""
        lam, A, _, _ = self.curves[band]
        fl = np.interp(lam, self.wave, flam)
        rate = np.trapezoid(fl * A * lam / HC, lam)
        return rate, self.UVOT_ZP_AB[band] - 2.5 * np.log10(rate)

    def band_flux(self, flam, band):
        lam, T, zp_jy, piv = self.curves[band]
        fl = np.interp(lam, self.wave, flam)
        return np.trapezoid(fl * T * lam, lam) / np.trapezoid(T * lam, lam), zp_jy * 1e-23 * 2.99792458e18 / piv ** 2

    def fit_two(self, teff, d_pc, comps, grav="g15"):
        """Giant (free R) + fixed main-sequence companions at distance d, common free A_V. Returns best chi2, A_V, R."""
        names = list(self.FILTERS)
        obs = np.array([self.FILTERS[n][1] for n in names])
        err = np.hypot([self.FILTERS[n][2] for n in names], 0.03)
        Rgrid = np.arange(35.0, 70.0, 0.05)
        best = None
        for Av in np.arange(0.3, 2.21, 0.01):
            fg = np.array([self.band_flux(self.observed(teff, grav, 1.0, d_pc, Av), n)[0] for n in names])
            zp = np.array([self.band_flux(self.observed(teff, grav, 1.0, d_pc, Av), n)[1] for n in names])
            fc = np.zeros(len(names))
            for (Tc, Rc) in comps:
                fc += np.array([self.band_flux(self.observed(min(max(Tc, 3750), 13000), "g40", Rc, d_pc, Av), n)[0]
                                for n in names])
            m = -2.5 * np.log10((Rgrid[:, None] ** 2 * fg[None, :] + fc[None, :]) / zp[None, :])
            chi2 = np.sum(((obs[None, :] - m) / err[None, :]) ** 2, axis=1)
            k = int(np.argmin(chi2))
            if best is None or chi2[k] < best[0]:
                best = (float(chi2[k]), float(Av), float(Rgrid[k]), dict(zip(names, map(float, obs - m[k]))))
        return {"chi2": best[0], "Av": best[1], "R_rsun": best[2], "resid_mag": best[3]}

    def fit_giant(self, teff, d_pc, grav="g15"):
        """Fit A_V and R for a giant of fixed Teff to the optical/IR photometry (0.03 mag floor)."""
        names = list(self.FILTERS)
        obs = np.array([self.FILTERS[n][1] for n in names])
        err = np.hypot([self.FILTERS[n][2] for n in names], 0.03)
        best = None
        for Av in np.arange(0.3, 2.21, 0.01):
            m = np.array([self.mag(self.observed(teff, grav, 1.0, d_pc, Av), n) for n in names])
            off = np.sum((obs - m) / err ** 2) / np.sum(1 / err ** 2)  # = -5 log10 R
            chi2 = np.sum(((obs - m - off) / err) ** 2)
            if best is None or chi2 < best[0]:
                best = (chi2, Av, 10 ** (-off / 5), obs - m - off)
        chi2, Av, R, resid = best
        L = 4 * np.pi * (R * RSUN_CM) ** 2 * SIGMA_SB * teff ** 4 / LSUN
        return {"teff": teff, "Av": float(Av), "R_rsun": float(R), "L_lsun": float(L), "chi2": float(chi2),
                "n_bands": len(names), "resid_mag": dict(zip(names, map(float, resid)))}


# ----------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True, help="download cache, keep outside Git")
    ap.add_argument("--out", default=str(HERE))
    ap.add_argument("--no-figures", action="store_true")
    ap.add_argument("--no-sed", action="store_true")
    ap.add_argument("--blind", action="store_true", help="also run the full blind period search (slow)")
    ap.add_argument("--nmc", type=int, default=400000)
    args = ap.parse_args()
    cache = Path(args.cache).resolve()
    cache.mkdir(parents=True, exist_ok=True)
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(20261205)
    K = {"source_id": SID}

    # ---------------------------------------------------------------- 1. catalogue rows
    w = f"WHERE source_id = {SID}"
    gs = tap(f"SELECT * FROM gaiadr4.gaia_source {w}", cache, "gaia_source")[0]
    nss = tap(f"SELECT * FROM gaiadr4.nss_two_body_orbit {w}", cache, "nss_two_body_orbit")
    assert len(nss) == 1, "expected exactly one nss_two_body_orbit row"
    o = nss[0]
    mas = tap(f"SELECT * FROM gaiadr4.nss_masses {w}", cache, "nss_masses")[0]
    apx = tap(f"SELECT * FROM gaiadr4.ap_xp {w}", cache, "ap_xp")[0]
    apr = tap(f"SELECT * FROM gaiadr4.ap_rvs {w}", cache, "ap_rvs")[0]
    asr = tap(f"SELECT * FROM gaiadr4.all_source_rvs {w}", cache, "all_source_rvs")[0]
    spu = tap(f"SELECT * FROM gaiadr4.spurious_signal {w}", cache, "spurious_signal")[0]
    lia = tap(f"SELECT * FROM gaiadr4.rvs_two_body_orbit {w}", cache, "rvs_two_body_orbit")
    mult = tap(f"SELECT source_id FROM gaiadr4.nss_multiple_orbits {w}", cache, "nss_multiple_orbits")
    acc = tap(f"SELECT source_id FROM gaiadr4.nss_acceleration_astro {w}", cache, "nss_acceleration_astro")
    bh = tap(f"SELECT * FROM gaiadr4.bh_two_body_orbit {w}", cache, "bh_two_body_orbit")
    dr3 = tap(f"SELECT source_id, parallax, parallax_error, ruwe, radial_velocity, radial_velocity_error, "
              f"rv_nb_transits FROM gaiadr3.gaia_source {w}", cache, "dr3_gaia_source")
    dr3nss = tap(f"SELECT source_id FROM gaiadr3.nss_two_body_orbit {w}", cache, "dr3_nss_two_body_orbit")
    cone = tap("SELECT source_id, phot_g_mean_mag, DISTANCE(POINT(ra, dec), POINT(77.9225486, 31.6452033))*3600 AS sep "
               "FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra, dec), CIRCLE(77.9225486, 31.6452033, 30./3600)) "
               "ORDER BY sep", cache, "cone30")

    K["identity"] = {
        "designation": gs["designation"], "ra_deg": f(gs, "ra"), "dec_deg": f(gs, "dec"), "ref_epoch": f(gs, "ref_epoch"),
        "l_deg": f(gs, "l"), "b_deg": f(gs, "b"), "G": f(gs, "phot_g_mean_mag"), "BP": f(gs, "phot_bp_mean_mag"),
        "RP": f(gs, "phot_rp_mean_mag"), "bp_rp": f(gs, "bp_rp"), "grvs": f(asr, "grvs_mag"),
        "astrometry_origin": gs["astrometry_origin"], "phot_variable_flag": gs["phot_variable_flag"],
        "ipd_frac_multi_peak": f(gs, "ipd_frac_multi_peak"), "teff_gspphot": f(apx, "teff_gspphot"),
        "logg_gspphot": f(apx, "logg_gspphot"), "mh_gspphot": f(apx, "mh_gspphot"), "ag_gspphot": f(apx, "ag_gspphot"),
        "ebpminrp_gspphot": f(apx, "ebpminrp_gspphot"), "distance_gspphot": f(apx, "distance_gspphot"),
        "teff_gspspec_calib": f(apr, "teff_gspspec_calib"), "logg_gspspec_calib": f(apr, "logg_gspspec_calib"),
        "mh_gspspec_calib": f(apr, "mh_gspspec_calib"), "vbroad": f(asr, "vbroad"),
        "neighbours_30arcsec": [(r["source_id"], round(f(r, "phot_g_mean_mag"), 2), round(f(r, "sep"), 2))
                                for r in cone if int(r["source_id"]) != SID],
        "dr3": dr3[0] if dr3 else None, "dr3_nss_rows": len(dr3nss), "in_bh_two_body_orbit": len(bh),
        "nss_multiple_orbits_rows": len(mult), "nss_acceleration_astro_rows": len(acc),
    }

    # ---------------------------------------------------------------- 2. published orbit
    keys = ["solution_type", "original_solution_types", "period", "period_error", "t_periastron", "t_periastron_error",
            "eccentricity", "eccentricity_error", "inclination", "inclination_error", "arg_periastron",
            "arg_periastron_error", "pos_ascending_node", "pos_ascending_node_error", "semi_major_axis",
            "semi_major_axis_error", "parallax", "parallax_error", "pmra", "pmra_error", "pmdec", "pmdec_error",
            "center_of_mass_velocity", "center_of_mass_velocity_error", "semi_amplitude_primary",
            "semi_amplitude_primary_error", "significance", "gof", "obj_func_value", "efficiency", "bic", "flags",
            "astrometric_n_obs_al", "astrometric_n_good_obs_al", "astrometric_jitter", "rv_n_obs_primary",
            "rv_n_good_obs_primary", "bit_index", "solution_id"]
    K["gaia_orbit"] = {k: (o[k] if k in ("solution_type", "original_solution_types") else f(o, k)) for k in keys}
    K["nss_masses"] = {k: mas[k] if k in ("combination_method", "m1_ref", "flag") else f(mas, k)
                       for k in ("m1", "m1_lower", "m1_upper", "m2", "m2_lower", "m2_upper", "fluxratio",
                                 "fluxratio_lower", "fluxratio_upper", "combination_method", "m1_ref", "flag")}
    K["flame"] = {"mass_flame_xp": f(apx, "mass_flame"), "lum_flame_xp": f(apx, "lum_flame"),
                  "radius_flame_xp": f(apx, "radius_flame"), "mass_flame_rvs": f(apr, "mass_flame_spec"),
                  "lum_flame_rvs": f(apr, "lum_flame_spec"), "radius_flame_rvs": f(apr, "radius_flame_spec"),
                  "mass_gspphot": f(apx, "mass_gspphot"), "evolstage_flame_xp": f(apx, "evolstage_flame"),
                  "evolstage_flame_rvs": f(apr, "evolstage_flame_spec")}
    K["spurious_signal"] = {k: f(spu, k) for k in ("astro_scanangle_ampl35_over_error", "astro_scanangle_sig35",
                                                    "phot_g_scanangle_sig24", "phot_g_scanangle_ampl24_over_error")}
    K["rv_summary"] = {k: f(asr, k) for k in ("rv_nb_transits", "rv_nb_deblended_transits", "rv_amplitude",
                                              "rv_std_dev", "rv_time_duration", "scan_angle_signal_significance",
                                              "radial_velocity_single", "radial_velocity_single_error")}
    if lia:
        L0 = lia[0]
        K["lia_orbit"] = {k: f(L0, k) for k in ("period", "period_error", "eccentricity", "eccentricity_error",
                                                 "semi_amplitude_primary", "semi_amplitude_primary_error",
                                                 "inclination", "inclination_error", "arg_periastron",
                                                 "center_of_mass_velocity")}

    P = f(o, "period")
    sP = f(o, "period_error")
    e = f(o, "eccentricity")
    se = f(o, "eccentricity_error")
    inc = f(o, "inclination")
    sinc = f(o, "inclination_error")
    a0 = f(o, "semi_major_axis")
    sa0 = f(o, "semi_major_axis_error")
    plx = f(o, "parallax")
    splx = f(o, "parallax_error")
    bias = f(gs, "tentative_parallax_bias")
    K1 = f(o, "semi_amplitude_primary")
    sK1 = f(o, "semi_amplitude_primary_error")
    om = f(o, "arg_periastron")
    Om = f(o, "pos_ascending_node")
    Tp = f(o, "t_periastron")
    gam = f(o, "center_of_mass_velocity")

    # ---------------------------------------------------------------- 3. distance, fMa, masses
    plxc = plx - bias
    splx_eff = math.hypot(splx, 0.007)  # 7 microarcsec extra, as in the Gaia DR4 BH paper
    d = 1000 / plxc
    G = f(gs, "phot_g_mean_mag")
    AG = f(apx, "ag_gspphot")
    MG = G - 5 * math.log10(d / 10) - AG
    a1 = a0 / plxc
    Pyr = P / 365.25
    fma = a1 ** 3 / Pyr ** 2
    N = args.nmc
    a0_s = rng.normal(a0, sa0, N)
    plx_s = rng.normal(plxc, splx_eff, N)
    P_s = rng.normal(P, sP, N)
    e_s = np.clip(rng.normal(e, se, N), 0, 0.99)
    i_s = rng.normal(inc, sinc, N)
    K_s = rng.normal(K1, sK1, N)
    fma_s = (a0_s / plx_s) ** 3 / (P_s / 365.25) ** 2
    K1_dark = 2 * np.pi * AU_PER_YR_KMS * a1 * math.sin(math.radians(inc)) / (Pyr * math.sqrt(1 - e * e))
    K1_dark_s = 2 * np.pi * AU_PER_YR_KMS * (a0_s / plx_s) * np.sin(np.radians(i_s)) / ((P_s / 365.25) * np.sqrt(1 - e_s ** 2))
    fm_sb = 1.036149e-7 * (1 - e * e) ** 1.5 * K1 ** 3 * P
    fm_sb_s = 1.036149e-7 * (1 - e_s ** 2) ** 1.5 * K_s ** 3 * P_s
    fm_rv_s = fm_sb_s / np.sin(np.radians(i_s)) ** 3
    K["distance"] = {"parallax_orbit": plx, "parallax_error": splx, "tentative_parallax_bias": bias,
                     "parallax_corrected": plxc, "parallax_error_used": splx_eff, "distance_pc": d,
                     "distance_pc_1sig": [1000 / (plxc + splx_eff), 1000 / (plxc - splx_eff)],
                     "A_G_gspphot": AG, "M_G": MG}
    K["mass_function"] = {"a1_AU": a1, "P_yr": Pyr, "fMa": fma, "fMa_mc": summ(fma_s),
                          "K1_pred_dark": K1_dark, "K1_pred_dark_mc": summ(K1_dark_s), "K1_obs": K1, "K1_obs_err": sK1,
                          "K1_ratio": K1 / K1_dark, "K1_ratio_mc": summ(K_s / K1_dark_s),
                          "f_M_spectroscopic": fm_sb, "f_M_spectroscopic_mc": summ(fm_sb_s),
                          "M2^3/(M1+M2)^2_from_RV_and_i": summ(fm_rv_s)}

    m1_grid = np.round(np.arange(0.8, 6.001, 0.05), 3)
    curve = []
    for m1 in m1_grid:
        m2a = solve_m2(fma_s, m1)
        m2r = solve_m2(fm_rv_s, m1)
        curve.append([m1, solve_m2(fma, m1).item(), pct(m2a, 16), pct(m2a, 84), pct(m2a, 0.135),
                      pct(m2r, 50), pct(m2r, 16), pct(m2r, 84), pct(m2r, 0.135)])
    curve = np.array(curve)
    K["m2_vs_m1_table"] = {f"{m1:.2f}": {"astrometric_dark": {"best": r[1], "p16": r[2], "p84": r[3], "p0.135": r[4]},
                                         "rv_plus_inclination": {"median": r[5], "p16": r[6], "p84": r[7], "p0.135": r[8]}}
                           for m1, r in zip(m1_grid, curve) if abs(m1 * 4 - round(m1 * 4)) < 1e-6}
    named = {}
    for lab, (m, lo, hi) in M1_NAMED.items():
        m1_s = np.where(rng.random(N) < 0.5, m - np.abs(rng.normal(0, m - lo, N)), m + np.abs(rng.normal(0, hi - m, N)))
        m2a = solve_m2(fma_s, m1_s)
        m2r = solve_m2(fm_rv_s, m1_s)
        named[lab] = {"m1": [m, lo, hi], "m2_astrometric_dark": summ(m2a), "m2_rv_plus_inclination": summ(m2r)}
    K["m2_named_m1"] = named
    thr = {}
    for lim in (2.3, 2.8, 3.0):
        for col, lab in ((4, "astrometric_dark_3sig_low"), (8, "rv_plus_i_3sig_low"), (1, "astrometric_dark_best")):
            above = m1_grid[curve[:, col] > lim]
            thr[f"M2>{lim}_{lab}"] = float(above.min()) if len(above) else None
    K["m1_thresholds"] = thr
    K["m2_lowest_plausible"] = {"note": "M1 = 1.0 Msun (below every Gaia estimate) as a floor",
                                "astrometric_dark": summ(solve_m2(fma_s, 1.0)), "rv_plus_inclination": summ(solve_m2(fm_rv_s, 1.0))}

    # luminous-companion budget: G-band light fraction beta allowed by a0, parallax and K1+i
    budget = {}
    for m1 in (1.0, 1.5, 2.05, 2.34, 3.29, 4.0, 4.5):
        m2 = solve_m2(fm_rv_s, m1)
        arel = ((m1 + m2) * (P_s / 365.25) ** 2) ** (1 / 3)
        Bfrac = m2 / (m1 + m2)
        beta = Bfrac - (a0_s / plx_s) / arel
        budget[f"{m1:.2f}"] = {"m2_rv": summ(m2), "B": pct(Bfrac, 50), "beta_G": summ(beta)}
    K["light_budget"] = budget

    # ---------------------------------------------------------------- 4. epoch radial velocities
    rvrows = zip_csv_rows(epoch_product("EPOCH_PARAMETERS_RVS_SINGLE", cache))
    t_rv = np.array([f(r, "obs_time_rv") for r in rvrows]) - DAY_J2017p5_FROM_2010
    v_rv = np.array([f(r, "radial_velocity") for r in rvrows])
    s_rv = np.array([f(r, "radial_velocity_error") for r in rvrows])
    with open(out / "epoch-rvs.csv", "w", newline="") as fh:
        wtr = csv.writer(fh)
        wtr.writerow(["transit_id", "obs_time_rv_days_from_2010", "radial_velocity_kms", "radial_velocity_error_kms",
                      "gaia_orbit_model_kms", "residual_kms"])
        for r, t, v, s in zip(rvrows, t_rv, v_rv, s_rv):
            mdl = rv_model(np.array([t]), P, e, om, Tp, K1, gam)[0]
            wtr.writerow([r["transit_id"], r["obs_time_rv"], f"{v:.4f}", f"{s:.4f}", f"{mdl:.4f}", f"{v - mdl:.4f}"])
    res_gaia = v_rv - rv_model(t_rv, P, e, om, Tp, K1, gam)
    from scipy.optimize import least_squares
    p0 = [P, e, om, Tp, K1, gam]

    def rv_fit(mask, fix=None):
        def resid(p):
            pp = list(p0) if fix else p
            if fix:
                pp[4], pp[5] = p
            return (v_rv[mask] - rv_model(t_rv[mask], *pp)) / s_rv[mask]
        x0 = [K1, gam] if fix else p0
        r = least_squares(resid, x0)
        J = r.jac
        cov = np.linalg.inv(J.T @ J) * max(1.0, 2 * r.cost / max(mask.sum() - len(x0), 1))
        return r.x, np.sqrt(np.diag(cov)), 2 * r.cost
    allm = np.ones(len(t_rv), bool)
    xf, sf, c2f = rv_fit(allm)
    loo = [rv_fit(np.arange(len(t_rv)) != k)[0][4] for k in range(len(t_rv))]
    low2 = np.argsort(v_rv)[:2]
    m_no_low = ~np.isin(np.arange(len(t_rv)), low2)
    xk, sk, _ = rv_fit(m_no_low, fix=True)
    K["epoch_rv"] = {"n": int(len(t_rv)), "span_days": float(t_rv.max() - t_rv.min()),
                     "gaia_orbit_rms_kms": float(np.sqrt(np.mean(res_gaia ** 2))),
                     "gaia_orbit_chi2": float(np.sum((res_gaia / s_rv) ** 2)),
                     "median_error_kms": float(np.median(s_rv)),
                     "free_fit": dict(zip(["P", "e", "omega", "Tp_rel_J2017.5", "K1", "gamma"], map(float, xf))),
                     "free_fit_err": dict(zip(["P", "e", "omega", "Tp_rel_J2017.5", "K1", "gamma"], map(float, sf))),
                     "free_fit_chi2": float(c2f),
                     "K1_leave_one_out_range": [float(min(loo)), float(max(loo))],
                     "K1_without_two_lowest_rv_epochs_fixed_shape": [float(xk[0]), float(sk[0])],
                     "two_lowest_epochs_rv": [float(v_rv[k]) for k in low2]}

    # ---------------------------------------------------------------- 5. epoch astrometry
    sys.path.insert(0, str(REBUILD_CODE))
    import eafit  # noqa: E402  (sprint code, not downloaded)
    ea_zip = epoch_product("EPOCH_ASTROMETRY", cache)
    dd = eafit.transits(eafit.read_rows(str(ea_zip), SID))
    Lb = eafit.lin_basis(dd)
    _, r_ss, s_ss, m2l_ss, _ = eafit.fit_with_jitter(Lb, dd["w"], dd["sig"])
    Pf, ef, Tf, _ = eafit.refine(dd, P, max(e, 0.05), Tp, 0.06)
    pp, rr, sj, m2l, _ = eafit.full_orbit_fit(dd, Pf, ef, Tf)
    Pf, ef, Tf, _ = eafit.refine(dd, Pf, ef, Tf, sj)
    pp, rr, sj, m2l, _ = eafit.full_orbit_fit(dd, Pf, ef, Tf)
    a0f, incf, omf, Omf = eafit.campbell(*pp[5:9])
    Nt = len(dd["t"])
    ours = {"N_transits": Nt, "N_ccd": int(dd["nccd"].sum()), "P": float(Pf), "e": float(ef), "T0_rel_J2017.5": float(Tf),
            "a0_mas": float(a0f), "inc": float(incf), "omega": float(omf), "Omega": float(Omf),
            "parallax": float(pp[2]), "parallax_corrected": float(pp[2] - bias), "jitter_mas": float(sj),
            "dBIC_vs_single_star": float((m2l_ss + 6 * np.log(Nt)) - (m2l + 13 * np.log(Nt))),
            "single_star_jitter_mas": float(s_ss)}
    fma_ours = (a0f / (pp[2] - bias)) ** 3 / (Pf / 365.25) ** 2
    ours["fMa"] = float(fma_ours)
    ours["m2_dark_at_m1"] = {f"{m:.2f}": float(solve_m2(fma_ours, m)) for m in (1.5, 2.05, 3.29)}
    # Gaia's published orbit, held fixed, on our transit-level data
    gaia_fix = {}
    for sh in (0.0, 180.0):
        A, B, F, Gt = thiele_innes(a0, inc, om + sh, Om)
        orb = eafit.orbit_basis(dd, P, e, Tp) @ np.array([A, B, F, Gt])
        _, rg, sg, m2lg, _ = eafit.fit_with_jitter(Lb, dd["w"] - orb, dd["sig"])
        gaia_fix[f"omega+{int(sh)}"] = {"minus2lnL": float(m2lg), "jitter": float(sg)}
    best_sh = min(gaia_fix, key=lambda k: gaia_fix[k]["minus2lnL"])
    ours["gaia_orbit_fixed_d2lnL_vs_our_best"] = float(gaia_fix[best_sh]["minus2lnL"] - m2l)
    ours["gaia_orbit_fixed_vs_single_star_d2lnL"] = float(m2l_ss - gaia_fix[best_sh]["minus2lnL"])
    ours["gaia_orbit_fixed_convention"] = best_sh
    ours["gaia_orbit_fixed_detail"] = gaia_fix
    if args.blind:
        blind = eafit.fit_source(dd, verbose=False)
        blind.pop("periodogram", None)
        ours["blind_search"] = {k: (float(v) if isinstance(v, (float, np.floating)) else v) for k, v in blind.items()
                                if k in ("P", "e", "a0", "inc", "dBIC", "alt_solution")}
    K["our_epoch_astrometry_fit"] = ours

    # ---------------------------------------------------------------- 6. epoch photometry: ellipsoidal limit
    ph = zip_csv_rows(epoch_product("EPOCH_PHOTOMETRY", cache))
    tg = np.array([f(r, "g_obs_time") for r in ph]) - DAY_J2017p5_FROM_2010
    fg = np.array([f(r, "g_flux") for r in ph])
    sg_ = np.array([f(r, "g_flux_error") for r in ph])
    ok = np.isfinite(tg) & np.isfinite(fg) & np.isfinite(sg_) & (sg_ > 0)
    tg, fg, sg_ = tg[ok], fg[ok], sg_[ok]
    rel = fg / np.median(fg) - 1
    srel = sg_ / np.median(fg)
    ph_orb = 2 * np.pi * (tg - Tp) / P
    X = np.column_stack([np.ones_like(tg), np.cos(2 * ph_orb), np.sin(2 * ph_orb), np.cos(ph_orb), np.sin(ph_orb)])
    W = 1 / (srel ** 2 + np.var(rel))  # conservative: add the observed scatter as a noise floor
    cov = np.linalg.inv(X.T @ (X * W[:, None]))
    beta_ = cov @ (X.T @ (W * rel))
    amp2 = math.hypot(beta_[1], beta_[2])
    samp2 = math.sqrt((cov[1, 1] + cov[2, 2]) / 2)
    K["epoch_photometry"] = {"n_G": int(len(tg)), "rms_mmag": float(1085.7 * np.std(rel)),
                             "half_period_semi_amp_mmag": float(1085.7 * amp2), "err_mmag": float(1085.7 * samp2)}

    # ---------------------------------------------------------------- 7. SED, UV predictions, ellipsoidal and seismic predictions
    if not args.no_sed:
        sed = SED(cache)
        giants = {f"{t}K": sed.fit_giant(t, d) for t in (4250, 4300, 4400)}
        g = giants["4300K"]
        K["sed_giant_fit"] = giants
        # sanity check of the UVOT zero points: a flat 3631 Jy source should give m_AB = 0
        flat = 3631e-23 * 2.99792458e18 / sed.wave ** 2
        K["uvot_zp_check_flat_AB0"] = {b: sed.uvot(flat, b)[1] for b in sed.UV}
        f_giant = sed.observed(4300, "g15", g["R_rsun"], d, g["Av"])
        Gg = sed.mag(f_giant, "Gaia G")
        scen = {}
        for m1 in (1.5, 2.05, 3.29, 4.5):
            m2 = float(np.median(solve_m2(fm_rv_s, m1)))
            arel = ((m1 + m2) * Pyr ** 2) ** (1 / 3)
            rows = {}
            for lab, comps in (("dark companion", []), ("inner pair", [m2 / 2, m2 / 2]), ("single MS star", [m2])):
                ftot = f_giant.copy()
                comp = np.zeros_like(f_giant)
                desc = []
                for mc in comps:
                    Lc, Tc, Rc = ms_star(mc)
                    fc = sed.observed(min(max(Tc, 3750), 13000), "g40", Rc, d, g["Av"])
                    comp += fc
                    desc.append({"mass": mc, "teff": Tc, "L": Lc, "R": Rc})
                ftot = f_giant + comp
                beta = 0.0 if not comps else 10 ** (-0.4 * sed.mag(comp, "Gaia G")) / 10 ** (-0.4 * sed.mag(ftot, "Gaia G"))
                Bfrac = m2 / (m1 + m2)
                uv = {b: dict(zip(("rate_cps", "mag_AB"), sed.uvot(ftot, b))) for b in sed.UV}
                row = {"components": desc, "beta_G": beta, "K1_pred_over_K1_dark": Bfrac / (Bfrac - beta),
                       "K1_pred_kms": K1_dark * Bfrac / (Bfrac - beta), "UV": uv}
                if comps:
                    row["UV_companion_only"] = {b: dict(zip(("rate_cps", "mag_AB"), sed.uvot(comp, b))) for b in sed.UV}
                    row["beta_TychoBT"] = 1 / (1 + 10 ** (-0.4 * (sed.mag(f_giant, "Tycho BT") - sed.mag(comp, "Tycho BT"))))
                    blue = (sed.wave > 3800) & (sed.wave < 4200)
                    row["flux_fraction_3800_4200A"] = float(np.trapezoid(comp[blue], sed.wave[blue]) /
                                                            np.trapezoid(ftot[blue], sed.wave[blue]))
                if comps:
                    two = sed.fit_two(4300, d, [(c["teff"], c["R"]) for c in desc])
                    row["sed_two_component_fit"] = two
                    row["sed_delta_chi2_vs_giant_alone"] = two["chi2"] - sed.fit_two(4300, d, [])["chi2"]
                rows[lab] = row
            Rg = g["R_rsun"]
            q = m2 / m1
            a_rsun = arel * 215.032
            A_ell = 1.3 * q * (Rg / a_rsun) ** 3 * math.sin(math.radians(inc)) ** 2
            numax = 3090 * m1 / Rg ** 2 / math.sqrt(4300 / 5777)
            dnu = 135.1 * math.sqrt(m1 / Rg ** 3)
            scen[f"M1={m1}"] = {"m2_rv_median": m2, "a_rel_AU": arel, "scenarios": rows,
                                "ellipsoidal_semi_amp_mmag": 1085.7 * A_ell, "numax_uHz": numax, "dnu_uHz": dnu,
                                "R_over_RocheLobe": Rg / (a_rsun * 0.49 * (m1 / m2) ** (2 / 3) /
                                                          (0.6 * (m1 / m2) ** (2 / 3) + math.log(1 + (m1 / m2) ** (1 / 3))))}
        K["scenarios"] = scen
        K["giant_only_UV_model"] = {b: dict(zip(("rate_cps", "mag_AB"), sed.uvot(f_giant, b))) for b in sed.UV}
        red = {}
        for b in ("UVW2", "UVM2"):
            lam, A, _, _ = sed.curves[b]
            dens = np.interp(lam, sed.wave, f_giant) * A * lam
            m = lam > 2800
            red[b] = float(np.trapezoid(dens[m], lam[m]) / np.trapezoid(dens, lam))
        K["giant_UV_count_fraction_above_2800A"] = red
        pair_tab = {}
        for mc in np.round(np.arange(1.1, 2.41, 0.1), 2):
            Lc, Tc, Rc = ms_star(mc)
            fc = 2 * sed.observed(min(max(Tc, 3750), 13000), "g40", Rc, d, g["Av"])
            pair_tab[f"{mc:.1f}"] = {"teff": Tc, "UVM2_pair_only_AB": sed.uvot(fc, "UVM2")[1],
                                     "UVW2_pair_only_AB": sed.uvot(fc, "UVW2")[1],
                                     "beta_G": 1 / (1 + 10 ** (-0.4 * (Gg - sed.mag(fc, "Gaia G"))))}
        K["uv_vs_inner_pair_component_mass"] = pair_tab
        K["giant_model_G"] = Gg
        if not args.no_figures:
            make_sed_figure(sed, f_giant, scen, d, g, fm_rv_s, out)

    # ---------------------------------------------------------------- 8. figures
    if not args.no_figures:
        make_orbit_figure(eafit, dd, pp, Pf, ef, Tf, (a0, inc, om, Om, P, e, Tp), best_sh, out)
        make_mass_figure(curve, named, out)

    with open(out / "key-numbers.json", "w") as fh:
        json.dump(K, fh, indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x))
    print_summary(K)


# ----------------------------------------------------------------------------- figures
def _plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.alpha": 0.25, "savefig.dpi": 160})
    return plt


C_DATA = "#1f2937"
C_OURS = "#2563eb"
C_GAIA = "#d97706"
C_ALT = "#dc2626"
C_ALT2 = "#7c3aed"


def make_orbit_figure(eafit, dd, pp, P, e, T0, gaia, best_sh, out):
    plt = _plt()
    a0, inc, om, Om, Pg, eg, Tpg = gaia
    lin = eafit.lin_basis(dd) @ pp[:5]
    sig_orb = dd["w"] - lin  # along-scan orbit signal + noise, mas
    ob = eafit.orbit_basis(dd, P, e, T0)
    mod = ob @ pp[5:9]
    tt = np.linspace(0, 1, 600)

    def track(A, B, F, G, Pp, ee, TT):
        M = 2 * np.pi * tt
        E = kepler_E(M, ee)
        X = np.cos(E) - ee
        Y = np.sqrt(1 - ee * ee) * np.sin(E)
        return B * X + G * Y, A * X + F * Y  # (dRA*, dDec)

    A, B, F, G = pp[5:9]
    xo, yo = track(A, B, F, G, P, e, T0)
    Ag, Bg, Fg, Gg = thiele_innes(a0, inc, om + (180 if best_sh.endswith("180") else 0), Om)
    xg, yg = track(Ag, Bg, Fg, Gg, Pg, eg, Tpg)
    # each transit: model position plus the along-scan residual along the scan direction
    tday = dd["t"] * 365.25
    Mt = 2 * np.pi * (tday - T0) / P
    Et = kepler_E(np.mod(Mt, 2 * np.pi), e)
    Xt = np.cos(Et) - e
    Yt = np.sqrt(1 - e * e) * np.sin(Et)
    px, py = B * Xt + G * Yt, A * Xt + F * Yt
    res = sig_orb - mod
    fig, ax = plt.subplots(1, 2, figsize=(10, 5.0), gridspec_kw={"width_ratios": [1, 1.35]})
    a = ax[0]
    a.plot(xg, yg, color=C_GAIA, lw=2, label="Gaia DR4 AstroSpectroSB1 orbit")
    a.plot(xo, yo, color=C_OURS, lw=1.5, ls="--", label="our epoch-astrometry fit")
    for x, y, r, s, c in zip(px, py, res, dd["sin"], dd["cos"]):
        a.plot([x, x + r * s], [y, y + r * c], color=C_DATA, lw=0.8, alpha=0.6)
    a.scatter(px + res * dd["sin"], py + res * dd["cos"], s=8, color=C_DATA, zorder=3, label="transits (model + AL residual)")
    a.plot(0, 0, "+", color="k")
    a.set_aspect("equal")
    a.invert_xaxis()
    a.set_xlabel("Δα* (mas)")
    a.set_ylabel("Δδ (mas)")
    a.set_title("Photocentre orbit on the sky (E left)")
    a.legend(fontsize=7, loc="upper left", bbox_to_anchor=(0.0, -0.16), frameon=False)
    b = ax[1]
    phase = np.mod((tday - T0) / P, 1)
    b.errorbar(phase, sig_orb, yerr=np.sqrt(dd["sig"] ** 2 + 0.0615 ** 2), fmt="o", ms=3, color=C_DATA, lw=0.7,
               label="along-scan abscissa minus 5-parameter part")
    b.plot(phase, mod, "s", ms=4, mfc="none", color=C_OURS, label="orbit model at each transit (scan angle differs)")
    b.set_xlabel(f"orbital phase (P = {P:.1f} d, from periastron)")
    b.set_ylabel("along-scan displacement (mas)")
    b.set_title(f"Gaia DR4 epoch astrometry, {len(tday)} transits; residual rms {np.std(res):.3f} mas")
    b.legend(fontsize=7, frameon=False, loc="upper left", bbox_to_anchor=(0.0, -0.13))
    fig.suptitle("HD 241325 = Gaia DR4 180549365585406848", fontsize=10)
    fig.tight_layout()
    fig.savefig(out / "fig-orbit.png")
    plt.close(fig)


def make_mass_figure(curve, named, out):
    plt = _plt()
    m1 = curve[:, 0]
    fig, a = plt.subplots(figsize=(9.0, 4.6))
    a.fill_between(m1, curve[:, 2], curve[:, 3], color=C_OURS, alpha=0.25, lw=0)
    a.plot(m1, curve[:, 1], color=C_OURS, lw=2, label="dark companion, from a0 and parallax (±1σ)")
    a.plot(m1, curve[:, 4], color=C_OURS, lw=1, ls=":", label="same, 3σ lower bound")
    a.plot(m1, curve[:, 5], color=C_GAIA, lw=1.5, ls="--", label="from K1 and inclination (any light, ±1σ)")
    a.plot(m1, curve[:, 8], color=C_GAIA, lw=1, ls=":", label="same, 3σ lower bound")
    a.fill_between(m1, curve[:, 6], curve[:, 7], color=C_GAIA, alpha=0.18, lw=0)
    a.plot(m1, m1, color="0.5", lw=1, label="M2 = M1")
    a.axhspan(0, 2.3, color="0.85", alpha=0.6, lw=0)
    a.text(0.85, 2.25, "maximum neutron-star mass (≈2.3) and below", ha="left", va="top", fontsize=7, color="0.35")
    cols = [C_ALT, C_ALT2, "#059669", "#0f766e"]
    for (lab, v), c in zip(named.items(), cols):
        m, lo, hi = v["m1"]
        y = v["m2_astrometric_dark"]["median"]
        a.errorbar([m], [y], xerr=[[m - lo], [hi - m]], fmt="o", color=c, ms=5, capsize=2, label=f"M1: {lab}")
    a.set_xlim(0.8, 6)
    a.set_ylim(1.5, 6)
    a.set_xlabel("mass of the visible giant, M1 (M☉)")
    a.set_ylabel("companion mass, M2 (M☉)")
    a.set_title("HD 241325: companion mass vs giant mass")
    a.legend(fontsize=7, frameon=False, loc="center left", bbox_to_anchor=(1.01, 0.5))
    a.text(0.85, 5.85, "markers: Gaia DR4 estimates of M1 placed on the dark-companion curve", fontsize=6.5, va="top", color="0.3")
    fig.tight_layout()
    fig.savefig(out / "fig-mass-vs-m1.png")
    plt.close(fig)


def make_sed_figure(sed, f_giant, scen, d, g, fm_rv_s, out):
    plt = _plt()
    fig, a = plt.subplots(figsize=(7.2, 4.6))
    wv = sed.wave
    sel = (wv > 1500) & (wv < 150000)
    a.plot(wv[sel], (wv * f_giant)[sel], color=C_DATA, lw=1.2, label=f"K giant model (4300 K, A_V={g['Av']:.2f}, R={g['R_rsun']:.0f} R☉)")
    for key, col in (("M1=3.29", C_ALT), ("M1=2.05", C_ALT2), ("M1=1.5", "#059669")):
        rows = scen[key]["scenarios"]
        comp = rows["inner pair"]["components"]
        fc = sum(sed.observed(min(max(c["teff"], 3750), 13000), "g40", c["R"], d, g["Av"]) for c in comp)
        mm = comp[0]["mass"]
        a.plot(wv[sel], (wv * fc)[sel], color=col, lw=1, ls="--", label=f"hidden inner pair 2×{mm:.2f} M☉ ({key})")
    comp = scen["M1=3.29"]["scenarios"]["single MS star"]["components"][0]
    fs = sed.observed(min(max(comp["teff"], 3750), 13000), "g40", comp["R"], d, g["Av"])
    a.plot(wv[sel], (wv * fs)[sel], color="0.55", lw=1, ls=":", label=f"single {comp['mass']:.1f} M☉ star (excluded by K1)")
    for n, (fid, m, s) in sed.FILTERS.items():
        lam, T, zp, piv = sed.curves[n]
        fl = zp * 1e-23 * 2.99792458e18 / piv ** 2 * 10 ** (-0.4 * m)
        a.plot(piv, piv * fl, "o", color=C_OURS, ms=5, zorder=5)
    a.plot([], [], "o", color=C_OURS, label="observed (Tycho, Gaia, 2MASS, WISE W3)")
    for b in ("UVW2", "UVM2"):
        piv = sed.curves[b][3]
        for key, col, mk in (("M1=3.29", C_ALT, "v"), ("M1=2.05", C_ALT2, "v")):
            mab = scen[key]["scenarios"]["inner pair"]["UV"][b]["mag_AB"]
            fl = 3631e-23 * 2.99792458e18 / piv ** 2 * 10 ** (-0.4 * mab)
            a.plot(piv, piv * fl, mk, color=col, ms=6, mfc="none")
        mab = scen["M1=3.29"]["scenarios"]["dark companion"]["UV"][b]["mag_AB"]
        fl = 3631e-23 * 2.99792458e18 / piv ** 2 * 10 ** (-0.4 * mab)
        a.plot(piv, piv * fl, "D", color=C_DATA, ms=5, mfc="none")
        a.annotate(b, (piv, piv * fl), textcoords="offset points", xytext=(0, -14) if b == "UVM2" else (-22, -4), ha="center", fontsize=7)
    a.plot([], [], "D", color=C_DATA, mfc="none", label="predicted UVOT band flux: giant + dark companion")
    a.plot([], [], "v", color="0.3", mfc="none", label="predicted UVOT band flux: giant + inner pair")
    a.set_xscale("log")
    a.set_yscale("log")
    a.set_xlim(1500, 150000)
    a.set_ylim(2e-14, 3e-8)
    a.set_xlabel("wavelength (Å)")
    a.set_ylabel("λ F_λ (erg s⁻¹ cm⁻²), reddened")
    a.set_title(f"HD 241325 SED at d = {d:.0f} pc (CK04 models; UVOT band values include red leak)")
    a.legend(fontsize=6.3, frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(out / "fig-sed.png")
    plt.close(fig)


def print_summary(K):
    mf = K["mass_function"]
    print(f"parallax_corr = {K['distance']['parallax_corrected']:.4f} mas, d = {K['distance']['distance_pc']:.0f} pc, M_G = {K['distance']['M_G']:.2f}")
    print(f"fMa = {mf['fMa']:.3f} Msun (16-84%: {mf['fMa_mc']['p16']:.3f}-{mf['fMa_mc']['p84']:.3f})")
    print(f"K1 obs = {mf['K1_obs']:.2f}, dark prediction = {mf['K1_pred_dark']:.2f}, ratio {mf['K1_ratio']:.3f}")
    for lab, v in K["m2_named_m1"].items():
        a = v["m2_astrometric_dark"]
        r = v["m2_rv_plus_inclination"]
        print(f"{lab:40s} M2 dark {a['median']:.2f} [{a['p16']:.2f},{a['p84']:.2f}] 3sig-low {a['p0.135']:.2f} | RV+i {r['median']:.2f}, 3sig-low {r['p0.135']:.2f}")
    er = K["epoch_rv"]
    print(f"epoch RVs: n={er['n']}, Gaia-orbit rms {er['gaia_orbit_rms_kms']:.3f} km/s; free K1 {er['free_fit']['K1']:.2f} ± {er['free_fit_err']['K1']:.2f}; LOO K1 {er['K1_leave_one_out_range']}")
    oa = K["our_epoch_astrometry_fit"]
    print(f"our astrometry: P {oa['P']:.1f} e {oa['e']:.3f} a0 {oa['a0_mas']:.3f} i {oa['inc']:.1f} plx {oa['parallax']:.3f} dBIC {oa['dBIC_vs_single_star']:.0f}; Gaia-orbit-fixed d(-2lnL) {oa['gaia_orbit_fixed_d2lnL_vs_our_best']:.1f}")
    if "scenarios" in K:
        for k, v in K["scenarios"].items():
            s = v["scenarios"]
            print(k, f"M2={v['m2_rv_median']:.2f}", {lab: (round(x["UV"]["UVM2"]["mag_AB"], 2), round(x["UV"]["UVW2"]["mag_AB"], 2), round(x["beta_G"], 4)) for lab, x in s.items()},
                  f"ell {v['ellipsoidal_semi_amp_mmag']:.2f} mmag numax {v['numax_uHz']:.2f}")


if __name__ == "__main__":
    main()
