#!/usr/bin/env python
"""Lane 8: forensic search for fossil-photosynthesis / biogenic stoichiometry in
metal-polluted white dwarfs.

Inputs (real, downloaded; see data/lane8_white_dwarfs/PROVENANCE.md):
  * PEWDD (Williams et al. 2024, A&A 691, A352) GitHub master (Mar 2026 update)
    data/lane8_white_dwarfs/pewdd_repo/PEWDD.csv
  * PEWDD VizieR copy J/A+A/691/A352 (provenance cross-check only)
  * PEWDD reference tables: mass_fractions.csv (Earth, BSE, core, Mars, CI, Halley, solar)
    and meteorite_database_Si.csv (1,226 meteorites; abiotic reference population)
  * literature_reference_compositions.csv (continental crust, Redfield biomass, water ice),
    values transcribed from the cited publications.

Outputs:
  results/lane8_wd_catalog.csv, results/lane8_wd_anomalies.json, figures/lane8_*.png
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import optimize, stats
from sklearn.covariance import MinCovDet
from sklearn.ensemble import IsolationForest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lane8_white_dwarfs"
RES = ROOT / "results"
FIG = ROOT / "figures"
RES.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)

RNG = np.random.default_rng(20261208)
N_MC = 4000

ELEMS = ["H", "C", "N", "O", "Na", "Mg", "Al", "Si", "P", "S", "K", "Ca", "Ti",
         "Cr", "Mn", "Fe", "Ni"]
AMASS = dict(H=1.008, He=4.0026, C=12.011, N=14.007, O=15.999, Na=22.990,
             Mg=24.305, Al=26.982, Si=28.086, P=30.974, S=32.06, K=39.098,
             Ca=40.078, Ti=47.867, Cr=51.996, Mn=54.938, Fe=55.845, Ni=58.693)
METALS_FIT = [e for e in ELEMS if e != "H"]
ERR_FLOOR = 0.10   # dex; PEWDD finds 0.1-0.2 dex inter-method scatter
ERR_DEFAULT = 0.20

# ------------------------------------------------------------------ loading

def load_pewdd() -> pd.DataFrame:
    d = pd.read_csv(DATA / "pewdd_repo" / "PEWDD.csv", low_memory=False)
    d = d.drop(columns=[c for c in d.columns if c.startswith("Unnamed")])
    return d


def parse_abund(d: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Return (value, err, upper-limit flag) frames indexed like d, columns=ELEMS.
    Values are log10 number ratios relative to the dominant atmospheric element."""
    val = pd.DataFrame(index=d.index, columns=ELEMS, dtype=float)
    err = val.copy()
    lim = pd.DataFrame(False, index=d.index, columns=ELEMS)
    for el in ELEMS:
        v = pd.to_numeric(d[f"log({el}/H(e))"], errors="coerce")
        e = pd.to_numeric(d[f"log({el}/H(e))e"], errors="coerce")
        is_lim = v.notna() & (e == -1.0)
        ee = e.where(~is_lim)
        ee = ee.where(ee > 0, np.nan).fillna(ERR_DEFAULT).clip(lower=ERR_FLOOR)
        val[el] = v
        err[el] = ee.where(v.notna())
        lim[el] = is_lim
    # For H-dominated atmospheres the H column is the reference, not a measurement.
    hmask = d["atmosphere"].eq("H")
    val.loc[hmask, "H"] = np.nan
    lim.loc[hmask, "H"] = False
    return val, err, lim


def norm_name(s: str) -> str:
    s = re.sub(r"\(.*?\)", "", str(s))
    s = re.sub(r"\b(Updated|Model \d+|Keck|HST)\b", "", s, flags=re.I)
    s = s.replace("−", "-").replace(" ", "").upper()
    return s


JNAME = re.compile(r"J(\d{2})(\d{2})(\d{2}(?:\.\d+)?)?\s*([+\-\u2212])(\d{2})(\d{2})(\d{2}(?:\.\d+)?)?")


def star_keys(d: pd.DataFrame) -> tuple[list[str], list[bool]]:
    """Friends-of-friends (10 arcsec) on PEWDD coordinates, except records whose J2000
    designation disagrees with the tabulated coordinates (crossmatch error) -> keyed by name."""
    from astropy.coordinates import SkyCoord
    import astropy.units as u
    import scipy.sparse as sp
    from scipy.sparse.csgraph import connected_components
    ra = pd.to_numeric(d["RA"], errors="coerce").values.copy()
    de = pd.to_numeric(d["Dec"], errors="coerce").values.copy()
    bad = np.zeros(len(d), bool)
    fixed: dict[int, tuple[float, float]] = {}
    for k, name in enumerate(d["Star"].astype(str)):
        m = JNAME.search(name)
        if not m or not np.isfinite(ra[k]):
            continue
        hh, mm, ss, sgn, dd, am, asec = m.groups()
        ra_n = 15 * (int(hh) + int(mm) / 60 + (float(ss) if ss else 30) / 3600)
        de_n = (int(dd) + int(am) / 60 + (float(asec) if asec else 30) / 3600) * (-1 if sgn in "-\u2212" else 1)
        tol_ra = (15 * 1.0 / 60) if not ss else 0.01      # deg; truncated names are coarse
        tol_de = (1.0 / 60) if not asec else 0.01
        dra = abs(((ra_n - ra[k]) + 180) % 360 - 180) * np.cos(np.radians(de_n))
        if dra > tol_ra or abs(de_n - de[k]) > tol_de:
            bad[k] = True
            if ss and asec:          # full-precision designation: trust the name's coordinates
                fixed[k] = (ra_n, de_n)
    for k, (r_, d_) in fixed.items():
        ra[k], de[k] = r_, d_
    good = (~bad | np.isin(np.arange(len(d)), list(fixed))) & np.isfinite(ra) & np.isfinite(de)
    keys = np.array(["NAME:" + norm_name(s) for s in d["Star"]], dtype=object)
    gi = np.where(good)[0]
    c = SkyCoord(ra[gi] * u.deg, de[gi] * u.deg)
    i1, i2, _, _ = c.search_around_sky(c, 10 * u.arcsec)
    A = sp.coo_matrix((np.ones(len(i1)), (i1, i2)), shape=(len(gi), len(gi)))
    _, lab = connected_components(A)
    keys[gi] = [f"POS:{l}" for l in lab]
    return keys.tolist(), bad.tolist()


def paper_year(p: str) -> int:
    m = re.search(r"(19|20)\d\d", str(p))
    return int(m.group(0)) if m else 0


# ------------------------------------------------------------------ references

# Transcribed literature compositions (wt% oxides / ppm) -> moles per 100 g
OXIDES = {"SiO2": ("Si", 1, 2), "TiO2": ("Ti", 1, 2), "Al2O3": ("Al", 2, 3), "FeOT": ("Fe", 1, 1),
          "MnO": ("Mn", 1, 1), "MgO": ("Mg", 1, 1), "CaO": ("Ca", 1, 1), "Na2O": ("Na", 2, 1),
          "K2O": ("K", 2, 1), "P2O5": ("P", 2, 5)}
