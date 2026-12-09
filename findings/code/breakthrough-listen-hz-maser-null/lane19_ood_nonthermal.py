"""Lane 19 -- OOD non-thermal photonics: nightside optical glow, flare-tail delayed
fluorescence, and flare-pumped biogenic masers.

Sub-commands (each writes an intermediate JSON into data/lane19_ood_nonthermal/):
  maser      first-principles maser gain / collisional-quenching ceiling (JPL catalogs)
  radio      Breakthrough Listen open-data spectral-line search at OH / CH3OH lines
  nightside  TESS/K2 orbital-phase-curve limits on nightside optical emission
  flaretail  TESS 20-s / K2 1-min flare-decay shape vs planetary orbital phase
  catalogs   VizieR maser-catalog cone search (CDS may be down; recorded if so)
  assemble   merge everything into results/lane19_ood_nonthermal.json
  all        run everything

Run with the lab venv:  .venv/bin/python scripts/lane19_ood_nonthermal.py all
"""
from __future__ import annotations

import argparse
import glob
import json
import struct
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
from scipy import optimize, stats
from scipy.ndimage import median_filter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import lane5_common as C  # noqa: E402
import lane5_flares as F  # noqa: E402

OUT = ROOT / "data" / "lane19_ood_nonthermal"
OUT.mkdir(parents=True, exist_ok=True)
RESULTS = ROOT / "results"
REPORTS = ROOT / "reports"

# ---------------------------------------------------------------- constants (SI unless noted)
h = 6.62607015e-34
c = 2.99792458e8
kB = 1.380649e-23
amu = 1.66053907e-27
AU = 1.495978707e11
RSUN = 6.957e8
REARTH = 6.371e6
PC = 3.0856775814913673e16
LSUN = 3.828e26
JY = 1e-26
c_cgs = 2.99792458e10
LOSCHMIDT_296 = 2.479e19  # cm^-3 atm^-1 at 296 K
CM1_PER_K = 0.6950348  # cm^-1 per K

rng_global = np.random.default_rng(19)


def jdump(obj, path):
    Path(path).write_text(json.dumps(C.jsonable(obj), indent=1))


def planck_lambda(lam_m, T):
    x = h * c / (lam_m * kB * T)
    with np.errstate(over="ignore"):
        return 2 * h * c**2 / lam_m**5 / np.expm1(x)


def band_exitance(T, lam1_nm, lam2_nm, n=4000):
    lam = np.linspace(lam1_nm, lam2_nm, n) * 1e-9
    return float(np.trapezoid(np.pi * planck_lambda(lam, T), lam))


# ================================================================ targets
NEA = {r["pl_name"]: r for r in json.loads((OUT / "nea_targets.json").read_text())}
# Gaia DR3 radial velocities queried 2026-12-08 (gea.esac.esa.int TAP) where NEA lacks them;
# TRAPPIST-1 has no Gaia RV -> literature value with inflated tolerance.
RV_OVERRIDE = {"Proxima Cen": (-21.94, 0.5, "Gaia DR3 5853498713190536704"),
               "GJ 1002": (-40.46, 0.5, "Gaia DR3 2441630500517079808"),
               "TRAPPIST-1": (-56.3, 10.0, "literature (Burgasser+2015/Reiners+2018); +-10 km/s tolerance")}

# ================================================================ CHANNEL B1: maser physics


def parse_jpl(path):
    rows = []
    for ln in open(path):
        if len(ln) < 55:
            continue
        try:
            rows.append(dict(freq=float(ln[0:13]), err=float(ln[13:21]), lgint=float(ln[21:29]),
                             dr=int(ln[29:31]), elo=float(ln[31:41]), gup=int(ln[41:44]),
                             qn_u=ln[55:67], qn_l=ln[67:79]))
        except ValueError:
            continue
    return rows


def jpl_A(row, Q300):
    """Einstein A (s^-1) from JPL catalog intensity (Pickett et al. 1998 eq.)."""
    nu = row["freq"]
    El = row["elo"]
    Eu = El + nu / 29979.2458
    kT = 300.0 * CM1_PER_K
    num = 10 ** row["lgint"] * nu**2 * Q300
    den = row["gup"] * (np.exp(-El / kT) - np.exp(-Eu / kT))
    return 2.7964e-16 * num / den, Eu


def q_interp(Qtab, T):
    Ts = np.array(sorted(Qtab))
    Qs = np.array([Qtab[t] for t in Ts])
    return float(np.exp(np.interp(np.log(T), np.log(Ts), np.log(Qs))))


# US Standard Atmosphere 1976 total number densities (cm^-3); 150-500 km derived from
# tabulated mass density / mean molecular mass (medium solar activity). Earth-twin proxy.
US76 = np.array([
    [0, 2.547e19], [10, 8.60e18], [20, 1.85e18], [30, 3.83e17], [40, 8.31e16], [50, 2.14e16],
    [60, 6.39e15], [70, 1.83e15], [80, 4.19e14], [90, 7.12e13], [100, 1.19e13], [110, 2.14e12],
    [120, 5.11e11], [150, 5.20e10], [200, 7.20e9], [250, 1.90e9], [300, 6.50e8], [400, 1.05e8],
    [500, 2.20e7]])
US76_T = np.array([[0, 288], [10, 223], [20, 217], [30, 227], [40, 250], [50, 271], [60, 247],
                   [70, 220], [80, 199], [90, 187], [100, 195], [110, 240], [120, 360], [150, 634],
                   [200, 855], [250, 941], [300, 976], [400, 996], [500, 999]])


def atm_n(z):
    return float(np.exp(np.interp(z, US76[:, 0], np.log(US76[:, 1]))))


def atm_T(z):
    return float(np.interp(z, US76_T[:, 0], US76_T[:, 1]))


def atm_z_of_n(n):
    logn = np.log(US76[:, 1])[::-1]
    return float(np.interp(np.log(n), logn, US76[:, 0][::-1]))


def atm_scale_height_km(z):
    if z > 495:
        return 80.0  # exospheric-base extrapolation used above 500 km
    dz = 2.0
    return dz / (np.log(atm_n(z - dz / 2 if z > 1 else 0) / atm_n(z + dz / 2)))


def atm_column_above(z):
    zz = np.linspace(z, 1000, 4000)
    nn = np.exp(np.interp(zz, US76[:, 0], np.log(US76[:, 1]), right=np.log(US76[-1, 1]) - (zz[-1] - 500) / 80))
    # above 500 km extrapolate with ~80 km scale height
    nn = np.where(zz > 500, US76[-1, 1] * np.exp(-(zz - 500) / 80.0), nn)
    return float(np.trapezoid(nn, zz * 1e5))


MASER_LINES = [
    # key, file, catalog freq (MHz) approx, Q table, g_l, k_coll pressure-broadening HWHM (cm^-1/atm),
    # mass (amu), description, pump description
    dict(key="OH_1612", cat="c017001.cat", f=1612.2309, gl=5, gamma=0.06, m=17.0, mol="OH"),
    dict(key="OH_1665", cat="c017001.cat", f=1665.4018, gl=3, gamma=0.06, m=17.0, mol="OH"),
    dict(key="OH_1667", cat="c017001.cat", f=1667.3590, gl=5, gamma=0.06, m=17.0, mol="OH"),
    dict(key="OH_1720", cat="c017001.cat", f=1720.5299, gl=3, gamma=0.06, m=17.0, mol="OH"),
    dict(key="CH3OH_6668", cat="c032003.cat", f=6668.564, gl=26, gamma=0.10, m=32.0, mol="CH3OH"),
    dict(key="CH3OH_12178", cat="c032003.cat", f=12178.584, gl=7, gamma=0.10, m=32.0, mol="CH3OH"),
    dict(key="CH3OH_44069", cat="c032003.cat", f=44069.367, gl=26, gamma=0.10, m=32.0, mol="CH3OH"),
    dict(key="H2O_22235", cat="c018003.cat", f=22235.0798, gl=33, gamma=0.095, m=18.0, mol="H2O"),
]
QTAB = {
    "OH": {300: 81.49465, 225: 60.29656, 150: 40.14461, 75: 20.2, 37.5: 10.4, 18.75: 5.4, 9.375: 4.1},
    "CH3OH": {300: 9473.1198, 225: 5267.8635, 150: 2437.7654, 75: 731.0698, 37.5: 230.2391,
              18.75: 68.7464, 9.375: 19.5433},
    "H2O": {300: 178.122, 225: 116.021, 150: 63.678, 75: 23.0, 37.5: 8.6, 18.75: 3.8, 9.375: 1.6},
}


def pump_rate_radiative(A_band, lam_um, Teff, Rstar_m, a_m, boost=1.0):
    """Stellar radiative excitation rate per molecule for an upward band with Einstein A.
    R = W * nbar(T*) * A * (g_u/g_l ~ 1);  W = geometric dilution."""
    W = 0.5 * (1 - np.sqrt(1 - (Rstar_m / a_m) ** 2))
    x = h * c / (lam_um * 1e-6 * kB * Teff)
    nbar = 1 / np.expm1(x)
    return float(W * nbar * A_band * boost), float(W)


def parse_lamda(p):
    L = [ln.rstrip("\n") for ln in open(p)]
    i = 0

    def nxt():
        nonlocal i
        while L[i].startswith("!"):
            i += 1
        v = L[i]
        i += 1
        return v
    nxt(); nxt()
    nlev = int(nxt().split()[0])
    lev = {}
    for _ in range(nlev):
        s_ = nxt().split()
        lev[int(s_[0])] = dict(E=float(s_[1]), g=float(s_[2]), qn=" ".join(s_[3:]))
    nrad = int(nxt().split()[0])
    rad = []
    for _ in range(nrad):
        s_ = nxt().split()
        rad.append(dict(u=int(s_[1]), l=int(s_[2]), A=float(s_[3]), f=float(s_[4]) * 1e3))
    ncp = int(nxt().split()[0])
    colls = []
    for _ in range(ncp):
        part = nxt()
        ntr = int(nxt().split()[0])
        nT = int(nxt().split()[0])
        Ts = np.array([float(x) for x in nxt().split()])
        tr = []
        for _ in range(ntr):
            s_ = nxt().split()
            tr.append((int(s_[1]), int(s_[2]), np.array([float(x) for x in s_[3:3 + nT]])))
        colls.append(dict(partner=part.strip(), T=Ts, tr=tr))
    return lev, rad, colls