CRUST = {
    # Rudnick & Gao (2003, Treatise on Geochemistry 3.01) Table 9/11; C = crustal carbon inventory
    # (~0.3 wt%, ~80% carbonate; Wedepohl 1995; Hayes & Waldbauer 2006), Fe3+/sum(Fe) ~ 0.3 assumed
    "Continental crust bulk (Rudnick & Gao 2003)": dict(
        SiO2=60.6, TiO2=0.72, Al2O3=15.9, FeOT=6.71, MnO=0.10, MgO=4.66, CaO=6.41, Na2O=3.07,
        K2O=1.81, P2O5=0.13, Cr_ppm=135, Ni_ppm=59, S_ppm=404, N_ppm=56, C_wt=0.3),
    "Upper continental crust (Rudnick & Gao 2003)": dict(
        SiO2=66.62, TiO2=0.64, Al2O3=15.40, FeOT=5.04, MnO=0.10, MgO=2.48, CaO=3.59, Na2O=3.27,
        K2O=2.80, P2O5=0.15, Cr_ppm=92, Ni_ppm=47, S_ppm=621, N_ppm=83, C_wt=0.3),
}
OXIDE_MASS = {"SiO2": 60.084, "TiO2": 79.866, "Al2O3": 101.961, "FeOT": 71.844, "MnO": 70.937,
              "MgO": 40.304, "CaO": 56.077, "Na2O": 61.979, "K2O": 94.196, "P2O5": 141.945}


def build_literature_refs() -> None:
    rows = []
    for name, c in CRUST.items():
        mol = {e: 0.0 for e in ELEMS}
        for ox, (el, ncat, nox) in OXIDES.items():
            m = c[ox] / OXIDE_MASS[ox]
            mol[el] += ncat * m
            if ox == "FeOT":
                mol["O"] += m * (0.7 * 1 + 0.3 * 1.5)
            else:
                mol["O"] += nox * m
        for el in ("Cr", "Ni", "S", "N"):
            mol[el] += c[f"{el}_ppm"] * 1e-4 / AMASS[el]
        mol["C"] += c["C_wt"] / AMASS["C"]
        mol["O"] += 0.8 * mol["C"] * 2          # carbonate CO2 component
        for el, v in mol.items():
            if v > 0:
                rows.append((name, el, v, "Rudnick & Gao 2003; C inventory Wedepohl 1995/Hayes & Waldbauer 2006"))
    # Redfield (1934/1963) C106 H263 O110 N16 P1 with Ho et al. (2003, J. Phycol. 39, 1145) trace extension
    for el, v in dict(C=106, H=263, O=110, N=16, P=1, S=1.3, K=1.7, Mg=0.56, Ca=0.5,
                      Fe=0.0075, Mn=0.0038).items():
        rows.append(("Redfield-Ho phytoplankton biomass", el, v, "Redfield 1963; Ho et al. 2003"))
    rows += [("Water ice", "H", 2, "H2O"), ("Water ice", "O", 1, "H2O")]
    # Abiotic N/C-bearing volatile end-members
    # Cometary ice, typical abundances per 100 H2O (Mumma & Charnley 2011, ARA&A 49, 471):
    # CO 5, CO2 12, CH3OH 2, H2CO 0.5, CH4 0.8, C2H6 0.5, NH3 0.7, HCN 0.2, H2S 1.5
    for el, v in dict(H=220.5, C=21.5, O=131.5, N=0.9, S=1.5).items():
        rows.append(("Cometary ice (Mumma & Charnley 2011)", el, v, "Mumma & Charnley 2011 typical ice"))
    # Chondritic insoluble organic matter, approx. C100 H72 N3.5 O20 S4 (Alexander et al. 2007, GCA 71, 4380)
    for el, v in dict(C=100, H=72, N=3.5, O=20, S=4).items():
        rows.append(("Chondritic IOM (Alexander et al. 2007)", el, v, "Alexander et al. 2007"))
    df = pd.DataFrame(rows, columns=["reference", "element", "mol", "source"])
    with open(DATA / "literature_reference_compositions.csv", "w") as fh:
        fh.write("# moles per 100 g (crust) or per formula unit (biomass, water); generated by scripts/lane8_white_dwarfs.py\n")
        df.to_csv(fh, index=False)


def reference_compositions() -> dict[str, dict[str, float]]:
    build_literature_refs()
    """Number abundances (mol per gram) for reference end-members."""
    mf = pd.read_csv(DATA / "pewdd_repo" / "mass_fractions.csv")
    refs: dict[str, dict[str, float]] = {}
    label = {"earth_bulk_mcdonough": "Bulk Earth (McDonough 2003)",
             "earth_silicate": "Bulk Silicate Earth",
             "earth_core": "Earth core",
             "mars_bulk": "Bulk Mars",
             "chondrites": "CI chondrite",
             "Halley": "Comet Halley dust+gas",
             "solar_lodders": "Solar (Lodders 2003)"}
    for _, r in mf.iterrows():
        if r["Names"] not in label:
            continue
        comp = {}
        for el in ELEMS:
            x = r.get(f"X_{el}")
            comp[el] = float(x) / AMASS[el] if pd.notna(x) and x > 0 else 0.0
        refs[label[r["Names"]]] = comp
    lit = pd.read_csv(DATA / "literature_reference_compositions.csv", comment="#")
    for name, g in lit.groupby("reference"):
        moles = {el: 0.0 for el in ELEMS}
        for _, r in g.iterrows():
            moles[r["element"]] = float(r["mol"])
        mass = sum(moles[e] * AMASS[e] for e in ELEMS)
        refs[name] = {e: moles[e] / mass for e in ELEMS}
    return refs


def log_ratio(comp: dict[str, float], el: str, ref: str = "Mg") -> float:
    a, b = comp.get(el, 0.0), comp.get(ref, 0.0)
    return np.log10(a / b) if a > 0 and b > 0 else np.nan


# ------------------------------------------------------------------ sinking times

def sinking_log_ratio_table(d: pd.DataFrame) -> pd.DataFrame:
    """log10(t_X / t_Mg) per record: published where available, otherwise
    median of the 3 nearest published records (same atmosphere, nearest Teff/logg)."""
    out = pd.DataFrame(index=d.index, columns=ELEMS, dtype=float)
    src = pd.Series("none", index=d.index)
    tmg = pd.to_numeric(d.get("Sinking_time_Mg"), errors="coerce")
    pub = pd.DataFrame(index=d.index, columns=ELEMS, dtype=float)
    for el in ELEMS:
        col = f"Sinking_time_{el}"
        if col in d:
            t = pd.to_numeric(d[col], errors="coerce")
            pub[el] = np.log10(t / tmg)
    pub["Mg"] = np.where(tmg.notna(), 0.0, np.nan)
    teff = pd.to_numeric(d["T_eff"], errors="coerce")
    logg = pd.to_numeric(d["logg"], errors="coerce").fillna(8.0)
    for i in d.index:
        atm = d.at[i, "atmosphere"]
        for el in ELEMS:
            if el == "H":
                continue
            if pd.notna(pub.at[i, el]):
                out.at[i, el] = pub.at[i, el]
                continue
            cand = pub.index[(d["atmosphere"] == atm) & pub[el].notna()]
            if len(cand) == 0 or pd.isna(teff[i]):
                continue
            dist = np.abs(teff[cand] - teff[i]) / 1000.0 + np.abs(logg[cand] - logg[i]) * 2
            near = dist.nsmallest(3).index
            out.at[i, el] = float(np.median(pub.loc[near, el]))
        if pub.loc[i].notna().sum() > 1:
            src[i] = "published"
        elif out.loc[i].notna().sum() > 1:
            src[i] = "interpolated(nearest-3 published, same atmosphere)"
    out["Mg"] = 0.0
    return out, src


# ------------------------------------------------------------------ chemistry

FILL_ELEMS = ["Ca", "Al", "Na"]


def lin_comp(logv: dict[str, float]) -> dict[str, float]:
    return {k: 10 ** v for k, v in logv.items() if np.isfinite(v)}


def oxygen_budget(n: dict[str, float]) -> dict[str, float]:
    """n: linear number abundances (same arbitrary normalisation).
    Returns O excess fractions under different Fe / volatile oxidation states."""
    base = (n.get("Mg", 0) + 2 * n.get("Si", 0) + n.get("Ca", 0) + 1.5 * n.get("Al", 0)
            + 0.5 * n.get("Na", 0) + 0.5 * n.get("K", 0) + 2 * n.get("Ti", 0)
            + 1.5 * n.get("Cr", 0) + n.get("Mn", 0))
    fe = n.get("Fe", 0)
    vol = 2 * n.get("C", 0) + 3 * n.get("S", 0)      # CO2/carbonate + SO3/sulfate
    O = n["O"]
    return {
        "fexc_Femetal": (O - base) / O,
        "fexc_FeO": (O - base - fe) / O,
        "fexc_Fe2O3": (O - base - 1.5 * fe) / O,
        "fexc_Fe2O3_carb_sulf": (O - base - 1.5 * fe - vol) / O,
    }


def delta_iw(n: dict[str, float], ni_fe_default: float) -> float:
    """Doyle et al. (2019) oxygen-fugacity estimate, ideal mixing.
    O assigned to MgO, SiO2, CaO, AlO1.5 (+Na2O if measured) first; remainder -> FeO;
    leftover Fe is metal alloyed with Ni.  Returns +inf if all Fe oxidised (O excess),
    -inf if no O left for FeO."""
    O_rem = n["O"] - (n.get("Mg", 0) + 2 * n.get("Si", 0) + n.get("Ca", 0)
                      + 1.5 * n.get("Al", 0) + 0.5 * n.get("Na", 0))
    fe = n["Fe"]
    if O_rem <= 0:
        return -np.inf
    nfeo = min(O_rem, fe)
    fe_met = fe - nfeo
    if fe_met <= 1e-12 * fe:
        return np.inf
    ni = n.get("Ni", ni_fe_default * fe)
    x_feo = nfeo / (n.get("Mg", 0) + n.get("Si", 0) + n.get("Ca", 0) + n.get("Al", 0) + nfeo)
    x_fe = fe_met / (fe_met + ni)
    return 2 * np.log10(x_feo / x_fe)


# ------------------------------------------------------------------ mixing model

def model_logratios(frac: np.ndarray, members: list[dict[str, float]], els: list[str]) -> np.ndarray:
    tot = {e: sum(f * m.get(e, 0.0) for f, m in zip(frac, members)) for e in els + ["Mg"]}
    mg = max(tot["Mg"], 1e-300)
    return np.array([np.log10(max(tot[e], 1e-300) / mg) for e in els])


def fit_mixture(obs: np.ndarray, sig: np.ndarray, lims: np.ndarray, els: list[str],
                members: list[dict[str, float]], n_start: int = 12) -> tuple[float, np.ndarray]:
    k = len(members)

    def chi2(z):
        f = np.exp(z - z.max()); f /= f.sum()
        m = model_logratios(f, members, els)
        r = (m - obs) / sig
        r = np.where(lims, np.clip(r, 0, None), r)   # upper limits: penalise only if model > limit
        return float(np.sum(r ** 2))

    best = (np.inf, None)
    for s in range(n_start):
        z0 = RNG.normal(0, 2, k)
        res = optimize.minimize(chi2, z0, method="Nelder-Mead",
                                options=dict(maxiter=4000, xatol=1e-4, fatol=1e-6))
        if res.fun < best[0]:
            f = np.exp(res.x - res.x.max()); f /= f.sum()
            best = (res.fun, f)
    return best


# ------------------------------------------------------------------ main