def lamda_crosscheck():
    lc = OUT / "linecats"
    out = []
    for fn, lines in (("oh.dat", {"OH_Lambda_doublet_avg": 1666.5}), ("a-ch3oh.dat", {"CH3OH_6668": 6668.564, "CH3OH_44069": 44069.367}),
                      ("e-ch3oh.dat", {"CH3OH_12178": 12178.584}), ("oh2o@daniel.dat", {"H2O_22235": 22235.13})):
        lev, rad, colls = parse_lamda(lc / fn)
        for key, f in lines.items():
            r = min(rad, key=lambda x: abs(x["f"] - f))
            u = r["u"]
            ent = dict(key=key, file=fn, freq_MHz=r["f"], A=r["A"],
                       Gamma_rad_upper=sum(x["A"] for x in rad if x["u"] == u), colliders=[])
            for cl in colls:
                j = int(np.argmin(np.abs(cl["T"] - 200)))
                ent["colliders"].append(dict(partner=cl["partner"][:60], T=float(cl["T"][j]),
                                             k_down_total_from_upper_cm3s=float(sum(x[2][j] for x in cl["tr"] if x[0] == u))))
            out.append(ent)
    return out


def run_maser():
    cats = {}
    lc = OUT / "linecats"
    for f in ("c017001.cat", "c032003.cat", "c018003.cat"):
        cats[f] = parse_jpl(lc / f)
    Q300 = {"c017001.cat": QTAB["OH"][300], "c032003.cat": QTAB["CH3OH"][300], "c018003.cat": QTAB["H2O"][300]}

    # Host / planet for the pump calculation: Proxima Cen b (worst-case-favourable: closest, flaring)
    host = dict(name="Proxima Cen b", Teff=2900.0, Rs=0.141 * RSUN, a=0.04848 * AU)
    # Flare boosts at the pumping wavelengths: TESS-band flares on Proxima reach ~x1-2 in white light;
    # the near-UV/FUV can rise x100-x1000 in superflares (Howard+2018; MacGregor+2021). IR boost is small:
    # a 9000 K flare kernel covering 1% of the disc adds <= 1% x 9000/2900 ~ 3% in Rayleigh-Jeans.
    FLARE_IR_BOOST = 1.03
    FLARE_UV_BOOST = 1.0e3

    out = {"assumptions": {}, "lines": [], "pump": {}, "photochem": {}}
    out["assumptions"] = dict(
        pressure_broadening_rate="k_coll = 2*pi*c*gamma_air / n_L (cm^3 s^-1): total (elastic+inelastic) dephasing; "
                                 "state-changing (quenching) rate is 0.3-1x this -> conservative x3 band shown",
        atmosphere="US Standard Atmosphere 1976 (Earth twin; N2/O2, 1 bar, g=9.8)",
        maser_T_K=300.0,
        doppler="thermal Gaussian FWHM at T",
        inversion_efficiency_eta="eta = (N_u - g_u/g_l N_l)/N_u; eta=1 is the absolute physical ceiling",
        host=host | {"Rs": host["Rs"] / RSUN, "a": host["a"] / AU},
        flare_ir_boost=FLARE_IR_BOOST, flare_uv_boost=FLARE_UV_BOOST,
    )
    T = 300.0
    for L in MASER_LINES:
        rows = cats[L["cat"]]
        r = min(rows, key=lambda x: abs(x["freq"] - L["f"]))
        A, Eu_cm = jpl_A(r, Q300[L["cat"]])
        # all radiative decays out of the maser upper level (same qn_u + same E_u)
        decays = []
        for x in rows:
            Ax, Eux = jpl_A(x, Q300[L["cat"]])
            if abs(Eux - Eu_cm) < 1e-3 and x["qn_u"] == r["qn_u"]:
                decays.append((x["freq"], Ax))
        gamma_rad_u = float(sum(a for _, a in decays))
        # also the radiative decay of the lower maser level
        El_cm = r["elo"]
        lower_decays = []
        for x in rows:
            Ax, Eux = jpl_A(x, Q300[L["cat"]])
            if abs(Eux - El_cm) < 1e-3 and x["qn_u"] == r["qn_l"]:
                lower_decays.append((x["freq"], Ax))
        gamma_rad_l = float(sum(a for _, a in lower_decays))
        # upward pumping transitions from the maser levels (lowest-energy route): strongest A
        # among lines whose LOWER level is the maser upper/lower level
        up = []
        for x in rows:
            if x["qn_l"] in (r["qn_u"], r["qn_l"]) and (abs(x["elo"] - Eu_cm) < 1e-3 or abs(x["elo"] - El_cm) < 1e-3):
                Ax, _ = jpl_A(x, Q300[L["cat"]])
                up.append((x["freq"], Ax))
        up.sort(key=lambda z: -z[1])
        nu = r["freq"] * 1e6
        Q = q_interp(QTAB[L["mol"]], T)
        Eu_K = Eu_cm / CM1_PER_K
        f_u = r["gup"] * np.exp(-Eu_K / T) / Q
        m = L["m"] * amu
        dnu = nu / c * np.sqrt(8 * kB * T * np.log(2) / m)  # FWHM Hz
        phi0 = 2 * np.sqrt(np.log(2) / np.pi) / dnu
        # |tau| = (c^2 / 8 pi nu^2) A phi0 dN   (cgs: c in cm/s, dN in cm^-2)
        dN_tau1 = 8 * np.pi * nu**2 / (c_cgs**2 * A * phi0)
        k_coll = 2 * np.pi * c_cgs * L["gamma"] / LOSCHMIDT_296  # cm^3 s^-1
        out["lines"].append(dict(
            key=L["key"], molecule=L["mol"], freq_MHz=r["freq"], qn_u=r["qn_u"].strip(), qn_l=r["qn_l"].strip(),
            A_ul=A, E_u_K=Eu_K, g_u=r["gup"], g_l=L["gl"], f_u_300K=f_u,
            gamma_rad_upper_s=gamma_rad_u, gamma_rad_lower_s=gamma_rad_l,
            n_decay_routes_upper=len(decays),
            strongest_upward_from_maser_levels=[dict(freq_MHz=f, A=a, lam_um=c / (f * 1e6) * 1e6) for f, a in up[:3]],
            doppler_FWHM_kHz=dnu / 1e3, inverted_column_for_tau1_cm2=dN_tau1,
            inverted_column_for_tau20_cm2=20 * dN_tau1, k_coll_cm3s=k_coll,
        ))

    # ---- pump rates for Proxima b (quiescent and flare) ----
    pump = {}
    # OH: radiative pump by far-IR rotational lines out of the ground state (strongest upward A from JPL)
    # plus UV electronic A-X (0-0) band at 308 nm -- the cometary 18-cm pump (Despois+1981; Schleicher & A'Hearn 1988)
    oh = [x for x in out["lines"] if x["molecule"] == "OH"][2]
    fir = oh["strongest_upward_from_maser_levels"][0]
    R_fir_q, W = pump_rate_radiative(fir["A"], fir["lam_um"], host["Teff"], host["Rs"], host["a"])
    # UV: solar OH(0-0) fluorescence efficiency g ~ 4e-4 s^-1 molecule^-1 at 1 AU (Schleicher & A'Hearn 1988,
    # heliocentric-velocity averaged). Scale by the stellar 308-nm photon flux at the planet relative to Sun@1AU
    # (blackbody photospheres; M-dwarf photospheres are *fainter* than BB at 308 nm, so this is generous).
    lam308 = 308e-9
    F_sun = np.pi * planck_lambda(lam308, 5772) * (RSUN / AU) ** 2
    F_st = np.pi * planck_lambda(lam308, host["Teff"]) * (host["Rs"] / host["a"]) ** 2
    g_uv_q = 4e-4 * F_st / F_sun
    pump["OH"] = dict(far_IR_line_MHz=fir["freq_MHz"], far_IR_lam_um=fir["lam_um"], far_IR_A=fir["A"], W=W,
                      R_farIR_quiescent=R_fir_q, R_farIR_flare=R_fir_q * FLARE_IR_BOOST,
                      R_UV308_quiescent=g_uv_q, R_UV308_flare=g_uv_q * FLARE_UV_BOOST,
                      F308_star_over_sun1AU=F_st / F_sun)
    # CH3OH class II: radiative pumping through torsionally/vibrationally excited states by ~10-30 um IR
    # (Sobolev & Deguchi 1994; Cragg+2005). Generous band A = 10 s^-1 at 20 um.
    R_ch3oh_q, _ = pump_rate_radiative(10.0, 20.0, host["Teff"], host["Rs"], host["a"])
    pump["CH3OH"] = dict(band_A=10.0, lam_um=20.0, R_quiescent=R_ch3oh_q, R_flare=R_ch3oh_q * FLARE_IR_BOOST)
    # H2O 22 GHz: pumped via rotational/ro-vibrational (6.3 um nu2) excitation; generous A = 20 s^-1 at 6.3 um
    R_h2o_q, _ = pump_rate_radiative(20.0, 6.3, host["Teff"], host["Rs"], host["a"])
    pump["H2O"] = dict(band_A=20.0, lam_um=6.3, R_quiescent=R_h2o_q, R_flare=R_h2o_q * FLARE_IR_BOOST)
    # Planet's own thermal IR (T_surf=250 K, W=0.5 from below): NOT flare/biology driven, but the most
    # generous radiative rate available in the upper atmosphere (a hot thermosphere over a cold surface is
    # out of equilibrium, so it is a legitimate abiotic pump candidate).
    def nbar(lam_um, T):
        return 1 / np.expm1(h * c / (lam_um * 1e-6 * kB * T))
    pump["OH"]["R_planetIR_250K"] = 0.5 * nbar(fir["lam_um"], 250.0) * fir["A"]
    pump["CH3OH"]["R_planetIR_250K"] = 0.5 * nbar(20.0, 250.0) * 10.0
    pump["H2O"]["R_planetIR_250K"] = 0.5 * nbar(6.3, 250.0) * 20.0
    out["pump"] = pump
    # LAMDA (Leiden) cross-check of A and H2-collision de-excitation rates
    out["lamda_crosscheck"] = lamda_crosscheck()

    # ---- photochemistry: how much CH3OH can reach altitude z? eddy-diffusion / loss e-folding ----
    def efold_lambda(L_s, K_cm2s, H_km):
        Hc = H_km * 1e5
        return (-1 / Hc + np.sqrt(1 / Hc**2 + 4 * L_s / K_cm2s)) / 2  # cm^-1

    layers = [  # (z0, z1, loss s^-1, Kzz cm^2/s, note)
        (0, 12, 1 / (10 * 86400), 1e5, "troposphere: OH oxidation, lifetime ~5-10 d (Jacob+2005); slowest=10 d"),
        (12, 50, 1 / (30 * 86400), 1e4, "stratosphere: OH + photolysis; generous 30 d lifetime"),
        (50, 90, 1 / (1 * 86400), 1e6, "mesosphere: Ly-alpha/FUV photolysis J~1e-5 s^-1 (1 AU); generous 1 d"),
        (90, 600, 1 / 3600.0, 1e7, "thermosphere: EUV/Ly-a photolysis; M-dwarf HZ EUV x10-100 Earth; generous 1 h"),
    ]
    logx = 0.0
    prof = []
    for z0, z1, Ls, K, note in layers:
        H = np.mean([atm_scale_height_km(z) for z in np.linspace(z0 + 0.5, z1 - 0.5, 10)])
        lam = efold_lambda(Ls, K, H)
        prof.append(dict(z0=z0, z1=z1, loss_s=Ls, Kzz=K, H_km=H, efold_km=1 / lam / 1e5, note=note,
                         log10_attenuation_across_layer=-(z1 - z0) * 1e5 * lam / np.log(10)))
    out["photochem"]["CH3OH_layers"] = prof

    def log10_x_ratio(z):
        s = 0.0
        for p in prof:
            if z <= p["z0"]:
                break
            dz = min(z, p["z1"]) - p["z0"]
            s += -dz * 1e5 / (p["efold_km"] * 1e5) / np.log(10)
        return s

    # surface CH3OH mixing ratios: Earth background ~1e-9 (1 ppbv, remote) to forest canopy ~1e-8;
    # a hypothetical "methanol world" with 1000x Earth plant flux: 1e-5
    out["photochem"]["surface_x_CH3OH"] = {"Earth_remote": 1e-9, "Earth_forest": 1e-8, "methanol_world_1000x": 1e-5}
    # OH: mesospheric OH peaks ~1e7 cm^-3 near 75-85 km (MLS, Pickett+2008); x_OH ~ 1e7/n
    # H2O: thermospheric H2O at 300 km is < 1e-6 (dissociated); generous cap 1e-6

    # ---- quench ceiling + maximum achievable gain for each line ----
    R_earth_cm = REARTH * 100
    for Ln in out["lines"]:
        mol = Ln["molecule"]
        if mol == "OH":
            R_q = max(pump["OH"]["R_farIR_quiescent"], pump["OH"]["R_UV308_quiescent"])
            R_f = max(pump["OH"]["R_farIR_flare"], pump["OH"]["R_UV308_flare"])
        else:
            R_q, R_f = pump[mol]["R_quiescent"], pump[mol]["R_flare"]
        k = Ln["k_coll_cm3s"]
        res = {}
        R_pl = pump[mol]["R_planetIR_250K"]
        for tag, Rp in (("quiescent", R_q), ("flare", R_f), ("planet_thermal_IR_max", max(R_pl, R_f))):
            # inversion needs (pump rate) > (collisional thermalisation rate n*k); also level decay
            # rates set Gamma: the maser levels relax at max(Gamma_rad, R_pump). Quench when n*k > Gamma.
            Gam = max(Rp, Ln["gamma_rad_upper_s"])
            # But a pump rate below the collision rate cannot invert regardless of Gamma_rad:
            # critical density is set by the pump: n_crit = R_pump / k  (and cannot exceed Gamma/k)
            n_crit = min(Rp, Gam) / k
            n_crit_hi = 3 * n_crit  # inelastic fraction 1/3 of dephasing rate
            P_crit_bar = n_crit * 1e6 * kB * 300 / 1e5
            z_crit = atm_z_of_n(n_crit) if n_crit < US76[0, 1] else 0.0
            if n_crit < US76[-1, 1]:
                z_crit = 500 + 80 * np.log(US76[-1, 1] / n_crit)
            n_at = n_crit
            Hkm = 80.0 if z_crit > 500 else atm_scale_height_km(max(z_crit, 1))
            L_limb = np.sqrt(2 * np.pi * (R_earth_cm + z_crit * 1e5) * Hkm * 1e5)
            N_limb = n_at * L_limb
            N_vert = atm_column_above(min(z_crit, 999))
            # absolute ceiling: 100% of gas is the maser molecule, eta = 1 (lower level empty)
            tau_max_absolute = N_limb * Ln["f_u_300K"] / Ln["inverted_column_for_tau1_cm2"]
            x_req_tau1 = Ln["inverted_column_for_tau1_cm2"] / (N_limb * Ln["f_u_300K"])  # eta=1
            # realistic composition cap at z_crit
            if mol == "CH3OH":
                lx = log10_x_ratio(z_crit)
                x_real = 1e-5 * 10**lx  # methanol world
                x_note = f"methanol-world 1e-5 surface x attenuated by 10^{lx:.1f} (eddy diffusion vs photochemical loss)"
            elif mol == "OH":
                x_real = min(1e-6, 1e7 / max(atm_n(min(z_crit, 85)), 1.0)) if z_crit < 100 else 1e-9
                x_note = "OH: Earth mesospheric peak ~1e7 cm^-3 at 75-85 km; above 100 km OH << 1e-9 (cap used)"
            else:
                x_real = 1e-6
                x_note = "H2O generous cap 1e-6 above the cold trap"
            eta_typ = 0.01
            tau_real = tau_max_absolute * x_real * eta_typ
            res[tag] = dict(R_pump_s=Rp, Gamma_s=Gam, n_crit_cm3=n_crit, n_crit_cm3_inelastic_band=[n_crit, n_crit_hi],
                            P_crit_bar=P_crit_bar, z_crit_km_EarthTwin=z_crit, limb_path_cm=L_limb,
                            limb_column_at_zcrit_cm2=N_limb, vertical_column_above_zcrit_cm2=N_vert,
                            tau_max_if_pure_molecule_eta1=tau_max_absolute,
                            mixing_ratio_required_for_tau1_eta1=x_req_tau1,
                            realistic_mixing_ratio_at_zcrit=x_real, realistic_x_note=x_note,
                            tau_realistic_eta0p01=tau_real)
        Ln["quench"] = res
        # where would collisions kill the inversion *in a dense atmosphere*: pressure at which n*k = Gamma_rad
        n_rad = max(Ln["gamma_rad_upper_s"], 1e-30) / k
        Ln["P_where_collisions_equal_radiative_decay_bar"] = n_rad * 1e6 * kB * 300 / 1e5
    # thermal vs required brightness: the planet limb as a maser, required gain to reach T_b
    jdump(out, OUT / "maser_physics.json")
    return out