def main() -> None:
    d = load_pewdd()
    val, err, lim = parse_abund(d)
    det = val.notna() & ~lim
    refs = reference_compositions()
    ci = refs["CI chondrite"]
    ni_fe_ci = ci["Ni"] / ci["Fe"]

    # star identity / de-duplication (PEWDD Gaia IDs/coords contain some crossmatch errors,
    # e.g. SDSS J2245+2748 carries the coordinates of SDSS J0908+5136)
    d["star_key"], d["coord_name_mismatch"] = star_keys(d)
    d["year"] = d["Paper"].map(paper_year)
    core = det["O"] & det["Mg"] & det["Si"] & det["Fe"]
    bio_n = det[["C", "N", "P", "S"]].sum(axis=1)
    d["n_detected_metals"] = det[METALS_FIT].sum(axis=1)
    score = core * 100 + d["n_detected_metals"] * 2 + d["year"] / 1e4
    d["is_primary"] = False
    d.loc[score.groupby(d["star_key"]).idxmax().values, "is_primary"] = True

    tsr, tsrc = sinking_log_ratio_table(d)
    d["sinking_source"] = tsrc

    # ---- per-record computations
    rows = []
    for i in d.index:
        row = {"record_index": i, "star": d.at[i, "Star"], "paper": d.at[i, "Paper"],
               "star_key": d.at[i, "star_key"], "coord_name_mismatch": bool(d.at[i, "coord_name_mismatch"]), "is_primary": bool(d.at[i, "is_primary"]),
               "atmosphere": d.at[i, "atmosphere"], "Teff": d.at[i, "T_eff"],
               "logg": d.at[i, "logg"], "infrared_excess": d.at[i, "infrared_excess"],
               "gas_disk": d.at[i, "gas_component"], "sinking_source": d.at[i, "sinking_source"],
               "n_detected_metals": int(d.at[i, "n_detected_metals"])}
        for el in ELEMS:
            row[f"log_{el}"] = val.at[i, el]
            row[f"err_{el}"] = err.at[i, el] if det.at[i, el] else np.nan
            row[f"ulim_{el}"] = bool(lim.at[i, el])
        for el in ["O", "Si", "Fe", "Ca", "Al", "C", "N", "P", "S", "Mn", "Na"]:
            if det.at[i, el] and det.at[i, "Mg"]:
                row[f"log_{el}_Mg_obs"] = val.at[i, el] - val.at[i, "Mg"]
        row["has_core_OMgSiFe"] = bool(core[i])
        row["n_biogenic_CNPS"] = int(bio_n[i])
        rows.append(row)
    cat = pd.DataFrame(rows).set_index("record_index")
    # hot DAs: photospheric metals supported by radiative levitation (Chayer et al. 1995;
    # Koester et al. 2014) -> ratios do not trace the accreted body
    cat["radiative_levitation_regime"] = (cat["atmosphere"] == "H") & (pd.to_numeric(cat["Teff"], errors="coerce") >= 25000)

    # ---- oxygen budget, ΔIW, water test: Monte Carlo on every core record, two phases
    ox_rows = {}
    for i in d.index[core]:
        filled = []
        for phase in ("buildup", "steady"):
            if phase == "steady" and tsr.loc[i, ["O", "Si", "Fe"]].isna().any():
                continue
            mu, sg, lm = {}, {}, {}
            for el in METALS_FIT:
                if pd.isna(val.at[i, el]):
                    continue
                corr = 0.0
                if phase == "steady":
                    if pd.isna(tsr.at[i, el]):
                        continue
                    corr = -tsr.at[i, el]     # (X/Mg)_acc = (X/Mg)_obs * t_Mg/t_X
                mu[el] = val.at[i, el] + corr
                sg[el] = err.at[i, el] if det.at[i, el] else np.nan
                lm[el] = bool(lim.at[i, el])
            # fill missing rock-forming minors with CI ratios (capped by upper limits)
            fills = {}
            if "Ca" not in mu or lm.get("Ca"):
                fills["Ca"] = mu["Mg"] + log_ratio(ci, "Ca")
            if "Al" not in mu or lm.get("Al"):
                base = (mu["Ca"] if ("Ca" in mu and not lm.get("Ca")) else mu["Mg"] + log_ratio(ci, "Ca"))
                fills["Al"] = base + np.log10(ci["Al"] / ci["Ca"])
            if "Na" not in mu or lm.get("Na"):
                fills["Na"] = mu["Mg"] + log_ratio(ci, "Na")
            for el, v in fills.items():
                if lm.get(el):
                    v = min(v, mu[el])
                mu[el], sg[el], lm[el] = v, 0.15, False
                if phase == "buildup":
                    filled.append(el)
            use = [el for el in mu if not lm[el]]
            draws = {el: mu[el] + RNG.normal(0, sg[el], N_MC) for el in use}
            fx = {k: np.empty(N_MC) for k in ("fexc_Femetal", "fexc_FeO", "fexc_Fe2O3", "fexc_Fe2O3_carb_sulf")}
            diw = np.empty(N_MC)
            for t in range(N_MC):
                n = {el: 10 ** draws[el][t] for el in use}
                ob = oxygen_budget(n)
                for k in fx:
                    fx[k][t] = ob[k]
                diw[t] = delta_iw(n, ni_fe_ci)
            n0 = {el: 10 ** mu[el] for el in use}
            ob0 = oxygen_budget(n0)
            r = {f"{phase}_{k}": ob0[k] for k in ob0}
            for k, arr in fx.items():
                r[f"{phase}_{k}_p16"], r[f"{phase}_{k}_p84"] = np.percentile(arr, [16, 84])
                r[f"{phase}_P({k}>0)"] = float(np.mean(arr > 0))
            r[f"{phase}_dIW"] = delta_iw(n0, ni_fe_ci)
            r[f"{phase}_dIW_p16"], r[f"{phase}_dIW_p50"], r[f"{phase}_dIW_p84"] = np.percentile(diw, [16, 50, 84])
            r[f"{phase}_P(fully_oxidised)"] = float(np.mean(np.isposinf(diw)))
            r[f"{phase}_P(O_deficient)"] = float(np.mean(np.isneginf(diw)))
            fin = diw[np.isfinite(diw)]
            r[f"{phase}_P(dIW_finite)"] = float(fin.size / N_MC)
            if fin.size >= 50:
                r[f"{phase}_dIW_finite_draws_p16"], r[f"{phase}_dIW_finite_draws_p50"], r[f"{phase}_dIW_finite_draws_p84"] = np.percentile(fin, [16, 50, 84])
            # water test (He atmospheres only; H never sinks, so all H from the current event remains)
            if d.at[i, "atmosphere"] == "He" and pd.notna(val.at[i, "H"]):
                # excess O currently in the convection zone, in O/He units
                O_exc_abs = max(ob0["fexc_FeO"], 0) * 10 ** val.at[i, "O"]
                H_obs = 10 ** val.at[i, "H"]
                r[f"{phase}_H_obs_over_H_needed_water"] = (H_obs / (2 * O_exc_abs)) if O_exc_abs > 0 else np.inf
                r[f"{phase}_H_is_upper_limit"] = bool(lim.at[i, "H"])
            ox_rows.setdefault(i, {}).update(r)
        ox_rows.setdefault(i, {})["filled_with_CI"] = ",".join(filled)
    ox = pd.DataFrame.from_dict(ox_rows, orient="index")
    cat = cat.join(ox)

    # ---- declining-phase confounder: time (in units of t_O) after accretion stops that would
    # manufacture the observed FeO-basis O excess from an O-neutral body
    decl = {}
    for i in ox.index:
        if pd.isna(tsr.at[i, "O"]) or pd.isna(tsr.at[i, "Fe"]):
            continue
        base_exc = cat.at[i, "steady_fexc_FeO"] if "steady_fexc_FeO" in cat and pd.notna(cat.at[i, "steady_fexc_FeO"]) else np.nan
        if not np.isfinite(base_exc) or base_exc <= 0:
            continue
        # in decline, log(X)_obs = log(X)_ss - t/(tX ln10); find t (units of t_O) zeroing the excess
        def exc_at(tau):
            n = {}
            for el in METALS_FIT:
                if det.at[i, el] or el in ("Ca", "Al", "Na"):
                    if pd.isna(tsr.at[i, el]) or pd.isna(val.at[i, el]) and el not in ("Ca", "Al", "Na"):
                        continue
                    v = val.at[i, el] if pd.notna(val.at[i, el]) and det.at[i, el] else val.at[i, "Mg"] + log_ratio(ci, el)
                    # undo decline: true SS composition = obs + tau * t_O/(t_X ln10), relative scale
                    tx_over_tO = 10 ** (tsr.at[i, el] - tsr.at[i, "O"])
                    n[el] = 10 ** (v - tsr.at[i, el] + tau / tx_over_tO / np.log(10))
            return oxygen_budget(n)["fexc_FeO"]
        try:
            tau = optimize.brentq(exc_at, 0, 20) if exc_at(20) < 0 else np.inf
        except Exception:
            tau = np.nan
        decl[i] = tau
    cat["declining_tau_to_erase_Oexcess_in_tO"] = pd.Series(decl)

    # ---- end-member mixing fits (abiotic vs abiotic+biomass)
    abiotic_names = ["CI chondrite", "Bulk Silicate Earth", "Earth core",
                     "Continental crust bulk (Rudnick & Gao 2003)", "Comet Halley dust+gas", "Water ice",
                     "Cometary ice (Mumma & Charnley 2011)", "Chondritic IOM (Alexander et al. 2007)"]
    bio_name = "Redfield-Ho phytoplankton biomass"
    ab_m = [refs[n] for n in abiotic_names]
    mix = {}
    fit_idx = [i for i in d.index[core] if d.at[i, "is_primary"]]
    for i in fit_idx:
        els = [e for e in METALS_FIT if e != "Mg" and pd.notna(val.at[i, e])]
        obs = np.array([val.at[i, e] - val.at[i, "Mg"] for e in els])
        sig = np.array([np.hypot(err.at[i, e] if det.at[i, e] else 0.0, err.at[i, "Mg"]) for e in els])
        sig = np.hypot(sig, 0.05)
        lims = np.array([bool(lim.at[i, e]) for e in els])
        c_ab, f_ab = fit_mixture(obs, sig, lims, els, ab_m)
        c_bio, f_bio = fit_mixture(obs, sig, lims, els, ab_m + [refs[bio_name]])
        ndet = int((~lims).sum())
        mix[i] = {"mix_n_ratios": ndet, "mix_chi2_abiotic": c_ab,
                  "mix_chi2nu_abiotic": c_ab / max(ndet - (len(ab_m) - 1), 1),
                  "mix_chi2_with_biomass": c_bio, "mix_delta_chi2_biomass": c_ab - c_bio,
                  "mix_biomass_mass_frac": f_bio[-1],
                  **{f"mixfrac_{n.split(' (')[0].replace(' ', '_')}": f for n, f in zip(abiotic_names, f_ab)}}
    cat = cat.join(pd.DataFrame.from_dict(mix, orient="index"))
    # spread of the O excess across all records (papers / model variants) of the same star
    g = cat.groupby("star_key")["buildup_fexc_FeO"]
    cat["star_fexc_FeO_min_all_records"] = g.transform("min")
    cat["star_fexc_FeO_max_all_records"] = g.transform("max")
    cat["star_n_Obudget_records"] = g.transform("count")
    # unmeasured carbon: C/O needed for CO2 to absorb the O beyond Fe2O3
    need = cat["buildup_fexc_Fe2O3"].clip(lower=0) / 2
    cat["C_over_O_needed_as_CO2"] = need.where(cat["has_core_OMgSiFe"])
    cat["C_over_O_observed_or_limit"] = 10 ** (cat["log_C"] - cat["log_O"])

    # ---- biogenic stoichiometry index: nutrient ratios vs Redfield and abiotic references
    nut_pairs = [("C", "P"), ("N", "P"), ("C", "N"), ("S", "P"), ("C", "S"), ("N", "S"),
                 ("C", "O"), ("N", "O"), ("P", "O"), ("S", "O"), ("C", "Mg"), ("N", "Mg"),
                 ("P", "Mg"), ("S", "Mg"), ("Mn", "Fe")]
    ref_set = {k: refs[k] for k in ["CI chondrite", "Bulk Silicate Earth",
               "Cometary ice (Mumma & Charnley 2011)", "Chondritic IOM (Alexander et al. 2007)",
               "Continental crust bulk (Rudnick & Gao 2003)", "Comet Halley dust+gas",
               "Bulk Earth (McDonough 2003)", "Solar (Lodders 2003)", bio_name]}
    bio_rows = {}
    for i in d.index[(bio_n >= 2)]:
        pairs = [(a, b) for a, b in nut_pairs if pd.notna(val.at[i, a]) and det.at[i, b]
                 and (det.at[i, a] or lim.at[i, a])]
        pairs = [p for p in pairs if det.at[i, p[0]] or True]
        if not any(det.at[i, a] for a, _ in pairs):
            continue
        chis = {}
        for rn, rc in ref_set.items():
            c = 0.0; n_used = 0
            for a, b in pairs:
                m = log_ratio(rc, a, b)
                if not np.isfinite(m):
                    continue
                o = val.at[i, a] - val.at[i, b]
                s = np.hypot(err.at[i, a] if det.at[i, a] else 0.0, err.at[i, b])
                r = (m - o) / s
                if lim.at[i, a]:
                    r = max(r, 0.0)
                c += r * r; n_used += 1
            chis[rn] = c / max(n_used, 1)
        abi = {k: v for k, v in chis.items() if k != bio_name}
        best_abi = min(abi, key=abi.get)
        bio_rows[i] = {"bio_pairs_used": ";".join(f"{a}/{b}" for a, b in pairs),
                       "bio_chi2nu_redfield": chis[bio_name],
                       "bio_best_abiotic_ref": best_abi,
                       "bio_chi2nu_best_abiotic": abi[best_abi],
                       "bio_redfield_preference": abi[best_abi] - chis[bio_name],
                       **{f"bio_chi2nu[{k}]": v for k, v in chis.items()}}
    cat = cat.join(pd.DataFrame.from_dict(bio_rows, orient="index"))

    # ---- multivariate outliers: log(O,Si,Fe,Ca / Mg)
    feats = ["O", "Si", "Fe", "Ca"]
    sel = [i for i in d.index if d.at[i, "is_primary"] and all(det.at[i, e] for e in feats + ["Mg"])]
    X = np.array([[val.at[i, e] - val.at[i, "Mg"] for e in feats] for i in sel])
    met = pd.read_csv(DATA / "pewdd_repo" / "meteorite_database_Si.csv")
    met = met[~met["Class"].isin(["SOLAR_L", "SOLAR_A", "EARTH_C"])]
    mcols = [f"[{e}/Si]" for e in feats + ["Mg"]]
    met = met.dropna(subset=mcols)
    M = np.column_stack([met[f"[{e}/Si]"] - met["[Mg/Si]"] for e in feats])
    mcd = MinCovDet(random_state=0).fit(M)
    out = {}
    for row_i, i in enumerate(sel):
        s = np.array([err.at[i, e] for e in feats]); smg = err.at[i, "Mg"]
        cov_meas = np.diag(s ** 2) + smg ** 2
        cov = mcd.covariance_ + cov_meas
        dv = X[row_i] - mcd.location_
        d2 = float(dv @ np.linalg.solve(cov, dv))
        out[i] = {"maha_D2_vs_meteorites": d2,
                  "maha_p_vs_meteorites": float(stats.chi2.sf(d2, len(feats))),
                  **{f"maha_contrib_{e}": float(dv[k] / np.sqrt(cov[k, k])) for k, e in enumerate(feats)}}
    wd_mcd = MinCovDet(random_state=0, support_fraction=0.75).fit(X)
    d2wd = wd_mcd.mahalanobis(X)
    iso = IsolationForest(n_estimators=2000, random_state=0, contamination="auto").fit(X)
    iso_s = -iso.score_samples(X)
    for row_i, i in enumerate(sel):
        out[i]["maha_D2_vs_WD_population"] = float(d2wd[row_i])
        out[i]["isoforest_anomaly_score"] = float(iso_s[row_i])
    cat = cat.join(pd.DataFrame.from_dict(out, orient="index"))
    n_meteorites = len(M)

    # reference ΔIW / O-excess (validation of the method on known bodies)
    ref_checks = {}
    for rn in ["Bulk Earth (McDonough 2003)", "Bulk Mars", "CI chondrite", "Bulk Silicate Earth",
               "Continental crust bulk (Rudnick & Gao 2003)", "Upper continental crust (Rudnick & Gao 2003)"]:
        rc = refs[rn]
        nn = {e: v for e, v in rc.items() if v > 0}
        ob = oxygen_budget(nn)
        ref_checks[rn] = {"fexc_FeO": ob["fexc_FeO"], "fexc_Fe2O3": ob["fexc_Fe2O3"],
                          "dIW": delta_iw(nn, ni_fe_ci),
                          "log_O_Mg": log_ratio(rc, "O"), "log_Fe_Mg": log_ratio(rc, "Fe"),
                          "log_Si_Mg": log_ratio(rc, "Si"), "log_Ca_Mg": log_ratio(rc, "Ca")}

    # ---- detectability of a photosynthetic signal (order-of-magnitude, literature inputs)
    det_calc = detectability(cat)

    # ---- save catalogue
    cat = cat.sort_values(["is_primary", "has_core_OMgSiFe", "n_detected_metals"], ascending=False)
    cat.to_csv(RES / "lane8_wd_catalog.csv", float_format="%.5g")

    summary = summarise(d, cat, det, core, bio_n, ref_checks, det_calc, n_meteorites, abiotic_names)
    with open(RES / "lane8_wd_anomalies.json", "w") as fh:
        json.dump(sanitize(summary), fh, indent=2)
    make_figures(cat, refs, met)
    print(json.dumps(summary["headline"], indent=2, default=str))