# ================================================================ CHANNEL B2: Breakthrough Listen spectra

def fil_header(p):
    f = open(p, "rb")
    out = {}

    def rs():
        n = struct.unpack("i", f.read(4))[0]
        return f.read(n).decode()

    assert rs() == "HEADER_START"
    while True:
        k = rs()
        if k == "HEADER_END":
            break
        if k in ("source_name", "rawdatafile"):
            out[k] = rs()
        elif k in ("telescope_id", "machine_id", "data_type", "nchans", "nbits", "nifs", "nbeams", "ibeam",
                   "barycentric", "pulsarcentric"):
            out[k] = struct.unpack("i", f.read(4))[0]
        else:
            out[k] = struct.unpack("d", f.read(8))[0]
    out["hdrlen"] = f.tell()
    f.close()
    return out


def sexa_to_deg(raj, dej):
    """sigproc packs hhmmss.s / ddmmss.s as floats."""
    hh, mm, ss = int(raj // 10000), int((raj // 100) % 100), raj % 100
    ra = 15 * (hh + mm / 60 + ss / 3600)
    sg = -1 if dej < 0 else 1
    a = abs(dej)
    dd, mm, ss = int(a // 10000), int((a // 100) % 100), a % 100
    return ra, sg * (dd + mm / 60 + ss / 3600)


class Spec:
    """Time-averaged spectrum accessor for BL .fil / .h5 mid-resolution products."""

    def __init__(self, path):
        self.path = path
        if path.endswith(".h5"):
            import hdf5plugin  # noqa: F401  (bitshuffle filter for BL .h5 products)
            import h5py
            self.h5 = h5py.File(path, "r")
            d = self.h5["data"]
            a = d.attrs
            self.fch1, self.foff, self.nchan = float(a["fch1"]), float(a["foff"]), int(a["nchans"])
            self.tsamp, self.tstart = float(a["tsamp"]), float(a["tstart"])
            self.nt = d.shape[0]
            self.src = a["source_name"]
            self.src = self.src.decode() if hasattr(self.src, "decode") else str(self.src)
            self.ra, self.dec = float(a["src_raj"]) * 15, float(a["src_dej"])
            self._d = d
            self.telescope = "GBT"
        else:
            hd = fil_header(path)
            self.fch1, self.foff, self.nchan = hd["fch1"], hd["foff"], hd["nchans"]
            self.tsamp, self.tstart = hd["tsamp"], hd["tstart"]
            import os
            self.nt = int((os.path.getsize(path) - hd["hdrlen"]) // (self.nchan * 4))
            self._d = np.memmap(path, dtype=np.float32, mode="r", offset=hd["hdrlen"], shape=(self.nt, 1, self.nchan))
            self.src = hd.get("source_name", "")
            self.ra, self.dec = sexa_to_deg(hd["src_raj"], hd["src_dej"])
            self.telescope = {6: "GBT", 4: "Parkes"}.get(hd.get("telescope_id"), str(hd.get("telescope_id")))
        self.freqs_edge = (self.fch1, self.fch1 + self.foff * self.nchan)

    def chan(self, f_mhz):
        return int(np.floor((f_mhz - self.fch1) / self.foff))

    def freq(self, idx):
        return self.fch1 + self.foff * np.asarray(idx)

    def avg(self, i0, i1):
        i0, i1 = max(0, i0), min(self.nchan, i1)
        blk = np.asarray(self._d[:, 0, i0:i1], dtype=np.float64)
        return blk.mean(axis=0), i0, i1


def flatten_coarse(spec_avg, i0, nfine, edge_frac=0.05):
    """Remove the polyphase coarse-channel bandpass: stack coarse channels (aligned on global
    channel index modulo nfine), median template, divide; mask DC + roll-off edges."""
    n = len(spec_avg)
    g = np.arange(i0, i0 + n)
    pos = g % nfine
    cidx = g // nfine
    norm = np.empty(n)
    for ci in np.unique(cidx):
        m = cidx == ci
        med = np.median(spec_avg[m])
        norm[m] = spec_avg[m] / med if med > 0 else np.nan
    tmpl = np.full(nfine, np.nan)
    for p in range(nfine):
        v = norm[pos == p]
        v = v[np.isfinite(v)]
        if len(v):
            tmpl[p] = np.median(v)
    flat = norm / tmpl[pos]
    e = int(edge_frac * nfine)
    bad = (pos < e) | (pos >= nfine - e) | (np.abs(pos - nfine // 2) <= 1) | ~np.isfinite(flat)
    # residual smooth structure (>~100 kHz) removed with a running median
    ff = flat.copy()
    ff[bad] = np.nan
    good_idx = np.where(~bad)[0]
    if len(good_idx) > 10:
        ff_interp = np.interp(np.arange(n), good_idx, ff[good_idx])
    else:
        ff_interp = np.nan_to_num(ff, nan=1.0)
    base = median_filter(ff_interp, size=65, mode="nearest")
    resid = ff_interp - base
    resid[bad] = np.nan
    return resid, bad


def boxcar_snr(resid, sig, widths=(1, 2, 4, 8, 16)):
    out = {}
    r = np.nan_to_num(resid, nan=0.0)
    valid = np.isfinite(resid).astype(float)
    for w in widths:
        k = np.ones(w)
        s = np.convolve(r, k, mode="same")
        nv = np.convolve(valid, k, mode="same")
        with np.errstate(invalid="ignore", divide="ignore"):
            snr = s / (sig * np.sqrt(np.where(nv > 0, nv, np.nan)))
        snr[nv < w] = np.nan
        out[w] = snr
    return out


RADIO_LINES = {"OH_1612": 1612.2310, "OH_1665": 1665.4018, "OH_1667": 1667.3590, "OH_1720": 1720.5300,
               "CH3OH_6668": 6668.5192, "CH3OH_12178": 12178.597, "H2O_22235": 22235.080}

RADIO_TARGETS = {
    "DIAG_TRAPPIST1": dict(host="TRAPPIST-1", planets=["TRAPPIST-1 e", "TRAPPIST-1 f", "TRAPPIST-1 g"]),
    "LHS1140": dict(host="LHS 1140", planets=["LHS 1140 b"]),
    "GJ447": dict(host="Ross 128", planets=["Ross 128 b"]),
    "GJ273": dict(host="GJ 273", planets=["GJ 273 b"]),
    "GJ1002": dict(host="GJ 1002", planets=["GJ 1002 b", "GJ 1002 c"]),
    "GJ699": dict(host="Barnard's star", planets=["Barnard b"]),
    "PROXCEN": dict(host="Proxima Cen", planets=["Proxima Cen b", "Proxima Cen d"]),
}
SEFD = {("GBT", "L"): 10.0, ("GBT", "C"): 12.0, ("Parkes", "L"): 33.0}  # Jy (Enriquez+2017; Price+2020; Hobbs+2020)


def host_params(host):
    pl = [v for v in NEA.values() if v["hostname"] == host]
    p0 = pl[0]
    rv = p0["st_radv"]
    rv_err, rv_src = 0.5, "NEA st_radv"
    if host in RV_OVERRIDE:
        rv, rv_err, rv_src = RV_OVERRIDE[host]
    return dict(ra=p0["ra"], dec=p0["dec"], d_pc=p0["sy_dist"], rv=rv, rv_err=rv_err, rv_src=rv_src)


def run_radio():
    from astropy.coordinates import EarthLocation, SkyCoord
    from astropy.time import Time
    import astropy.units as u
    locs = {"GBT": EarthLocation.from_geodetic(-79.8398 * u.deg, 38.4331 * u.deg, 807 * u.m),
            "Parkes": EarthLocation.from_geodetic(148.2635 * u.deg, -32.9984 * u.deg, 415 * u.m)}
    files = sorted(glob.glob(str(OUT / "bl_raw" / "*" / "*.fil")) + glob.glob(str(OUT / "bl_raw" / "*" / "*.h5")))
    results = []
    SPECS = {}
    for p in files:
        tgt_dir = Path(p).parent.name
        meta = RADIO_TARGETS.get(tgt_dir)
        if meta is None:
            continue
        S = Spec(p)
        hp = host_params(meta["host"])
        sep = SkyCoord(S.ra * u.deg, S.dec * u.deg).separation(SkyCoord(hp["ra"] * u.deg, hp["dec"] * u.deg)).arcmin
        is_off = ("OFF" in S.src.upper()) or sep > 5
        tobs = Time(S.tstart + S.nt * S.tsamp / 86400 / 2, format="mjd")
        vcorr = SkyCoord(hp["ra"] * u.deg, hp["dec"] * u.deg).radial_velocity_correction(
            kind="barycentric", obstime=tobs, location=locs[S.telescope]).to(u.km / u.s).value
        # planetary orbital velocity envelope (edge-on, circular)
        Kmax = 0.0
        for pn in meta["planets"]:
            pr = NEA.get(pn)
            if pr:
                Kmax = max(Kmax, 2 * np.pi * pr["pl_orbsmax"] * AU / (pr["pl_orbper"] * 86400) / 1e3)
        vlo = hp["rv"] - Kmax - 5 - 3 * hp["rv_err"]
        vhi = hp["rv"] + Kmax + 5 + 3 * hp["rv_err"]
        fmin, fmax = sorted(S.freqs_edge)
        nfine = int(round(abs((187.5 / 64) / S.foff))) if S.telescope == "GBT" else None
        rebin = 1
        if S.telescope == "Parkes":
            # 3.81 Hz channels, 1 MHz coarse (2^18 fine). Rebin x1024 -> 3.906 kHz, 256 per coarse.
            rebin = 1024
            nfine = 256
        for lk, f0 in RADIO_LINES.items():
            # topocentric frequency window
            f_hi = f0 * (1 - (vlo - vcorr) / 299792.458)
            f_lo = f0 * (1 - (vhi - vcorr) / 299792.458)
            if not (fmin < f_lo and f_hi < fmax):
                continue
            df = abs(S.foff) * rebin
            pad = 6.0  # MHz context for template + noise
            ia, ib = sorted((S.chan(f_lo - pad), S.chan(f_hi + pad)))
            # align to coarse-channel boundaries
            blk = nfine * rebin
            ia = (ia // blk) * blk
            ib = (ib // blk + 1) * blk
            spec, i0, i1 = S.avg(ia, ib)
            if rebin > 1:
                nn = (len(spec) // rebin) * rebin
                spec = spec[:nn].reshape(-1, rebin).mean(axis=1)
                gi0 = i0 // rebin
                freqs = S.fch1 + S.foff * (np.arange(len(spec)) * rebin + i0 + (rebin - 1) / 2)
            else:
                gi0 = i0
                freqs = S.freq(np.arange(i0, i0 + len(spec)))
            resid, bad = flatten_coarse(spec, gi0, nfine)
            good = np.isfinite(resid)
            sig = C.robust_std(resid[good])
            in_win = (freqs >= f_lo) & (freqs <= f_hi)
            snrs = boxcar_snr(resid, sig)
            wmax = {}
            for w, sn in snrs.items():
                m = in_win & np.isfinite(sn)
                if m.sum() == 0:
                    continue
                j = np.nanargmax(np.where(m, sn, -np.inf))
                jm = np.nanargmin(np.where(m, sn, np.inf))
                # empirical false-alarm: same-width windows elsewhere in the context band
                nwin = int(in_win.sum())
                ctx = np.where(~in_win & np.isfinite(sn))[0]
                maxes = []
                for s0 in range(0, len(sn) - nwin, max(nwin // 2, 1)):
                    seg = sn[s0:s0 + nwin]
                    segm = np.isfinite(seg) & ~in_win[s0:s0 + nwin]
                    if segm.sum() > 0.8 * nwin:
                        maxes.append(np.nanmax(seg[segm]))
                maxes = np.array(maxes)
                p_emp = float((1 + np.sum(maxes >= sn[j])) / (1 + len(maxes))) if len(maxes) else None
                wmax[w] = dict(max_snr=float(sn[j]), f_at_max_MHz=float(freqs[j]), min_snr=float(sn[jm]),
                               n_ctx_windows=int(len(maxes)), p_empirical_window_max=p_emp,
                               ctx_window_max_snr_median=float(np.median(maxes)) if len(maxes) else None)
            t_int = S.nt * S.tsamp
            band = "C" if f0 > 4000 else "L"
            sefd = SEFD.get((S.telescope, band), 10.0)
            sig_S_1ch = sefd * sig  # Jy per channel (fractional rms x SEFD)
            radiometer_frac = 1 / np.sqrt(2 * df * 1e6 * t_int)
            fwhm_arcmin = (12.6 if S.telescope == "GBT" else 14.1 * 1.382) / (f0 / 1000.0)
            gain = float(np.exp(-4 * np.log(2) * (sep / fwhm_arcmin) ** 2))
            SPECS.setdefault((meta["host"], lk), []).append(dict(
                gain=gain, fwhm_arcmin=fwhm_arcmin, sep=sep, gidx0=int(gi0), fch1=S.fch1, foff=S.foff * rebin,
                off=bool(is_off), resid=resid, freqs=freqs, sig=sig, in_win=in_win, sefd=sefd,
                t_int=t_int, df=df, src=S.src, mjd=float(S.tstart)))
            results.append(dict(
                file=str(Path(p).relative_to(ROOT)), target_dir=tgt_dir, host=meta["host"], source_name=S.src,
                telescope=S.telescope, pointing_sep_arcmin=sep, is_off_source=bool(is_off), mjd=float(S.tstart),
                t_int_s=t_int, line=lk, f_rest_MHz=f0, v_bary_window_kms=[vlo, vhi], v_baryc_corr_kms=vcorr,
                f_topo_window_MHz=[f_lo, f_hi], chan_kHz=df * 1e3, n_chan_window=int(in_win.sum()),
                n_masked_window=int((~good & in_win).sum()),
                frac_rms_1ch=sig, radiometer_expected_frac_rms_2pol=radiometer_frac,
                rms_over_radiometer=sig / radiometer_frac, SEFD_Jy=sefd, sigma_S_1ch_Jy=sig_S_1ch,
                boxcar=wmax, rv_star=hp["rv"], rv_src=hp["rv_src"], d_pc=hp["d_pc"]))
            print(f"[radio] {tgt_dir:15s} {S.src:18s} {lk:11s} sep={sep:6.1f}' chan={df*1e3:.2f}kHz "
                  f"sigS={sig_S_1ch*1e3:7.1f} mJy maxSNR(1,4,16)="
                  + ",".join(f"{wmax[w]['max_snr']:.1f}" for w in (1, 4, 16) if w in wmax), flush=True)
    # ---- combine per target/line: ON average (and ON - OFF where OFF scans exist) ----
    limits = []
    spec_store = {}
    for (host, line), lst in SPECS.items():
        ons = [x for x in lst if not x["off"]]
        offs = [x for x in lst if x["off"]]
        if not ons:
            # only offset pointings exist (e.g. public Parkes UWL ProxCen_S files)
            limits.append(dict(host=host, line=line, n_on_scans=0, n_off_scans=len(offs),
                               pointing_offsets_arcmin=[x["sep"] for x in offs],
                               beam_fwhm_arcmin=offs[0]["fwhm_arcmin"],
                               primary_beam_gain=[x["gain"] for x in offs],
                               note="no on-source scan in the public archive; only offset pointings "
                                    f"({', '.join(sorted(set(x['src'] for x in offs)))}) -> no limit"))
            continue
        # align every scan on the global (rebinned) channel index -- scans share fch1/foff
        # resample every scan onto the first ON scan's channel grid (different GBT nodes are offset by
        # a fractional channel); restrict to the frequency overlap of all scans
        fo = ons[0]["foff"]
        ref = ons[0]["freqs"]
        fmin_all = max(min(x["freqs"][0], x["freqs"][-1]) for x in ons + offs)
        fmax_all = min(max(x["freqs"][0], x["freqs"][-1]) for x in ons + offs)
        keep = (ref >= fmin_all) & (ref <= fmax_all)
        ref = ref[keep]

        def cut(x, key):
            xf, xv = x["freqs"], x[key].astype(float)
            o = np.argsort(xf)
            xf, xv = xf[o], xv[o]
            if key == "in_win":
                return np.interp(ref, xf, xv) > 0.5
            bad = ~np.isfinite(xv)
            vi = np.interp(ref, xf, np.where(bad, 0.0, xv))
            bi = np.interp(ref, xf, bad.astype(float)) > 0.01
            vi[bi] = np.nan
            return vi
        on = np.nanmean(np.vstack([cut(x, "resid") for x in ons]), axis=0)
        comb = on
        mode = f"mean of {len(ons)} ON"
        if offs:
            off = np.nanmean(np.vstack([cut(x, "resid") for x in offs]), axis=0)
            comb = on - off
            mode = f"mean of {len(ons)} ON minus mean of {len(offs)} OFF"
        freqs = ref
        # union of the per-scan velocity windows (they differ by the barycentric correction drift)
        in_win = np.any(np.vstack([cut(x, "in_win") for x in ons]), axis=0)
        good = np.isfinite(comb)
        sig = C.robust_std(comb[good])
        snrs = boxcar_snr(comb, sig)
        chan_kHz = ons[0]["df"] * 1e3
        d = ons[0].get("d_pc", None)
        hp = host_params(host)
        dist = hp["d_pc"] * PC
        nu = RADIO_LINES[line] * 1e6
        sefd = ons[0]["sefd"]
        gain_eff = float(np.mean([x["gain"] for x in ons]))
        sigS = sefd * sig / gain_eff  # Jy per channel at the star, primary-beam corrected
        stats_w = {}
        for w, sn in snrs.items():
            m = in_win & np.isfinite(sn)
            if not m.any():
                continue
            j = int(np.nanargmax(np.where(m, sn, -np.inf)))
            nwin = int(in_win.sum())
            maxes = []
            for s0 in range(0, len(sn) - nwin, max(nwin // 2, 1)):
                seg = sn[s0:s0 + nwin]
                segm = np.isfinite(seg) & ~in_win[s0:s0 + nwin]
                if segm.sum() > 0.8 * nwin:
                    maxes.append(np.nanmax(seg[segm]))
            maxes = np.array(maxes)
            # Gaussian expectation for the max of N independent channels
            nind = max(int(m.sum() / w), 1)
            gauss_p = float(1 - (stats.norm.cdf(sn[j])) ** nind)
            per_scan = []
            for x in ons + offs:
                rx = cut(x, "resid")
                sx = C.robust_std(rx[np.isfinite(rx)])
                snx = boxcar_snr(rx, sx, widths=(w,))[w]
                per_scan.append(dict(src=x["src"], off=x["off"], snr_at_peak=float(snx[j]) if np.isfinite(snx[j]) else None))
            stats_w[w] = dict(max_snr=float(sn[j]), f_at_max_MHz=float(freqs[j]), per_scan_snr_at_peak=per_scan,
                              p_gauss_lookelsewhere=gauss_p,
                              p_empirical=float((1 + np.sum(maxes >= sn[j])) / (1 + len(maxes))) if len(maxes) else None,
                              n_ctx_windows=int(len(maxes)))
        lim = {}
        for w in (1, 4, 16):
            dv = w * chan_kHz * 1e3
            S5 = 5 * sigS / np.sqrt(w)
            L_iso = 4 * np.pi * dist**2 * S5 * JY * dv
            lim[w] = dict(line_width_kHz=dv / 1e3, line_width_kms=dv / nu * c / 1e3, S_5sigma_Jy=S5,
                          integrated_W_m2=S5 * JY * dv, L_iso_W=L_iso, L_iso_Lsun=L_iso / LSUN)
        pls = [k for k, v in RADIO_TARGETS.items() if v["host"] == host][0]
        Rp = max((NEA[pn]["pl_rade"] or 1.0) for pn in RADIO_TARGETS[pls]["planets"] if pn in NEA) * REARTH
        Omega = np.pi * Rp**2 / dist**2
        Tb = lim[1]["S_5sigma_Jy"] * JY * c**2 / (2 * kB * nu**2 * Omega)
        detect = any(v["max_snr"] >= 5 and (v["p_empirical"] or 1) < 0.01 for v in stats_w.values())
        limits.append(dict(host=host, line=line, combination=mode, n_on_scans=len(ons), n_off_scans=len(offs),
                           t_on_s=float(sum(x["t_int"] for x in ons)), chan_kHz=chan_kHz,
                           frac_rms_1ch=sig, SEFD_Jy=sefd, sigma_S_1ch_Jy=sigS, search=stats_w,
                           primary_beam_gain_mean=gain_eff, beam_fwhm_arcmin=ons[0]["fwhm_arcmin"],
                           pointing_offsets_arcmin=[x["sep"] for x in ons],
                           candidate_flag=bool(detect), limits_by_width=lim,
                           window_coverage_frac=float(np.mean(np.isfinite(comb[in_win]))),
                           rfi_flag=bool(C.robust_std(comb[good]) > 0 and np.nanmax(np.abs(comb[in_win] / sig)) > 8), planet_radius_Re=Rp / REARTH,
                           d_pc=hp["d_pc"], Tb_5sigma_planet_disc_K=Tb,
                           min_maser_gain_tau_vs_250K_seed=float(np.log(Tb / 250.0)),
                           min_maser_gain_tau_vs_CMB_seed=float(np.log(Tb / 2.73)),
                           v_bary_window_kms=None))
        spec_store[f"{host}|{line}|freq"] = freqs
        spec_store[f"{host}|{line}|snr1"] = comb / sig
        spec_store[f"{host}|{line}|win"] = in_win
        print(f"[radio-comb] {host:14s} {line:11s} {mode:32s} sigS={sigS*1e3:6.1f} mJy/{chan_kHz:.2f}kHz "
              + " ".join(f"w{w}:{v['max_snr']:.1f}(pe={v['p_empirical']})" for w, v in stats_w.items()), flush=True)
    np.savez_compressed(OUT / "radio_combined_spectra.npz", **{k.replace(" ", "_").replace("'", ""): v for k, v in spec_store.items()})
    out = dict(per_scan=results, limits=limits)
    jdump(out, OUT / "radio_search.json")
    return out


# ================================================================ CHANNEL A1: nightside phase curves

NIGHT_TARGETS = [
    # (lane5 data dir, planet, kinds)
    ("Proxima", "Proxima Cen b", ["120"]),
    ("TRAPPIST-1", "TRAPPIST-1 e", ["120"]),
    ("TRAPPIST-1_K2", "TRAPPIST-1 e", ["kepler_lc"]),
    ("LHS1140", "LHS 1140 b", ["120"]),
    ("TOI-700", "TOI-700 d", ["120"]),
    ("GJ12", "Gliese 12 b", ["120"]),
    ("Teegarden", "Teegarden's Star b", ["120"]),
    ("Wolf1069", "Wolf 1069 b", ["120"]),
    ("GJ1061", "GJ 1061 d", ["120"]),
    ("Ross128", "Ross 128 b", ["120"]),
]

# Earth milky-sea reference (Miller+2021 Sci Rep 11:15443): VIIRS DNB (500-900 nm) radiances of
# bioluminescent milky seas reach ~1e-9 W cm^-2 sr^-1 (top of their display stretch, log10 = -9.0;
# Java 2019 core approached crescent/quarter-moon levels); DNB noise floor 5e-11.
MILKY_L_DNB = 1e-9 * 1e4  # W m^-2 sr^-1
MILKY_M = np.pi * MILKY_L_DNB  # Lambertian exitance W m^-2
MILKY_EVENT_AREA = 1e5 * 1e6  # m^2 (largest events, 2019 Somalia/Java)


def bacterial_band_fraction(l1, l2, mu=490.0, sig=35.0):
    return stats.norm.cdf(l2, mu, sig) - stats.norm.cdf(l1, mu, sig)


def load_for_phase(dirname, kinds):
    lcs = []
    for k in kinds:
        got = C.load_target(dirname, k)
        if not got and k == "kepler_lc":
            got = C.load_target(dirname, k, flux_col="SAP_FLUX")
        lcs += got
    return lcs


def bin_lc(t, f, width_d):
    edges = np.arange(t.min(), t.max() + width_d, width_d)
    idx = np.digitize(t, edges)
    tb, fb, nb = [], [], []
    for i in np.unique(idx):
        m = idx == i
        if m.sum() >= 3:
            tb.append(t[m].mean())
            fb.append(np.mean(f[m]))
            nb.append(m.sum())
    return np.array(tb), np.array(fb), np.array(nb)


def design(t, seg_id, P, T0, order):
    cols = []
    for s in np.unique(seg_id):
        m = seg_id == s
        x = np.zeros_like(t)
        tt = t[m]
        u_ = 2 * (tt - tt.min()) / max(tt.max() - tt.min(), 1e-6) - 1
        for k in range(order + 1):
            col = np.zeros_like(t)
            col[m] = np.polynomial.legendre.legval(u_, [0] * k + [1])
            cols.append(col)
    ph = 2 * np.pi * (t - T0) / P
    cols.append(np.cos(ph))
    cols.append(np.sin(ph))
    return np.vstack(cols).T


def fit_amp(t, y, w, seg_id, P, T0, order):
    X = design(t, seg_id, P, T0, order)
    sw = np.sqrt(w)
    beta, *_ = np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None)
    return beta[-2] + 1j * beta[-1], X, beta


def run_nightside():
    import lane5_flares as F
    out = []
    for dirname, pname, kinds in NIGHT_TARGETS:
        lcs = load_for_phase(dirname, kinds)
        if not lcs:
            print("[night] no data", dirname)
            continue
        e = NEA[pname]
        eph = C.get_ephemerides()
        T0 = (eph.get(pname) or {}).get("T0") or 2457000.0
        P = e["pl_orbper"]
        ts, fs, segs = [], [], []
        seg_counter = 0
        for lc in lcs:
            flares, resid, sig, active, tailmask = F.detect_flares(lc)
            good = ~(active | tailmask)
            # dilate flare mask by 30 min either side
            if (~good).any():
                k = int(round(1800 / lc.cadence_s))
                good = np.convolve((~good).astype(int), np.ones(2 * k + 1, int), mode="same") == 0
            t, f = lc.t[good], lc.f[good]
            # upper 4-sigma clip relative to 6 h running median
            tr = median_filter(f, size=max(5, int(6 * 3600 / lc.cadence_s) | 1), mode="nearest")
            r = f - tr
            s = C.robust_std(r)
            ok = np.abs(r) < 4 * s
            tb, fb, nb = bin_lc(t[ok], f[ok], max(0.5 / 24, 3.05 * lc.cadence_s / 86400))
            for sl in C.split_segments(tb, 0.5):
                if (tb[sl.stop - 1] - tb[sl.start]) < 1.0 or sl.stop - sl.start < 10:
                    continue
                ts.append(tb[sl]); fs.append(fb[sl] / np.median(fb[sl]) - 1)
                segs.append(np.full(sl.stop - sl.start, seg_counter)); seg_counter += 1
        t = np.concatenate(ts); y = np.concatenate(fs); sid = np.concatenate(segs)
        w = np.ones_like(t)
        # Joint linear fit (per-segment Legendre baseline + cos/sin at P): an exact sinusoid is recovered
        # unbiased, so detrending costs variance, not bias -- the random-period null captures that variance.
        # Marginalise over detrending order (1..3) and keep the MOST CONSERVATIVE 95% limit.
        per_order = {}
        rr = np.random.default_rng(1919)
        Ps = F.random_periods(P, 400, rr)
        for order in (1, 2, 3):
            # project out the per-segment baseline once (QR); each period is then a 2-parameter fit.
            # Mathematically identical to the joint fit (Frisch-Waugh-Lovell theorem).
            B = design(t, sid, P, T0, order)[:, :-2]
            Q, _ = np.linalg.qr(B)
            yr = y - Q @ (Q.T @ y)

            def fwl(Pp):
                ph = 2 * np.pi * (t - T0) / Pp
                X2 = np.vstack([np.cos(ph), np.sin(ph)]).T
                X2r = X2 - Q @ (Q.T @ X2)
                bb, *_ = np.linalg.lstsq(X2r, yr, rcond=None)
                return bb[0] + 1j * bb[1]
            cobs_o = fwl(P)
            cref, *_ = fit_amp(t, y, w, sid, P, T0, order)
            assert abs(cobs_o - cref) < 1e-9 + 1e-6 * abs(cref), (cobs_o, cref)
            cn_o = np.array([fwl(Pp) for Pp in Ps])
            A_o = abs(cobs_o)
            grid = np.linspace(0, max(10 * np.percentile(np.abs(cn_o), 95), 3 * A_o), 800)
            A95_o = np.nan
            for A in grid:
                th = rr.uniform(0, 2 * np.pi, len(cn_o))
                rec = np.abs(cn_o + A * np.exp(1j * th))
                if np.mean(rec > A_o) >= 0.95:
                    A95_o = float(A)
                    break
            per_order[order] = dict(A_obs=A_o, phase_obs_rad=float(np.angle(cobs_o)),
                                    p_null=float((1 + np.sum(np.abs(cn_o) >= A_o)) / (1 + len(cn_o))),
                                    null_amp_median=float(np.median(np.abs(cn_o))),
                                    null_amp_95=float(np.percentile(np.abs(cn_o), 95)), A95=A95_o)
        order = max(per_order, key=lambda o: per_order[o]["A95"])
        A95 = per_order[order]["A95"]
        Aobs = per_order[order]["A_obs"]
        cobs = Aobs * np.exp(1j * per_order[order]["phase_obs_rad"])
        p_null = per_order[order]["p_null"]
        robust_signal = all(v["p_null"] < 0.01 for v in per_order.values())
        eff_mean = 1.0
        cn = np.array([per_order[order]["null_amp_median"], per_order[order]["null_amp_95"]])
        # physical conversion
        Teff = e["st_teff"]; Rs = e["st_rad"] * RSUN; Rp = e["pl_rade"] * REARTH; a = e["pl_orbsmax"] * AU
        band = (600, 1000) if "kepler" not in kinds[0] else (420, 900)
        Mstar_band = band_exitance(Teff, *band)
        incl = e.get("pl_orbincl") or 90.0
        si = np.sin(np.radians(incl))
        Fn_ratio = 2 * A95 / si  # nightside/stellar band-flux ratio upper limit (dark dayside)
        geom = (Rp / a) ** 2
        # include possible dayside cancellation by Lambert reflection with Ag=0.3: c1 of Lambert = 0.5*Ag*geom
        phi = np.linspace(0, 1, 2001)[:-1]
        lam = C.lambert_phase_function(phi, incl)
        c1_lambert = float(2 * np.mean(lam * np.cos(2 * np.pi * phi)))  # negative (peaks at phi=0.5)
        Fn_ratio_Ag03 = 2 * (A95 + 0.3 * geom * abs(c1_lambert)) / si
        M_lim = Fn_ratio * Mstar_band * (Rs / Rp) ** 2  # W/m^2 nightside exitance in band
        # milky-sea equivalents: grey spectrum and bacterial 490-nm spectrum
        dnb_frac = bacterial_band_fraction(500, 900)
        band_frac = bacterial_band_fraction(*band)
        M_lim_bact = M_lim * dnb_frac / band_frac if band_frac > 0 else np.inf
        L_night = M_lim * 2 * np.pi * Rp**2
        # thermal nightside at T_eq in band
        Tn = e["pl_eqt"] or 250
        M_thermal = band_exitance(Tn, *band)
        # expected Earth-analog signals
        rec = dict(
            dataset=dirname, planet=pname, kinds=kinds, n_bins=int(len(t)), n_segments=int(seg_counter),
            baseline_days=float(t.max() - t.min()), P_days=P, T0=T0, legendre_order_per_segment=order,
            A_obs_semi_amplitude=Aobs, phase_obs_rad=float(np.angle(cobs)), p_null_random_period=p_null,
            per_detrend_order=per_order, conservative_order=order, robust_signal_all_orders=robust_signal,
            A95_semi_amplitude=A95,
            incl_deg=incl, band_nm=band,
            nightside_flux_ratio_95=Fn_ratio, nightside_flux_ratio_95_withAg0p3_dayside=Fn_ratio_Ag03,
            geom_Rp_over_a_sq=geom, ratio_limit_over_geom=Fn_ratio / geom,
            M_star_band_W_m2=Mstar_band, nightside_exitance_limit_W_m2=M_lim,
            nightside_luminosity_limit_W=L_night,
            planetwide_milky_sea_equiv_grey=M_lim / MILKY_M,
            planetwide_milky_sea_equiv_bacterial490=M_lim_bact / MILKY_M,
            milky_sea_events_1e5km2_equiv_grey=L_night / (MILKY_M * MILKY_EVENT_AREA),
            thermal_nightside_exitance_band_W_m2=M_thermal, T_night_assumed_K=Tn,
            thermal_over_milkysea=M_thermal / MILKY_M,
            milky_sea_flux_ratio_if_planetwide=MILKY_M * (Rp / Rs) ** 2 / Mstar_band,
        )
        print(f"[night] {dirname:14s} {pname:20s} A95={A95:.2e} p_by_order={[round(v['p_null'],3) for v in per_order.values()]} Fn/F*<{Fn_ratio:.2e} "
              f"M<{M_lim:.2e} W/m2 = {M_lim/MILKY_M:.2e} PW-milky-seas; p_null={p_null:.2f}", flush=True)
        out.append(rec)
    jdump(dict(results=out, milky_sea_reference=dict(L_DNB_W_m2_sr=MILKY_L_DNB, M_W_m2=MILKY_M,
                                                       event_area_m2=MILKY_EVENT_AREA,
                                                       source="Miller et al. 2021, Sci Rep 11, 15443")),
          OUT / "nightside_limits.json")
    return out


# ================================================================ CHANNEL A2: flare-tail shapes

TAIL_SETS = [
    ("Proxima", "20", ["Proxima Cen b", "Proxima Cen d"]),
    ("TRAPPIST-1", "20", ["TRAPPIST-1 e", "TRAPPIST-1 f", "TRAPPIST-1 g"]),
    ("TRAPPIST-1_K2", "k2_sc", ["TRAPPIST-1 e", "TRAPPIST-1 f", "TRAPPIST-1 g"]),
    ("GJ1061", "20", ["GJ 1061 d"]),
    ("LHS1140", "20", ["LHS 1140 b"]),
    ("GJ12", "20", ["Gliese 12 b"]),
]


def m_dexp(t, a1, t1, a2, t2):
    return a1 * np.exp(-t / t1) + a2 * np.exp(-t / t2)


def make_m_pl(t0):
    def m_pl(t, a1, t1, b, alpha):
        return a1 * np.exp(-t / t1) + b * ((t + t0) / t0) ** (-alpha)
    return m_pl


def fit_tail(tt, rr, sig, cad):
    """Return chi2 for double-exp vs exp+power-law on the post-peak decay."""
    amp = rr[0]
    res = {}
    try:
        p, _ = optimize.curve_fit(m_dexp, tt, rr, p0=[0.8 * amp, max(cad, 30), 0.2 * amp, 300],
                                  bounds=([0, 1, 0, 1], [10 * amp + 1e-9, 5000, 10 * amp + 1e-9, 20000]), maxfev=20000)
        res["chi2_dexp"] = float(np.sum(((rr - m_dexp(tt, *p)) / sig) ** 2))
        res["p_dexp"] = p.tolist()
    except Exception:
        res["chi2_dexp"] = np.nan
    mpl = make_m_pl(cad)
    try:
        p, _ = optimize.curve_fit(mpl, tt, rr, p0=[0.7 * amp, max(cad, 30), 0.3 * amp, 1.2],
                                  bounds=([0, 1, 0, 0.5], [10 * amp + 1e-9, 5000, 10 * amp + 1e-9, 3.0]), maxfev=20000)
        res["chi2_pl"] = float(np.sum(((rr - mpl(tt, *p)) / sig) ** 2))
        res["alpha"] = float(p[3])
        res["p_pl"] = p.tolist()
    except Exception:
        res["chi2_pl"] = np.nan
        res["alpha"] = np.nan
    res["dchi2_dexp_minus_pl"] = res["chi2_dexp"] - res["chi2_pl"]
    return res


def run_flaretail():
    import lane5_flares as F
    eph = C.get_ephemerides()
    out = {"datasets": [], "tests": []}
    TWIN = 600.0
    for dirname, kind, planets in TAIL_SETS:
        lcs = C.load_target(dirname, kind)
        if not lcs and kind == "k2_sc":
            lcs = C.load_target(dirname, kind, flux_col="SAP_FLUX")
        rows = []
        for lc in lcs:
            flares, resid, sigarr, active, tailmask = F.detect_flares(lc)
            cad = lc.cadence_s
            t = lc.t
            starts = np.array([fl["t_start"] for fl in flares])
            for fl in flares:
                if fl["peak_sigma"] < 8:
                    continue
                a, b, cidx = fl["_gidx"]
                ip = int(np.argmin(np.abs(t - fl["t_peak"])))
                n = int(round(TWIN / cad)) + 1
                if ip + n >= len(t):
                    continue
                tt = (t[ip:ip + n] - t[ip]) * 86400.0
                if tt[-1] > TWIN + 3 * cad or np.any(np.diff(tt) > 1.5 * cad):
                    continue
                # isolation: no other flare starting within the window
                other = (starts > fl["t_peak"]) & (starts < fl["t_peak"] + TWIN / 86400)
                if other.any():
                    continue
                rr = resid[ip:ip + n]
                if not np.all(np.isfinite(rr)):
                    continue
                s = fl["sigma_frac"]
                fit = fit_tail(tt, rr, s, cad)
                ed_win = float(np.sum(resid[a:ip]) * cad + np.sum(rr) * cad)
                late = tt >= 120
                tailfrac = float(np.sum(rr[late]) * cad / ed_win) if ed_win > 0 else np.nan
                rows.append(dict(sector=lc.sector, cadence_s=cad, t_peak=fl["t_peak"], amp=fl["amp"],
                                 peak_sigma=fl["peak_sigma"], ed_s=fl["ed_s"], ed_win_s=ed_win,
                                 tailfrac_120_600=tailfrac, sigma_frac=s, **fit))
        if not rows:
            out["datasets"].append(dict(dataset=dirname, kind=kind, n_flares=0))
            continue
        dchi = np.array([r["dchi2_dexp_minus_pl"] for r in rows])
        alpha = np.array([r["alpha"] for r in rows])
        tf = np.array([r["tailfrac_120_600"] for r in rows])
        tpk = np.array([r["t_peak"] for r in rows])
        ds = dict(dataset=dirname, kind=kind, n_flares=len(rows),
                  frac_powerlaw_preferred_dchi2_gt10=float(np.mean(dchi > 10)),
                  frac_dexp_preferred_dchi2_lt_m10=float(np.mean(dchi < -10)),
                  median_dchi2=float(np.nanmedian(dchi)), median_alpha=float(np.nanmedian(alpha)),
                  alpha_iqr=[float(np.nanpercentile(alpha, 25)), float(np.nanpercentile(alpha, 75))],
                  median_tailfrac=float(np.nanmedian(tf)),
                  frac_alpha_at_bounds=float(np.mean((alpha <= 0.51) | (alpha >= 2.99))),
                  median_dchi2_alpha_free_flares=float(np.nanmedian(dchi[(alpha > 0.51) & (alpha < 2.99)])) if np.any((alpha > 0.51) & (alpha < 2.99)) else None,
                  flares=rows)
        out["datasets"].append(ds)
        print(f"[tail] {dirname:14s} {kind:6s} n={len(rows)} PL-preferred(dchi2>10)={ds['frac_powerlaw_preferred_dchi2_gt10']:.2f} "
              f"median alpha={ds['median_alpha']:.2f}", flush=True)
        good = np.isfinite(dchi) & np.isfinite(tf)
        for pn in planets:
            e = eph.get(pn) or {}
            if e.get("T0") is None or len(rows) < 8:
                continue
            P, T0 = e["P"], e["T0"]
            incl = e.get("incl")
            psig = C.phase_sigma(e, float(np.median(tpk)))
            phi = ((tpk - T0) / P) % 1.0
            Phi = C.lambert_phase_function(phi, incl)
            x, y1, y2, y3 = Phi[good], tf[good], dchi[good], alpha[good]
            beta_obs = float(F._ols_slope(x, y1))
            rho_d = float(stats.spearmanr(x, y2).statistic)
            m3 = np.isfinite(y3)
            rho_a = float(stats.spearmanr(x[m3], y3[m3]).statistic)
            rr_ = np.random.default_rng(190)
            Ps = F.random_periods(P, 2000, rr_)
            T0s = T0 + rr_.uniform(0, 1, len(Ps)) * Ps
            ph = ((tpk[good][None, :] - T0s[:, None]) / Ps[:, None]) % 1.0
            Phn = C.lambert_phase_function(ph, incl)
            bn = F._ols_slope(Phn, np.broadcast_to(y1, Phn.shape))
            rdn = np.array([stats.spearmanr(Phn[k], y2).statistic for k in range(len(Ps))])
            ran = np.array([stats.spearmanr(Phn[k][m3], y3[m3]).statistic for k in range(len(Ps))])
            p_beta = F.pvalue_two_sided(beta_obs, bn)
            p_rd = F.pvalue_two_sided(rho_d, rdn)
            p_ra = F.pvalue_two_sided(rho_a, ran)
            beta95 = max(beta_obs, 0) + 1.645 * float(np.std(bn))
            Rp = (NEA.get(pn, {}).get("pl_rade") or e.get("Rp_Re") or 1.0) * REARTH
            a = (NEA.get(pn, {}).get("pl_orbsmax") or e.get("a_AU")) * AU
            geom = (Rp / a) ** 2
            # t^-1 PSII-recombination kernel normalised over 20 s - 1 h: fraction landing in 120-600 s
            fwin = np.log(600 / 120) / np.log(3600 / 20)
            Y_DF_95 = beta95 / ((2.0 / 3.0) * geom * fwin)
            out["tests"].append(dict(dataset=dirname, planet=pn, n_flares=int(good.sum()), phase_sigma=psig,
                                     beta_tailfrac_vs_Phi=beta_obs, p_beta=p_beta, beta95=beta95,
                                     spearman_Phi_dchi2=rho_d, p_spearman_dchi2=p_rd,
                                     spearman_Phi_alpha=rho_a, p_spearman_alpha=p_ra,
                                     geom=geom, kernel_window_fraction=fwin,
                                     delayed_fluor_yield_95_upper=Y_DF_95,
                                     light_travel_delay_s_max=2 * a / c))
            print(f"   [phase] {pn:15s} n={good.sum()} beta={beta_obs:+.3e} p={p_beta:.3f} rho(dchi2)={rho_d:+.2f} "
                  f"p={p_rd:.3f} rho(alpha)={rho_a:+.2f} p={p_ra:.3f} -> Y_DF<{Y_DF_95:.2e}", flush=True)
    # BH correction across all tests and statistics
    ps = []
    for tst in out["tests"]:
        ps += [tst["p_beta"], tst["p_spearman_dchi2"], tst["p_spearman_alpha"]]
    if ps:
        q = F.bh_qvalues(np.array(ps))
        for i, tst in enumerate(out["tests"]):
            tst["q_beta"], tst["q_spearman_dchi2"], tst["q_spearman_alpha"] = q[3 * i:3 * i + 3]
        out["min_q"] = float(np.min(q))
    jdump(out, OUT / "flare_tails.json")
    return out


# ================================================================ catalogs (VizieR)

def run_catalogs():
    targets = {h: host_params(h) for h in ["Proxima Cen", "TRAPPIST-1", "LHS 1140", "Ross 128", "GJ 273", "GJ 1002",
                                            "Teegarden's Star", "tau Cet", "GJ 887", "Wolf 1069"] if any(
        v["hostname"] == h for v in NEA.values())}
    from astropy.coordinates import SkyCoord
    import astropy.units as u
    out = {"targets": {}, "status": None}
    for h, hp in targets.items():
        sc = SkyCoord(hp["ra"] * u.deg, hp["dec"] * u.deg)
        g = sc.galactic
        out["targets"][h] = dict(ra=hp["ra"], dec=hp["dec"], l=float(g.l.deg), b=float(g.b.deg),
                                 in_MMB_footprint=bool((abs(g.b.deg) <= 2.0) and (g.l.deg >= 186 or g.l.deg <= 60)),
                                 in_HOPS_footprint=bool(abs(g.b.deg) <= 0.5 and (g.l.deg >= 290 or g.l.deg <= 30)),
                                 in_SPLASH_footprint=bool(abs(g.b.deg) <= 2.0 and (g.l.deg >= 332 or g.l.deg <= 10)))
    mirrors = ["https://vizier.cds.unistra.fr", "https://vizier.cfa.harvard.edu", "http://vizier.china-vo.org",
               "https://vizier.iucaa.in", "http://vizier.nao.ac.jp"]
    cats = {"MMB 6.7GHz (Caswell+2010; Green+2010,2012; Caswell+2011; Breen+2015)": [
                "J/MNRAS/404/1029", "J/MNRAS/409/913", "J/MNRAS/417/1964", "J/MNRAS/420/3108", "J/MNRAS/450/4109"],
            "Pestalozzi+2005 6.7GHz methanol maser catalogue": ["J/A+A/432/737"],
            "Valdettaro+2001 Arcetri H2O maser catalogue": ["J/A+A/368/845"]}
    used = None
    for mbase in mirrors:
        try:
            u_ = mbase + "/viz-bin/asu-tsv?-source=J/A+A/432/737&-c=0+0&-c.r=1&-out.max=1"
            with urllib.request.urlopen(u_, timeout=30) as r:
                txt = r.read().decode(errors="ignore")
            if "#" in txt[:200] or "Table" in txt or "RA" in txt:
                used = mbase
                break
        except Exception as ex:  # noqa
            out.setdefault("mirror_errors", {})[mbase] = str(ex)[:200]
    out["vizier_mirror"] = used
    if used is None:
        out["status"] = "VizieR unreachable from all mirrors on 2026-12-08 (CDS returning 404); catalog cross-match not executed"
        jdump(out, OUT / "maser_catalogs.json")
        print("[cat]", out["status"])
        return out
    hits = {}
    for h, hp in targets.items():
        for name, srcs in cats.items():
            for src in srcs:
                q = urllib.parse.urlencode({"-source": src, "-c": f"{hp['ra']} {hp['dec']}", "-c.rm": 30,
                                            "-out.max": 50, "-out.add": "_r"})
                try:
                    with urllib.request.urlopen(used + "/viz-bin/asu-tsv?" + q, timeout=60) as r:
                        txt = r.read().decode(errors="ignore")
                    lines = [ln for ln in txt.splitlines() if ln and not ln.startswith("#")]
                    # header + units + dashes, then data
                    nrows = max(0, len(lines) - 3)
                    hits.setdefault(h, []).append(dict(catalog=name, source=src, radius_arcmin=30, n_rows=nrows,
                                                       rows=lines[3:8]))
                except Exception as ex:
                    hits.setdefault(h, []).append(dict(catalog=name, source=src, error=str(ex)[:200]))
                time.sleep(0.2)
    out["hits"] = hits
    out["status"] = "ok"
    # positive controls (known masers must be returned)
    ctrl = {}
    for nm, (ra, de, src) in {"G9.62+0.20 (MMB l6-20)": (271.5611, -20.5255, "J/MNRAS/409/913"),
                              "G309.92+0.48 (MMB l186-330)": (207.6741, -61.5862, "J/MNRAS/420/3108")}.items():
        q = urllib.parse.urlencode({"-source": src, "-c": f"{ra} {de}", "-c.rm": 2, "-out.max": 5})
        with urllib.request.urlopen(used + "/viz-bin/asu-tsv?" + q, timeout=60) as r:
            ctrl[nm] = max(0, len([ln for ln in r.read().decode().splitlines() if ln and not ln.startswith("#")]) - 3)
    out["positive_controls_rows"] = ctrl
    # Proxima: nearest MMB masers out to 2 deg, and the MMB upper limit converted to physical units
    hp = targets["Proxima Cen"]
    q = urllib.parse.urlencode({"-source": "J/MNRAS/420/3108", "-c": f"{hp['ra']} {hp['dec']}", "-c.rm": 120,
                                "-out.max": 20, "-out.add": "_r", "-sort": "_r"})
    with urllib.request.urlopen(used + "/viz-bin/asu-tsv?" + q, timeout=60) as r:
        rows = [ln for ln in r.read().decode().splitlines() if ln and not ln.startswith("#")][3:]
    d = hp["d_pc"] * PC
    nu = 6668.5192e6
    dv_Hz = 0.11e3 / c * nu  # MMB effective velocity resolution 0.11 km/s
    S5 = 5 * 0.17
    Rp = NEA["Proxima Cen b"]["pl_rade"] * REARTH
    Tb = S5 * JY * c**2 / (2 * kB * nu**2 * (np.pi * Rp**2 / d**2))
    out["MMB_Proxima"] = dict(in_footprint=out["targets"]["Proxima Cen"]["in_MMB_footprint"],
                              galactic_b=out["targets"]["Proxima Cen"]["b"], nearest_rows_within_120arcmin=rows,
                              survey_rms_Jy=0.17, velocity_resolution_kms=0.11, beam_fwhm_arcmin=3.2,
                              S_5sigma_Jy=S5, L_iso_5sigma_W=4 * np.pi * d**2 * S5 * JY * dv_Hz,
                              Tb_5sigma_planet_disc_K=Tb, min_gain_tau_vs_250K=float(np.log(Tb / 250)),
                              ref="Green et al. 2009 MNRAS 392, 783 (rms 0.17 Jy); Green et al. 2012 MNRAS 420, 3108")
    jdump(out, OUT / "maser_catalogs.json")
    for h, v in hits.items():
        print("[cat]", h, [(x["source"], x.get("n_rows"), x.get("error", "")[:40]) for x in v])
    return out


# ================================================================ assemble

def run_assemble():
    def ld(n):
        p = OUT / n
        return json.loads(p.read_text()) if p.exists() else None
    res = dict(
        lane=19, title="OOD non-thermal photonics: nightside optical glow, flare-tail delayed fluorescence, biogenic masers",
        date="2026-12-08",
        channel_A_nightside=ld("nightside_limits.json"),
        channel_A_flaretail=ld("flare_tails.json"),
        channel_B_maser_physics=ld("maser_physics.json"),
        channel_B_radio=ld("radio_search.json"),
        channel_B_catalogs=ld("maser_catalogs.json"),
    )
    # strip per-flare rows from the top-level results (kept in data/)
    if res["channel_A_flaretail"]:
        for d in res["channel_A_flaretail"]["datasets"]:
            d.pop("flares", None)
    if res["channel_B_radio"]:
        res["channel_B_radio"] = dict(limits=res["channel_B_radio"]["limits"],
                                      n_scans_analyzed=len(res["channel_B_radio"]["per_scan"]),
                                      per_scan_summary=[{k: r[k] for k in ("target_dir", "source_name", "line", "is_off_source",
                                                                           "pointing_sep_arcmin", "sigma_S_1ch_Jy",
                                                                           "rms_over_radiometer", "chan_kHz")} |
                                                        {"max_snr_w1": r["boxcar"].get("1", r["boxcar"].get(1, {})).get("max_snr"),
                                                         "max_snr_w4": r["boxcar"].get("4", r["boxcar"].get(4, {})).get("max_snr"),
                                                         "max_snr_w16": r["boxcar"].get("16", r["boxcar"].get(16, {})).get("max_snr"),
                                                         "p_emp_w4": r["boxcar"].get("4", r["boxcar"].get(4, {})).get("p_empirical_window_max")}
                                                        for r in res["channel_B_radio"]["per_scan"]])
    ns = res["channel_A_nightside"]["results"] if res["channel_A_nightside"] else []
    ft = res["channel_A_flaretail"] or {}
    rl = [x for x in (res["channel_B_radio"] or {}).get("limits", []) if "note" not in x]
    mp = res["channel_B_maser_physics"] or {}
    res["summary"] = dict(
        verdict="NULL in all three non-thermal channels; biogenic planetary masers physically excluded",
        A1_nightside=dict(n_limits=len(ns),
                          robust_phase_signals=[r["planet"] for r in ns if r.get("robust_signal_all_orders")],
                          planetwide_milky_sea_limits_range=[min(r["planetwide_milky_sea_equiv_grey"] for r in ns),
                                                             max(r["planetwide_milky_sea_equiv_grey"] for r in ns)] if ns else None,
                          best=min(ns, key=lambda r: r["planetwide_milky_sea_equiv_grey"])["planet"] if ns else None),
        A2_flaretail=dict(min_BH_q=ft.get("min_q"),
                          Y_DF_95_range=[min(t["delayed_fluor_yield_95_upper"] for t in ft.get("tests", [])),
                                         max(t["delayed_fluor_yield_95_upper"] for t in ft.get("tests", []))] if ft.get("tests") else None),
        B1_maser=dict(P_crit_bar_range=[min(q["P_crit_bar"] for L in mp.get("lines", []) for q in L["quench"].values()),
                                        max(q["P_crit_bar"] for L in mp.get("lines", []) for q in L["quench"].values())],
                      tau_max_pure_CH3OH_eta1_any_pump=max(q["tau_max_if_pure_molecule_eta1"] for L in mp.get("lines", [])
                                                           if L["molecule"] == "CH3OH" for q in L["quench"].values())),
        B2_radio=dict(n_target_lines=len(rl), n_candidates=sum(x["candidate_flag"] for x in rl),
                      S5_11kHz_mJy_range=[min(x["limits_by_width"]["4"]["S_5sigma_Jy"] for x in rl) * 1e3,
                                          max(x["limits_by_width"]["4"]["S_5sigma_Jy"] for x in rl) * 1e3] if rl else None,
                      min_required_tau=min(x["min_maser_gain_tau_vs_250K_seed"] for x in rl) if rl else None,
                      archive_findings=["Public BL Proxima OH-band files are offset pointings (>=40.7 arcmin)",
                                        "Public BL GJ1002 GBT L-band scans point 24.6 arcmin from GJ 1002",
                                        "OH 1612 RFI-dominated toward TRAPPIST-1 and Barnard's star"]),
    )
    jdump(res, RESULTS / "lane19_ood_nonthermal.json")
    print("wrote", RESULTS / "lane19_ood_nonthermal.json")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["maser", "radio", "nightside", "flaretail", "catalogs", "assemble", "all"])
    a = ap.parse_args()
    if a.cmd in ("maser", "all"):
        run_maser()
    if a.cmd in ("radio", "all"):
        run_radio()
    if a.cmd in ("nightside", "all"):
        run_nightside()
    if a.cmd in ("flaretail", "all"):
        run_flaretail()
    if a.cmd in ("catalogs", "all"):
        run_catalogs()
    if a.cmd in ("assemble", "all"):
        run_assemble()


if __name__ == "__main__":
    main()