def sanitize(o):
    if isinstance(o, dict):
        return {str(k): sanitize(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [sanitize(v) for v in o]
    if isinstance(o, (np.bool_, bool)):
        return bool(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (float, np.floating)):
        if np.isnan(o):
            return None
        if np.isinf(o):
            return "+inf" if o > 0 else "-inf"
        return float(o)
    return o


def detectability(cat: pd.DataFrame) -> dict:
    # Inputs (order of magnitude; see report for citations)
    cc_mass_g = 2.2e25            # continental crust (Rudnick & Gao 2003)
    bse_mass_g = 4.0e27
    earth_mass_g = 5.97e27
    O_frac = {"crust": 0.47, "bse": 0.44, "earth": 0.297}
    o2_net_mol = (1e21, 5e21)     # cumulative O2-equivalent oxidising power stored in Fe3+, sulfate,
                                  # atmosphere from organic-C burial (Hayes & Waldbauer 2006; Catling & Zahnle 2020)
    biomass_molC = 5.5e17 / 12.011  # 550 Gt C living biomass (Bar-On et al. 2018)
    crust_P_mol = cc_mass_g * 0.0013 * 2 / 141.94
    res = {}
    for k, mass in (("crust", cc_mass_g), ("bse", bse_mass_g), ("earth", earth_mass_g)):
        Omol = mass * O_frac[k] / 15.999
        lo, hi = (2 * o2_net_mol[0] / Omol, 2 * o2_net_mol[1] / Omol)
        res[f"fractional_O_excess_if_fragment_is_{k}"] = [lo, hi]
        res[f"dex_O_shift_if_fragment_is_{k}"] = [np.log10(1 + lo), np.log10(1 + hi)]
    res["living_biomass_P_over_crustal_P"] = biomass_molC / 106 / crust_P_mol
    e = cat.loc[cat["has_core_OMgSiFe"] & cat["is_primary"], "err_O"].dropna()
    res["median_O_error_dex_in_sample"] = float(e.median())
    w = cat.loc[cat["has_core_OMgSiFe"] & cat["is_primary"], ["buildup_fexc_FeO_p16", "buildup_fexc_FeO_p84"]].dropna()
    res["median_1sigma_width_of_O_excess_fraction"] = float(((w.iloc[:, 1] - w.iloc[:, 0]) / 2).median())
    res["signal_to_noise_best_case_crust"] = res["fractional_O_excess_if_fragment_is_crust"][1] / res["median_1sigma_width_of_O_excess_fraction"]
    return res


def summarise(d, cat, det, core, bio_n, ref_checks, det_calc, n_meteorites, abiotic_names) -> dict:
    prim = cat[cat["is_primary"]]
    pc = prim[prim["has_core_OMgSiFe"]].copy()

    def rec(i, extra):
        r = cat.loc[i]
        base = {"star": r["star"], "paper": r["paper"], "atmosphere": r["atmosphere"],
                "Teff": r["Teff"], "sinking_source": r["sinking_source"]}
        base.update({k: (None if pd.isna(r.get(k)) else (float(r[k]) if isinstance(r[k], (int, float, np.floating)) else r[k]))
                     for k in extra if k in r.index})
        return base

    ox_cols = ["buildup_fexc_FeO", "buildup_fexc_FeO_p16", "buildup_fexc_FeO_p84", "buildup_P(fexc_FeO>0)",
               "buildup_fexc_Fe2O3", "buildup_P(fexc_Fe2O3>0)", "buildup_P(fexc_Fe2O3_carb_sulf>0)",
               "steady_fexc_FeO", "steady_P(fexc_FeO>0)", "steady_P(fexc_Fe2O3>0)",
               "buildup_dIW_p16", "buildup_dIW_p50", "buildup_dIW_p84", "buildup_P(fully_oxidised)",
               "steady_dIW_p50", "steady_P(fully_oxidised)",
               "buildup_H_obs_over_H_needed_water", "steady_H_obs_over_H_needed_water", "buildup_H_is_upper_limit",
               "C_over_O_needed_as_CO2", "C_over_O_observed_or_limit", "star_fexc_FeO_min_all_records",
               "star_fexc_FeO_max_all_records", "star_n_Obudget_records",
               "declining_tau_to_erase_Oexcess_in_tO", "filled_with_CI",
               "log_C_Mg_obs", "log_N_Mg_obs", "mix_chi2nu_abiotic", "mix_delta_chi2_biomass",
               "mix_biomass_mass_frac", "mixfrac_Water_ice", "mixfrac_Continental_crust_bulk",
               "mixfrac_Earth_core", "mixfrac_CI_chondrite", "mixfrac_Bulk_Silicate_Earth"]
    # rank oxygen excess: require both regimes where available; use the lower of the two probabilities
    pc["P_FeO_robust"] = pc[["buildup_P(fexc_FeO>0)", "steady_P(fexc_FeO>0)"]].min(axis=1)
    pc["P_Fe2O3_robust"] = pc[["buildup_P(fexc_Fe2O3>0)", "steady_P(fexc_Fe2O3>0)"]].min(axis=1)
    top_ox = pc.sort_values(["P_Fe2O3_robust", "P_FeO_robust", "buildup_fexc_FeO"], ascending=False).head(15)

    def verdict(r):
        notes = []
        h = r.get("buildup_H_obs_over_H_needed_water")
        if r["atmosphere"] == "He" and pd.notna(h):
            if r.get("buildup_H_is_upper_limit"):
                notes.append("H only an upper limit: water ice cannot supply the excess O unless H below limit suffices"
                             if h < 1 else "H upper limit permits enough H for water")
            else:
                notes.append("enough H in convection zone to carry excess O as H2O (water-ice accretion viable)"
                             if h >= 1 else f"H deficit: observed H is {h:.2g}x that needed for H2O -> 'dry' oxidation or abundance systematics")
        elif r["atmosphere"] == "H":
            notes.append("H-atmosphere: H inventory cannot test water; volatile C/N used instead")
        cneed = r.get("C_over_O_needed_as_CO2")
        if pd.notna(cneed) and cneed > 0:
            cobs = r.get("C_over_O_observed_or_limit")
            if pd.isna(cobs):
                notes.append(f"C unmeasured: CO2/CO-rich ice with C/O>={cneed:.2f} could hold the excess O without H")
            elif r.get("ulim_C") and cobs < cneed:
                notes.append(f"C upper limit (C/O<{cobs:.2g}) excludes CO2 as the O host")
            elif not r.get("ulim_C") and cobs >= cneed:
                notes.append(f"measured C/O={cobs:.2g} suffices to hold the excess as CO2")
        lo_, hi_, nrec = r.get("star_fexc_FeO_min_all_records"), r.get("star_fexc_FeO_max_all_records"), r.get("star_n_Obudget_records")
        if pd.notna(nrec) and nrec > 1:
            notes.append(f"O excess across {int(nrec)} records/models of this star: {lo_:.2f} to {hi_:.2f}")
        tau = r.get("declining_tau_to_erase_Oexcess_in_tO")
        if pd.notna(tau) and np.isfinite(tau):
            notes.append(f"a declining phase of only {tau:.2f} O-sinking times would manufacture this excess")
        if pd.notna(r.get("steady_P(fexc_FeO>0)")) and r["steady_P(fexc_FeO>0)"] < 0.84 <= r.get("buildup_P(fexc_FeO>0)", 0):
            notes.append("excess vanishes under steady-state sinking correction")
        if pd.notna(r.get("mixfrac_Water_ice")) and r["mixfrac_Water_ice"] > 0.05:
            notes.append(f"best abiotic mixture needs {100*r['mixfrac_Water_ice']:.0f}% water by mass")
        return notes

    top_ox_list = []
    for i, r in top_ox.iterrows():
        e = rec(i, ox_cols + ["P_FeO_robust", "P_Fe2O3_robust"])
        e["P_FeO_robust"] = float(r["P_FeO_robust"]) if pd.notna(r["P_FeO_robust"]) else None
        e["P_Fe2O3_robust"] = float(r["P_Fe2O3_robust"]) if pd.notna(r["P_Fe2O3_robust"]) else None
        e["abiotic_confounder_notes"] = verdict(r)
        top_ox_list.append(e)

    # ΔIW: hyper-oxidised = median above Earth mantle reference
    earth_diw = ref_checks["Bulk Earth (McDonough 2003)"]["dIW"]
    finite = pc[np.isfinite(pc["buildup_dIW_p50"].astype(float))]
    diw_rank = pc.assign(_k=pc["buildup_dIW_p50"].astype(float)).sort_values("_k", ascending=False).head(15)
    diw_list = [rec(i, ["buildup_dIW_p16", "buildup_dIW_p50", "buildup_dIW_p84", "buildup_P(fully_oxidised)",
                        "buildup_P(O_deficient)", "buildup_P(dIW_finite)", "buildup_dIW_finite_draws_p16",
                        "buildup_dIW_finite_draws_p50", "buildup_dIW_finite_draws_p84",
                        "steady_dIW_p50", "steady_P(fully_oxidised)", "buildup_H_obs_over_H_needed_water",
                        "buildup_H_is_upper_limit"]) for i in diw_rank.index]
    for e, (i, r) in zip(diw_list, diw_rank.iterrows()):
        e["abiotic_confounder_notes"] = verdict(r)

    bio_all = cat[cat["bio_redfield_preference"].notna() & cat["is_primary"]]
    bio = bio_all[~bio_all["radiative_levitation_regime"].astype(bool)]
    bio_lev = bio_all[bio_all["radiative_levitation_regime"].astype(bool)]
    bio_rank = bio.sort_values("bio_redfield_preference", ascending=False)
    bio_list = [rec(i, ["bio_pairs_used", "bio_chi2nu_redfield", "bio_best_abiotic_ref",
                        "bio_chi2nu_best_abiotic", "bio_redfield_preference", "log_C", "log_N", "log_P",
                        "log_S", "ulim_C", "ulim_N", "ulim_P", "ulim_S"]) for i in bio_rank.index]

    mah = prim[prim["maha_D2_vs_meteorites"].notna()].sort_values("maha_D2_vs_meteorites", ascending=False)
    n_maha = len(mah)
    mah_list = [rec(i, ["maha_D2_vs_meteorites", "maha_p_vs_meteorites", "maha_contrib_O", "maha_contrib_Si",
                        "maha_contrib_Fe", "maha_contrib_Ca", "maha_D2_vs_WD_population",
                        "isoforest_anomaly_score", "buildup_fexc_FeO", "mix_chi2nu_abiotic"]) for i in mah.head(12).index]
    for e in mah_list:
        e["bonferroni_significant_p<0.05"] = bool(e["maha_p_vs_meteorites"] is not None and e["maha_p_vs_meteorites"] < 0.05 / n_maha)
    iso_list = [rec(i, ["isoforest_anomaly_score", "maha_D2_vs_WD_population", "maha_D2_vs_meteorites",
                        "maha_contrib_O", "maha_contrib_Fe", "maha_contrib_Ca", "maha_contrib_Si"])
                for i in prim.sort_values("isoforest_anomaly_score", ascending=False).head(8).index
                if pd.notna(cat.at[i, "isoforest_anomaly_score"])]

    mix = pc[pc["mix_delta_chi2_biomass"].notna()]
    # likelihood-ratio: 1 extra free fraction -> Δχ² > 3.84 at 95% (and >9 at 3σ)
    mix_bio = mix.sort_values("mix_delta_chi2_biomass", ascending=False)
    mix_list = [rec(i, ["mix_n_ratios", "mix_chi2_abiotic", "mix_chi2nu_abiotic", "mix_chi2_with_biomass",
                        "mix_delta_chi2_biomass", "mix_biomass_mass_frac", "mixfrac_CI_chondrite",
                        "mixfrac_Bulk_Silicate_Earth", "mixfrac_Earth_core", "mixfrac_Continental_crust_bulk",
                        "mixfrac_Comet_Halley_dust+gas", "mixfrac_Water_ice", "mixfrac_Cometary_ice",
                        "mixfrac_Chondritic_IOM"]) for i in mix_bio.head(10).index]

    n_he_h = int(((pc["atmosphere"] == "He") & pc["buildup_H_obs_over_H_needed_water"].notna()).sum())
    exc95 = pc[pc["P_FeO_robust"] >= 0.95]
    dry = exc95[(exc95["atmosphere"] == "He") & (exc95["buildup_H_obs_over_H_needed_water"] < 1)]
    wet = exc95[(exc95["atmosphere"] == "He") & (exc95["buildup_H_obs_over_H_needed_water"] >= 1)]

    headline = {
        "pewdd_records": int(len(d)),
        "unique_white_dwarfs_in_catalog": int(d["star_key"].nunique()),
        "pewdd_records_with_coordinate_vs_designation_mismatch": int(d["coord_name_mismatch"].sum()),
        "unique_WDs_with_detected_O": int(d.loc[det["O"], "star_key"].nunique()),
        "unique_WDs_with_O_Mg_Si_Fe (full oxygen budget)": int(d.loc[core, "star_key"].nunique()),
        "records_with_O_Mg_Si_Fe": int(core.sum()),
        "unique_WDs_with_>=2_of_CNPS_detected": int(d.loc[(det[["C", "N", "P", "S"]].sum(axis=1) >= 2), "star_key"].nunique()),
        "WDs_with_C_N_and_P_all_detected": sorted(d.loc[det["C"] & det["N"] & det["P"], "Star"].unique().tolist()),
        "meteorites_in_abiotic_reference_population": int(n_meteorites),
        "n_primary_core_WDs_with_FeO_basis_O_excess_P>=0.95_both_regimes": int(len(exc95)),
        "of_which_He_atm_with_enough_H_for_water": wet["star"].tolist(),
        "of_which_He_atm_H_deficient(dry_O_excess)": dry["star"].tolist(),
        "n_core_WDs_needing_O_beyond_Fe2O3_P>=0.95": int((pc["P_Fe2O3_robust"] >= 0.95).sum()),
        "dIW_n_core_WDs_mostly_fully_oxidised(P>0.5, no metal left)": int((pc["buildup_P(fully_oxidised)"] > 0.5).sum()),
        "dIW_n_core_WDs_mostly_O_deficient(P>0.5)": int((pc["buildup_P(O_deficient)"] > 0.5).sum()),
        "dIW_finite_medians_summary": {
            "n": int(np.isfinite(pc["buildup_dIW_p50"].astype(float)).sum()),
            "median": float(np.nanmedian(np.where(np.isfinite(pc["buildup_dIW_p50"].astype(float)), pc["buildup_dIW_p50"].astype(float), np.nan))),
            "n_above_Mars(-1.58)": int((np.isfinite(pc["buildup_dIW_p50"].astype(float)) & (pc["buildup_dIW_p50"].astype(float) > -1.58)).sum()),
            "n_above_0(IW buffer)": int((np.isfinite(pc["buildup_dIW_p50"].astype(float)) & (pc["buildup_dIW_p50"].astype(float) > 0)).sum()),
        },
        "n_core_WDs_biomass_endmember_improves_fit_dchi2>9": int((mix["mix_delta_chi2_biomass"] > 9).sum()),
        "n_core_WDs_biomass_endmember_improves_fit_dchi2>3.84": int((mix["mix_delta_chi2_biomass"] > 3.84).sum()),
        "n_bio_WDs_where_Redfield_beats_all_abiotic_refs": int((bio["bio_redfield_preference"] > 0).sum()),
        "n_bio_WDs_tested": int(len(bio)),
        "n_bio_hot_DA_radiative_levitation_excluded": int(len(bio_lev)),
        "levitation_regime_WDs_where_Redfield_beats_abiotic": bio_lev.loc[bio_lev["bio_redfield_preference"] > 0, "star"].tolist(),
        "n_Mahalanobis_bonferroni_outliers_vs_meteorites": int(sum(e["bonferroni_significant_p<0.05"] for e in mah_list)),
        "n_mahalanobis_tested": n_maha,
        "detectability_best_case_photosynthetic_O_excess_fraction(crust_fragment)": det_calc["fractional_O_excess_if_fragment_is_crust"],
        "median_1sigma_O_excess_uncertainty": det_calc["median_1sigma_width_of_O_excess_fraction"],
    }
    return {
        "lane": 8,
        "title": "Fossil oxygenic photosynthesis & biogenic stoichiometry in polluted white dwarfs",
        "data_sources": {
            "PEWDD_github": "https://github.com/jamietwilliams/PEWDD (PEWDD.csv; commit 023dba3, 2026-03-27)",
            "PEWDD_vizier": "J/A+A/691/A352 (VizieR CfA mirror, saved TSV; provenance cross-check)",
            "reference_tables": ["PEWDD mass_fractions.csv", "PEWDD meteorite_database_Si.csv",
                                 "data/lane8_white_dwarfs/literature_reference_compositions.csv"],
        },
        "method_notes": {
            "abundance_errors": f"published errors floored at {ERR_FLOOR} dex; missing errors -> {ERR_DEFAULT} dex; PEWDD err=-1 treated as upper limit",
            "phases": "build-up (observed ratios) and steady-state (ratios scaled by t_X/t_Mg); sinking-time ratios published or nearest-3 published records of the same atmosphere type",
            "O_budget": "O bound = MgO + SiO2 + CaO + AlO1.5 + NaO0.5 + KO0.5 + TiO2 + CrO1.5 + MnO, Fe as metal/FeO/Fe2O3, optionally + CO2 + SO3; missing Ca/Al/Na filled with CI ratios (flagged)",
            "dIW": "Doyle et al. 2019 ideal-mixing: dIW = 2 log10(x_FeO_silicate / x_Fe_metal); +inf = all Fe oxidised",
            "monte_carlo": f"{N_MC} Gaussian draws per element (independent; conservative for ratios)",
            "water_test": "He atmospheres: H never sinks, so H_obs >= 2*O_excess(FeO basis) is required if the excess is water",
            "mixing": "simplex mixture of CI, BSE, Earth core, continental crust, Halley, water ice fitted to log(X/Mg); repeat with Redfield-Ho biomass added; dchi2 likelihood ratio",
            "outliers": "log(O,Si,Fe,Ca/Mg): MCD Mahalanobis vs meteorite population (+ measurement covariance), MCD within WD population, Isolation Forest",
        },
        "headline": headline,
        "reference_method_validation": ref_checks,
        "Earth_dIW_reference": earth_diw,
        "top_oxygen_excess": top_ox_list,
        "top_dIW_hyper_oxidised": diw_list,
        "biogenic_stoichiometry_ranking": bio_list,
        "mixing_model_biomass_test_top10": mix_list,
        "mahalanobis_vs_meteorites_top12": mah_list,
        "isolation_forest_top8": iso_list,
        "photosynthesis_detectability": det_calc,
    }


def make_figures(cat, refs, met):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    pc = cat[cat["is_primary"] & cat["has_core_OMgSiFe"]].copy()
    fig, ax = plt.subplots(1, 2, figsize=(12, 5), constrained_layout=True)
    a = ax[0]
    y = pc["buildup_fexc_FeO"].astype(float)
    lo = y - pc["buildup_fexc_FeO_p16"].astype(float)
    hi = pc["buildup_fexc_FeO_p84"].astype(float) - y
    he = pc["atmosphere"] == "He"
    order = np.argsort(y.values)
    xs = np.arange(len(y))
    a.errorbar(xs, y.values[order], yerr=[lo.values[order], hi.values[order]], fmt="none", ecolor="0.7", lw=1)
    a.scatter(xs, y.values[order], c=np.where(he.values[order], "#3b6fb6", "#c4572e"), s=18, zorder=3)
    a.axhline(0, color="k", lw=0.8)
    a.set_ylim(-3, 1)
    a.set_xlabel("polluted WD (sorted, primary record)")
    a.set_ylabel("O excess fraction (Fe as FeO, build-up)")
    a.set_title("Oxygen budget: blue = He atm, orange = H atm")
    a.axhspan(-0.01, 0.01, color="#6aa84f", alpha=0.5)
    a.text(1, 0.05, "max photosynthetic O excess, pure continental-crust fragment (0.3-1.5%)", fontsize=8, color="#38761d")
    b = ax[1]
    m = met.dropna(subset=["[O/Si]", "[Fe/Si]", "[Mg/Si]"])
    b.scatter(m["[Fe/Si]"] - m["[Mg/Si]"], m["[O/Si]"] - m["[Mg/Si]"], s=4, c="0.75", label="meteorites (PEWDD db)")
    b.errorbar(pc["log_Fe_Mg_obs"], pc["log_O_Mg_obs"],
               xerr=np.hypot(pc["err_Fe"], pc["err_Mg"]), yerr=np.hypot(pc["err_O"], pc["err_Mg"]),
               fmt="o", ms=3, color="#3b6fb6", ecolor="#3b6fb655", label="polluted WDs")
    for rn, mk in [("CI chondrite", "s"), ("Bulk Earth (McDonough 2003)", "*"), ("Bulk Silicate Earth", "D"),
                   ("Continental crust bulk (Rudnick & Gao 2003)", "^"), ("Comet Halley dust+gas", "P")]:
        rc = refs[rn]
        b.scatter(log_ratio(rc, "Fe"), log_ratio(rc, "O"), marker=mk, s=80, edgecolor="k", label=rn, zorder=5)
    b.set_xlabel("log(Fe/Mg)"); b.set_ylabel("log(O/Mg)")
    b.set_xlim(-2, 1.5); b.set_ylim(-0.5, 2.5)
    b.legend(fontsize=7, loc="upper right")
    b.set_title("O vs Fe (build-up ratios)")
    fig.savefig(FIG / "lane8_oxygen_budget.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    sys.exit(main())
