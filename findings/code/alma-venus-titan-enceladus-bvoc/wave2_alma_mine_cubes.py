#!/usr/bin/env python3
"""Wave-2 W2-3: mine public ALMA pipeline / ARI-L FITS spectral cubes for plant-linked
molecules (DMS, CH3Cl, CH3SH, CH3OH, PH3, OCS, N2O) in Lane-13 'under-mined' windows.

Inputs (all real public ALMA products, fetched via ALMA DataLink; see data/wave2_alma_cubes/):
  * Venus  2015.1.01531.S  uid://A001/X2fe/Xa2b  ARI-L 12m spw1 cube (144.19-145.73 GHz)   -> DMS
  * Venus  2016.1.01206.S  uid://A001/X888/X66   ARI-L 7m  spw2 cube (344.94-345.44 GHz)   -> CH3Cl
  * Titan  2021.1.00704.S  uid://A001/X1590/X1e68 pipeline spw29 cube (row/channel slab via
           HTTP range reads, scripts/wave2_alma_titan_rangefetch.py)                        -> CH3Cl (+HCN control)
  * Enceladus 2017.1.01555.S uid://A001/X12d1/X21d manual spw25 cube (708.41-709.34 GHz)     -> CH3SH/CH3OH/H2S/SO2
Unavailable (logged, not analysed): Titan PH3 (spw31 has only an mfs image), Enceladus CH3Cl
(spw23 has no cube), beta Pic 2013.1.00459.S (raw ASDM only, no imaged products).

Method: aperture spectra (on-source + off-source control) in the SOURCE (ephemeris) rest frame
given by the FITS headers; joint matched filter on catalogue line templates with per-cluster local
polynomial baselines; empirical noise from sliding each cluster template across the band;
3-sigma limits converted to column densities with stated (Tex, Tb, T) assumptions.
"""
from __future__ import annotations

import gzip
import json
import math
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
from astropy.io import fits
from scipy.special import erf

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data" / "wave2_alma_cubes"
F = D / "fits"
LC = ROOT / "data" / "lane13_alma_radio" / "linecats"
C_KMS = 299792.458
C2 = 1.4387769  # cm K

CATS = {"CH3Cl": "c050007.cat", "PH3": "c034003.cat", "OCS": "c060001.cat", "N2O": "c044004.cat",
        "SO2": "c064002.cat", "CH3SH": "cdms_c048510.cat", "CH3OH": "c032003.cat", "O3": "c048004.cat",
        "H2S": "c034002.cat", "HDO": "c019002.cat", "H2O": "c018003.cat", "CO": "c028001.cat",
        "HCl": "c036001.cat"}
LINEAR = {"OCS", "N2O", "CO", "HCl", "HCN"}


def load_cat(m: str) -> pd.DataFrame:
    rows = []
    for ln in open(LC / CATS[m]):
        try:
            rows.append((float(ln[0:13]), float(ln[21:29]), float(ln[31:41]), ln[55:].strip()))
        except ValueError:
            pass
    d = pd.DataFrame(rows, columns=["mhz", "lgint", "elo", "qn"])
    d["mol"] = m
    return d


def all_lines() -> pd.DataFrame:
    ds = [load_cat(m) for m in CATS]
    s = pd.read_csv(ROOT / "data/lane13_alma_radio/selected_lines.csv")
    s = s[s.molecule == "DMS"]
    dms = pd.DataFrame({"mhz": s.freq_mhz, "lgint": s.lgint300,
                        "elo": s.eup_k / C2 - s.freq_mhz * 1e6 / 2.99792458e10, "qn": s.qn, "mol": "DMS"})
    # HCN J=3-2 (CDMS 027501) used only as Titan frequency-frame positive control
    hcn = pd.DataFrame({"mhz": [265886.4339], "lgint": [np.nan], "elo": [8.8696], "qn": ["3-2"], "mol": ["HCN"]})
    return pd.concat(ds + [dms, hcn], ignore_index=True)


def intensity_T(row, T):
    """JPL/CDMS 300 K integrated intensity (nm^2 MHz) rescaled to T (rotational Q only)."""
    eu = row.elo + row.mhz * 1e6 / 2.99792458e10
    q = (300.0 / T) ** (1.0 if row.mol in LINEAR else 1.5)
    num = math.exp(-C2 * row.elo / T) - math.exp(-C2 * eu / T)
    den = math.exp(-C2 * row.elo / 300) - math.exp(-C2 * eu / 300)
    return 10 ** row.lgint * q * num / den


def J(T, ghz):
    x = 0.04799243 * ghz
    return x / (math.exp(x / T) - 1.0)


# ----------------------------------------------------------------------------- spectra
def ring(shape, cx, cy, pix):
    y, x = np.mgrid[: shape[0], : shape[1]]
    return np.hypot(x - cx, y - cy) * pix


def freq_axis(h, n, k0=0):
    return (h["CRVAL3"] + h["CDELT3"] * (np.arange(k0, k0 + n) + 1 - h["CRPIX3"])) / 1e6


def venus_target(key, cube, mfs, pbf, R_as, meta):
    d = fits.getdata(F / cube)[0].astype(float)
    h = fits.getheader(F / cube)
    m = fits.getdata(F / mfs)[0, 0].astype(float)
    pb = fits.getdata(gzip.open(F / pbf))[0, 0]
    pix = h["CDELT2"] * 3600
    cx, cy = h["CRPIX1"] - 1, h["CRPIX2"] - 1  # ephemeris-tracked phase centre = disk centre
    r = ring(m.shape, cx, cy, pix)
    bmaj = h["BMAJ"] * 3600
    on = (r < 0.7 * R_as) & np.isfinite(m)
    off = (r > R_as + 1.5 * bmaj) & (r < R_as + 4 * bmaj) & np.isfinite(d[0]) & (pb > 0.3)
    f = freq_axis(h, d.shape[0])
    S = np.nansum(d[:, on], axis=1)
    So = np.nanmean(d[:, off], axis=1) * on.sum()
    C = float(np.nansum(m[on]))
    bad = np.array([np.nanmax(np.abs(d[k])) == 0 or np.all(np.isnan(d[k])) for k in range(d.shape[0])])
    return dict(key=key, f=f, y=S / C, y_off=So / C, valid=~bad, chan=abs(h["CDELT3"]) / 1e6,
                mode="ratio", hdr=dict(SPECSYS=h.get("SPECSYS"), RESTFRQ=h.get("RESTFRQ"), DATE_OBS=h.get("DATE-OBS"),
                                       BMAJ_as=bmaj, BMIN_as=h["BMIN"] * 3600, pix_as=pix, nchan=d.shape[0],
                                       chan_MHz=h["CDELT3"] / 1e6, BUNIT=h.get("BUNIT")),
                aperture=dict(on_r_as=0.7 * R_as, n_on=int(on.sum()), off_r_as=[R_as + 1.5 * bmaj, R_as + 4 * bmaj],
                              n_off=int(off.sum()), continuum_sum_Jybeam_pix=C,
                              continuum_Jy=C / (np.pi * h["BMAJ"] * h["BMIN"] / (4 * np.log(2)) / h["CDELT2"] ** 2)),
                files=[cube, mfs, pbf], **meta)


def titan_target(meta):
    slab = D / "titan_slab"
    mt = json.load(open(slab / "meta.json"))
    ks = list(range(*mt["chan"]))
    cube = np.stack([np.load(slab / f"ch{k:04d}.npy") for k in ks]).astype(float)
    h = fits.Header.fromstring((D / "titan_spw29_header.txt").read_text(), sep="\n")
    f = freq_axis(h, len(ks), ks[0])
    pix = h["CDELT2"] * 3600
    # Titan disk centre located on the spw29 mfs continuum image: pixel (1118,1118) -> slab (200,100)
    r = ring(cube.shape[1:], 1118 - mt["cols"][0], 1118 - mt["rows"][0], pix)
    on = r < 0.6
    off = r > 0.8
    bpix = np.pi * h["BMAJ"] * h["BMIN"] / (4 * np.log(2)) / h["CDELT2"] ** 2
    S = np.nansum(cube[:, on], axis=1) / bpix
    So = np.nanmean(cube[:, off], axis=1) * on.sum() / bpix
    mfs = fits.getdata(F / "member.uid___A001_X1590_X1e68.Titan_sci.spw29.mfs.I.pbcor.fits")[0, 0]
    rr = ring(mfs.shape, 1118, 1118, pix)
    Ccont = float(np.nansum(mfs[rr < 0.6]) / bpix)
    omega_sr = on.sum() * (pix / 206264.806) ** 2
    return dict(key="Titan_spw29", f=f, y=S, y_off=So, valid=np.isfinite(S), chan=abs(h["CDELT3"]) / 1e6, mode="flux",
                omega_sr=omega_sr,
                hdr=dict(SPECSYS=h.get("SPECSYS"), RESTFRQ=h.get("RESTFRQ"), DATE_OBS=h.get("DATE-OBS"),
                         BMAJ_as=h["BMAJ"] * 3600, BMIN_as=h["BMIN"] * 3600, pix_as=pix, nchan_full=h["NAXIS3"],
                         chan_MHz=h["CDELT3"] / 1e6, channels_read=mt["chan"], rows_read=mt["rows"], cols_kept=mt["cols"]),
                aperture=dict(on_r_as=0.6, n_on=int(on.sum()), off_r_as=">0.8 (within +-1.05\" x +-3\" slab)", n_off=int(off.sum()),
                              continuum_Jy_mfs_r06=Ccont, beam_pix=bpix),
                files=[mt["url"].split("/")[-1] + f" [channels {mt['chan'][0]}-{mt['chan'][1]-1}, rows {mt['rows']}]",
                       "member.uid___A001_X1590_X1e68.Titan_sci.spw29.mfs.I.pbcor.fits"], **meta)


def enceladus_target(meta):
    cube = "member.uid___A001_X12d1_X21d.Enceladus_602_sci.spw25.cube.I.manual-H2S-f0.dirty.pbcor.fits"
    mfs = "member.uid___A001_X12d1_X21d.Enceladus_602_sci.spw25_27.mfs.I.manual-USB-f0.pbcor.fits"
    d = fits.getdata(F / cube)[0].astype(float)
    h = fits.getheader(F / cube)
    m = fits.getdata(F / mfs)[0, 0]
    pix = h["CDELT2"] * 3600
    # continuum peak (0.040 Jy/beam, ~3 sigma) at row 108.5, col 106 (0-based) in the mfs image
    r = ring(m.shape, 106.0, 108.5, pix)
    bmaj = h["BMAJ"] * 3600
    on = r < 0.5 * bmaj
    off = (r > 2 * bmaj) & (r < 5 * bmaj) & np.isfinite(d[0])
    bpix = np.pi * h["BMAJ"] * h["BMIN"] / (4 * np.log(2)) / h["CDELT2"] ** 2
    S = np.nansum(d[:, on], axis=1) / bpix
    So = np.nanmean(d[:, off], axis=1) * on.sum() / bpix
    f = freq_axis(h, d.shape[0])
    omega_sr = on.sum() * (pix / 206264.806) ** 2
    return dict(key="Enceladus_spw25", f=f, y=S, y_off=So, valid=np.isfinite(S), chan=abs(h["CDELT3"]) / 1e6,
                mode="flux", omega_sr=omega_sr,
                hdr=dict(SPECSYS=h.get("SPECSYS"), RESTFRQ=h.get("RESTFRQ"), DATE_OBS=h.get("DATE-OBS"),
                         BMAJ_as=bmaj, BMIN_as=h["BMIN"] * 3600, pix_as=pix, nchan=d.shape[0], chan_MHz=h["CDELT3"] / 1e6),
                aperture=dict(on_r_as=0.5 * bmaj, n_on=int(on.sum()), off_r_as=[2 * bmaj, 5 * bmaj], n_off=int(off.sum()),
                              continuum_peak_Jybeam_mfs=float(np.nanmax(m[103:114, 101:112])),
                              mfs_rms_Jybeam=float(np.nanstd(m[:60, :60]))),
                files=[cube, mfs], **meta)


# ----------------------------------------------------------------------------- matched filter
def profile(f, nu, fwhm, chan):
    s = fwhm / 2.3548
    a = (f + chan / 2 - nu) / (s * math.sqrt(2))
    b = (f - chan / 2 - nu) / (s * math.sqrt(2))
    return 0.5 * (erf(a) - erf(b)) / chan  # channel-averaged unit-area Gaussian (1/MHz)


def clusters(lines, fwhm, chan):
    lines = lines.sort_values("mhz")
    out, cur = [], [lines.iloc[0]]
    for _, r in lines.iloc[1:].iterrows():
        if r.mhz - cur[-1].mhz < 3 * fwhm + 2 * chan:
            cur.append(r)
        else:
            out.append(pd.DataFrame(cur)); cur = [r]
    out.append(pd.DataFrame(cur))
    return out


def fit_cluster(f, y, valid, cl, fwhm, chan, delta, order):
    lo, hi = cl.mhz.min() + delta, cl.mhz.max() + delta
    core = 1.5 * fwhm + chan
    margin = max(6 * fwhm, 8 * chan)
    w = (f > lo - core - margin) & (f < hi + core + margin)
    if lo - core - margin < f.min() or hi + core + margin > f.max():
        return None
    corewin = (f > lo - core) & (f < hi + core)
    if not np.all(valid[corewin]) or corewin.sum() == 0:
        return None
    w &= valid
    if w.sum() < order + 3 + corewin.sum():
        return None
    t = np.zeros(w.sum())
    for _, r in cl.iterrows():
        t += r.rel * profile(f[w], r.mhz + delta, fwhm, chan)
    x = (f[w] - 0.5 * (lo + hi)) / max(hi - lo + 2 * (core + margin), 1)
    X = np.column_stack([x ** p for p in range(order + 1)] + [t])
    coef, *_ = np.linalg.lstsq(X, y[w], rcond=None)
    res = y[w] - X @ coef
    dof = max(w.sum() - X.shape[1], 1)
    cov = np.linalg.pinv(X.T @ X) * (res @ res / dof)
    return coef[-1], math.sqrt(cov[-1, -1])


def matched_filter(T, lines, fwhm, order=2, sign=-1):
    f, y, yo, valid, chan = T["f"], T["y"], T["y_off"], T["valid"], T["chan"]
    out = []
    for cl in clusters(lines, fwhm, chan):
        r0 = fit_cluster(f, y, valid, cl, fwhm, chan, 0.0, order)
        if r0 is None:
            out.append(dict(cluster_mhz=[float(v) for v in cl.mhz], status="window invalid/flagged or at band edge"))
            continue
        ro = fit_cluster(f, yo, valid, cl, fwhm, chan, 0.0, order)
        step = max(fwhm / 2, chan)
        span = (cl.mhz.max() - cl.mhz.min()) + 2 * (1.5 * fwhm + chan + max(6 * fwhm, 8 * chan))
        nulls = []
        for dl in np.arange(f.min() - cl.mhz.max(), f.max() - cl.mhz.min(), step):
            if abs(dl) < span:
                continue
            rr = fit_cluster(f, y, valid, cl, fwhm, chan, dl, order)
            if rr is not None:
                nulls.append(rr[0])
        nulls = np.array(nulls)
        sig_emp = 1.4826 * np.median(np.abs(nulls - np.median(nulls))) if len(nulls) >= 8 else np.nan
        sig = np.nanmax([r0[1], sig_emp])
        out.append(dict(cluster_mhz=[float(v) for v in cl.mhz], A=float(r0[0]), sig_formal=float(r0[1]),
                        sig_emp=float(sig_emp), n_null=int(len(nulls)), sig=float(sig), snr=float(r0[0] / sig),
                        A_off=float(ro[0]) if ro else None, snr_off=float(ro[0] / sig) if ro else None,
                        status="ok"))
    ok = [c for c in out if c["status"] == "ok"]
    if not ok:
        return dict(status="no valid line windows", clusters=out)
    wts = np.array([1 / c["sig"] ** 2 for c in ok])
    A = float(np.sum([c["A"] * w for c, w in zip(ok, wts)]) / wts.sum())
    sig = float(1 / math.sqrt(wts.sum()))
    Aoff = float(np.sum([(c["A_off"] or 0) * w for c, w in zip(ok, wts)]) / wts.sum())
    lim = 3 * sig + (max(0.0, sign * A) if sign != 0 else abs(A))
    return dict(status="ok", A=A, sig=sig, snr=A / sig, snr_off=Aoff / sig, A_3sigma_limit=lim, clusters=out)


# ----------------------------------------------------------------------------- main
def main():
    ALL = all_lines()
    eph = json.load(open(D / "ephemeris_horizons.json"))
    targets = [
        venus_target("Venus_DMS_12m", "member.uid___A001_X2fe_Xa2b.ari_l.Venus_sci.spw1_144952MHz.12m.cube.I.pbcor.fits",
                     "member.uid___A001_X2fe_Xa2b.ari_l.Venus_sci.spw1_144993MHz.12m.mfs.I.pbcor.fits",
                     "member.uid___A001_X2fe_Xa2b.ari_l.Venus_sci.spw1_144952MHz.12m.cube.I.pb.fits.gz",
                     eph["Venus_2016-03-13"]["ang_diam_as"] / 2,
                     dict(target="Venus", project="2015.1.01531.S", mous="uid://A001/X2fe/Xa2b", product="ARI-L 12m cube (contsub)",
                          ephem=eph["Venus_2016-03-13"], molecules=["DMS", "CH3OH", "CH3SH", "O3", "OCS"],
                          T_line=200.0, Tex=200.0, Tb=300.0, sign=-1, fwhm=[1.0, 30.0])),
        venus_target("Venus_CH3Cl_7m", "member.uid___A001_X888_X66.ari_l.Venus_sci.spw2_345188MHz.7m.cube.I.pbcor.fits",
                     "member.uid___A001_X888_X66.ari_l.Venus_sci.spw2_345173MHz.7m.mfs.I.pbcor.fits",
                     "member.uid___A001_X888_X66.ari_l.Venus_sci.spw2_345188MHz.7m.cube.I.pb.fits.gz",
                     eph["Venus_2017-09-06"]["ang_diam_as"] / 2,
                     dict(target="Venus", project="2016.1.01206.S", mous="uid://A001/X888/X66", product="ARI-L 7m cube (contsub)",
                          ephem=eph["Venus_2017-09-06"], molecules=["CH3Cl", "SO2", "CH3SH", "CH3OH"],
                          T_line=200.0, Tex=200.0, Tb=300.0, sign=-1, fwhm=[0.5, 2.0, 5.0])),
        titan_target(dict(target="Titan", project="2021.1.00704.S", mous="uid://A001/X1590/X1e68",
                          product="pipeline 12m cube (range-read slab)", ephem=eph["Titan_2021-11-03"],
                          molecules=["CH3Cl", "HCN", "CH3OH", "CH3SH"], T_line=160.0, Tex=160.0, Tb=80.0, sign=+1,
                          fwhm=[1.0, 2.0, 4.0])),
        enceladus_target(dict(target="Enceladus", project="2017.1.01555.S", mous="uid://A001/X12d1/X21d",
                              product="manual 12m dirty cube", ephem=eph["Enceladus_2018-05-19"],
                              molecules=["CH3SH", "CH3OH", "H2S", "SO2"], T_line=50.0, Tex=50.0, Tb=0.0, sign=0,
                              fwhm=[0.5, 1.0, 2.0])),
    ]
    results = []
    spectra = {}
    for T in targets:
        f = T["f"]
        fmin, fmax = f.min(), f.max()
        spectra[T["key"]] = dict(f=f.tolist(), y=T["y"].tolist(), y_off=T["y_off"].tolist(), valid=T["valid"].tolist(),
                                 mode=T["mode"])
        rec = {k: T[k] for k in ["key", "target", "project", "mous", "product", "files", "hdr", "aperture", "ephem",
                                 "T_line", "Tex", "Tb", "mode"]}
        rec["freq_range_MHz"] = [float(fmin), float(fmax)]
        rec["noise"] = dict(rms_onsource_channel=float(np.nanstd(np.diff(T["y"][T["valid"]])) / math.sqrt(2)),
                            rms_offsource_channel=float(np.nanstd(np.diff(T["y_off"][T["valid"]])) / math.sqrt(2)),
                            unit="fraction of continuum" if T["mode"] == "ratio" else "Jy")
        rec["molecules"] = {}
        for mol in T["molecules"]:
            L = ALL[(ALL.mol == mol) & (ALL.mhz > fmin) & (ALL.mhz < fmax)].copy()
            if L.empty:
                rec["molecules"][mol] = dict(status="no catalogue line in window"); continue
            if mol == "HCN":
                L["I_T"] = 1.0
            else:
                L["I_T"] = [intensity_T(r, T["T_line"]) for r in L.itertuples()]
            L["rel"] = L.I_T / L.I_T.max()
            L = L[L.rel > 0.1]
            strongest = L.loc[L.I_T.idxmax()]
            mres = dict(strongest_line=dict(mhz=float(strongest.mhz), qn=str(strongest.qn), lgint300=float(strongest.lgint),
                                            elo_cm=float(strongest.elo), I_T_nm2MHz=float(strongest.I_T)),
                        n_template_lines=int(len(L)), template_lines_mhz=[float(v) for v in L.mhz], by_fwhm={})
            # neighbour vetting: other-molecule catalogue lines within +-5 MHz of template lines
            nb = []
            for nu in L.mhz:
                o = ALL[(ALL.mol != mol) & (abs(ALL.mhz - nu) < 5.0) & ((ALL.lgint > -5.5) | ALL.lgint.isna())]
                nb += [f"{r.mol} {r.mhz:.3f} (lgint {r.lgint:.2f}) near {nu:.3f}" for r in o.itertuples()]
            mres["neighbour_lines_within_5MHz"] = sorted(set(nb))
            for fw in T["fwhm"]:
                mf = matched_filter(T, L, fw, order=2, sign=T["sign"] if mol != "HCN" else +1)
                if mf["status"] == "ok":
                    lim = mf["A_3sigma_limit"]
                    nu_g = strongest.mhz / 1e3
                    if T["mode"] == "ratio":
                        tau_int = lim * J(T["Tb"], nu_g) / abs(J(T["Tex"], nu_g) - J(T["Tb"], nu_g))
                        mf["limit_integrated_fractional_MHz"] = lim
                        mf["limit_integrated_fractional_kms"] = lim * C_KMS / strongest.mhz
                        mf["limit_peak_fractional_depth"] = lim * 0.9394 / max(fw, T["chan"])
                    else:
                        lam_m = 299792458.0 / (strongest.mhz * 1e6)
                        TB_int = lim * 1e-26 * lam_m ** 2 / (2 * 1.380649e-23 * T["omega_sr"])  # K MHz
                        dJ = abs(J(T["Tex"], nu_g) - (J(T["Tb"], nu_g) if T["Tb"] > 0 else 0.0))
                        tau_int = TB_int / dJ
                        mf["limit_flux_JyMHz"] = lim
                        mf["limit_flux_Jykms"] = lim * C_KMS / strongest.mhz
                        mf["limit_aperture_TB_K_MHz"] = TB_int
                    if mol != "HCN":
                        N = tau_int / (strongest.I_T * 1e-14)
                        mf["limit_tau_int_MHz"] = tau_int
                        mf["limit_column_cm2"] = N
                        if T["target"] == "Venus":
                            # layer pressure at which CO2 pressure broadening (HWHM 3 MHz/mbar) equals the FWHM;
                            # a line this narrow must form at P <= P_max, so normalise by the CO2 column above P_max
                            p_max = fw / 6.0
                            n_co2 = 1.556e22 * p_max
                            mf["venus_layer_P_max_mbar"] = p_max
                            mf["venus_N_CO2_above_P_max_cm2"] = n_co2
                            mf["limit_vmr_above_P_max"] = N / n_co2
                    detected = (mf["snr"] * (T["sign"] or np.sign(mf["snr"])) >= 4) and abs(mf["snr_off"]) < 3
                    mf["detection_ge4sigma_offsource_clean"] = bool(detected)
                mres["by_fwhm"][f"{fw:g}MHz"] = mf
            rec["molecules"][mol] = mres
        results.append(rec)
        print(T["key"], {m: {k: (round(v["snr"], 2) if v.get("status") == "ok" else v.get("status"))
                             for k, v in r.get("by_fwhm", {}).items()} for m, r in rec["molecules"].items()})

    # Titan HCN positive control: centroid of emission
    tt = targets[2]
    sel = abs(tt["f"] - 265886.4339) < 6
    base = np.median(tt["y"][(abs(tt["f"] - 265886.4339) > 30) & (abs(tt["f"] - 265886.4339) < 80)])
    w = np.clip(tt["y"][sel] - base, 0, None)
    hcn_cent = float((tt["f"][sel] * w).sum() / w.sum())
    hcn_ctrl = dict(rest_MHz=265886.4339, centroid_MHz=hcn_cent, offset_kms=(hcn_cent - 265886.4339) / 265886.4339 * C_KMS,
                    peak_Jy_above_baseline=float((tt["y"][sel] - base).max()),
                    integrated_Jykms_pm6MHz=float(((tt["y"][sel] - base).sum()) * tt["chan"] * C_KMS / 265886.4339))

    unavailable = [
        dict(target="Titan", project="2021.1.00704.S", mous="uid://A001/X1590/X1e68", line="PH3 1-0 266.9445 GHz (spw31)",
             reason="DataLink lists only spw31 mfs (continuum) image; no spw31 cube is archived. Would require re-imaging the 89 GB ASDM."),
        dict(target="Enceladus", project="2017.1.01555.S", mous="uid://A001/X12d1/X21d", line="CH3Cl 689.864 GHz (spw23)",
             reason="Only spw25 (H2S) cubes and spw25_27 mfs images archived; no spw23 cube. ASDMs 58.8+63.5 GB."),
        dict(target="beta Pic", project="2013.1.00459.S", mous="uid://A001/X144/X200", line="CH3Cl/N2O Band 8 (spw23/29)",
             reason="DataLink returns only README, 11 kB auxiliary tar and two ~21.5 GB raw ASDM tarballs; no imaged FITS products."),
    ]
    out = dict(task="claudestronomy #24 (Wave-2 W2-3)", agent="claude-w2-alma",
               generated_utc=datetime.now(timezone.utc).isoformat(timespec="seconds"),
               method=("Aperture spectra from contsub pipeline/ARI-L cubes in SPECSYS=SOURCE (ephemeris rest) frame; "
                       "Venus: ratio dS/C with C=same-aperture mfs continuum; Titan/Enceladus: aperture flux (Jy). "
                       "Joint matched filter over catalogue lines (rel. intensity at T_line, >0.1 of strongest), Gaussian FWHM grid "
                       "integrated over channels, per-cluster quadratic local baseline; sigma = max(formal, 1.4826*MAD of template "
                       "slid across the band); clusters combined inverse-variance. 3sigma limit = 3sigma + max(0, expected-sign A). "
                       "Column: int tau dnu = limit*J(Tb)/|J(Tex)-J(Tb)| (ratio) or int T_B dnu/|J(Tex)-J(Tbg)| (flux, aperture-averaged); "
                       "N = int tau dnu / (I(T) 1e-14 cm^2 MHz) with JPL/CDMS I rescaled to T with rotational Q only."),
               assumptions=dict(Venus="Tex=200 K mesospheric absorber over Tb=300 K continuum (fractional contrast = tau*(1-J(Tex)/J(Tb))); a line of FWHM w must form at P <= w/(2*3 MHz/mbar) (CO2 broadening HWHM ~3 MHz/mbar, ~0.1 cm-1/atm); vmr limit = N / N_CO2(above that P), N_CO2 = 1.556e22 cm^-2 per mbar (Venus g=8.8, mu=44)",
                                Titan="Tex=160 K stratospheric emission over Tb=80 K; aperture r<0.6\"; long-baseline image resolves out most of the disk, so columns are indicative",
                                Enceladus="Tex=T=50 K, Tbg=0 (emission); beam-averaged (0.43x0.32\") column; dirty Band-9 cube"),
               data_volume_downloaded_MB=dict(
                   fits_files=round(sum(p.stat().st_size for p in F.glob("*")) / 1e6, 1),
                   titan_range_reads_used=round(241 * 141 * 2160 * 4 / 1e6, 1),
                   titan_range_reads_discarded_header_offset_bug=503.6,
                   note="first Titan slab fetch assumed an 11520-byte header; true header is 25920 bytes, so it was discarded and re-fetched"),
               titan_hcn_positive_control=hcn_ctrl, results=results, unavailable=unavailable)
    (ROOT / "results").mkdir(exist_ok=True)
    json.dump(out, open(ROOT / "results/wave2_alma_cubes.json", "w"), indent=1, default=float)
    json.dump(spectra, open(D / "extracted_spectra.json", "w"))
    print(json.dumps(hcn_ctrl))
    make_figure(targets, out, ALL)


def make_figure(targets, out, ALL):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from scipy.ndimage import median_filter
    ON, OFF, INK, MUTED, GRID = "#257de0", "#f47230", "#1f1f1f", "#6b6b6b", "#e6e6e6"
    res = {r["key"]: r for r in out["results"]}
    panels = [
        ("Venus_DMS_12m", "DMS", "1MHz", (144186, 145717), 1e2, "fractional contrast (%)",
         "Venus 2016-03-13, ARI-L 12 m spw1 (15.6 MHz ch) - DMS 144.674 GHz"),
        ("Venus_CH3Cl_7m", "CH3Cl", "2MHz", (345330, 345436), 1e2, "fractional contrast (%)",
         "Venus 2017-09-06, ARI-L 7 m spw2 (0.12 MHz ch) - CH3Cl J=13-12, SO2 control"),
        ("Titan_spw29", "CH3Cl", "1MHz", (265694, 265927), 1.0, "aperture flux (Jy, contsub)",
         "Titan 2021-11-03, pipeline 12 m spw29 (0.98 MHz ch) - CH3Cl J=10-9 + HCN 3-2 control"),
        ("Enceladus_spw25", "CH3SH", "1MHz", (708407, 709343), 1.0, "beam flux (Jy)",
         "Enceladus 2018-05-19, manual 12 m spw25 dirty cube (0.49 MHz ch) - H2S/CH3SH/CH3OH/SO2"),
    ]
    fig, axes = plt.subplots(4, 1, figsize=(11, 13))
    for ax, (key, mol, fwk, (lo, hi), sc, ylab, title) in zip(axes, panels):
        T = next(t for t in targets if t["key"] == key)
        f, y, yo, v = T["f"], T["y"].copy(), T["y_off"].copy(), T["valid"]
        y[~v] = np.nan; yo[~v] = np.nan
        sel = (f >= lo) & (f <= hi)
        off_shift = -6 * np.nanstd(y[sel]) * sc
        ax.plot(f[sel] / 1e3, y[sel] * sc, color=ON, lw=1.0 if T["chan"] > 5 else 0.6, label="on-source aperture")
        ax.plot(f[sel] / 1e3, yo[sel] * sc + off_shift, color=OFF, lw=0.6, label="off-source control (offset)")
        mr = res[key]["molecules"][mol]
        mf = mr["by_fwhm"][fwk]
        if mf.get("status") == "ok":
            # 3-sigma-limit template drawn on a running-median baseline of the on-source spectrum
            fw = float(fwk.replace("MHz", ""))
            tmpl = np.zeros_like(f)
            Ls = ALL[(ALL.mol == mol) & ALL.mhz.isin(mr["template_lines_mhz"])].drop_duplicates("mhz")
            Ls = Ls.assign(I_T=[intensity_T(r, T["T_line"]) for r in Ls.itertuples()])
            for r in Ls.itertuples():
                tmpl += r.I_T / Ls.I_T.max() * profile(f, r.mhz, fw, T["chan"])
            base = median_filter(np.nan_to_num(y), size=max(5, int(20 * fw / T["chan"])) | 1, mode="nearest")
            sgn = T["sign"] if T["sign"] != 0 else 1
            ax.plot(f[sel] / 1e3, (base[sel] + sgn * mf["A_3sigma_limit"] * tmpl[sel]) * sc, color=INK, lw=0.9,
                    ls="--", label=f"{mol} at 3σ limit (FWHM {fwk})")
        yl = ax.get_ylim()
        for m2, c in [("DMS", 1), ("CH3Cl", 1), ("SO2", 1), ("CH3SH", 1), ("CH3OH", 1), ("H2S", 1), ("HCN", 1), ("O3", 1)]:
            if m2 not in res[key]["molecules"] or "template_lines_mhz" not in res[key]["molecules"][m2]:
                continue
            nus = [n for n in res[key]["molecules"][m2]["template_lines_mhz"] if lo <= n <= hi]
            for n in nus:
                ax.axvline(n / 1e3, color=MUTED, lw=0.5, alpha=0.5, zorder=0)
            if nus:
                ax.text(nus[0] / 1e3, yl[1], f" {m2}", fontsize=8, color=MUTED, va="top", rotation=90)
        ax.set_title(title, fontsize=10, color=INK, loc="left")
        ax.set_ylabel(ylab, fontsize=9, color=INK)
        ax.grid(color=GRID, lw=0.5); ax.set_axisbelow(True)
        for sp in ["top", "right"]:
            ax.spines[sp].set_visible(False)
        ax.tick_params(labelsize=8, colors=MUTED)
        ax.legend(fontsize=7, loc="lower right", frameon=False, ncol=3)
    axes[-1].set_xlabel("rest frequency in target (SOURCE) frame (GHz)", fontsize=9, color=INK)
    fig.suptitle("Wave-2 W2-3: public ALMA cubes - no plant-linked line detected (HCN 3-2 on Titan recovered at 15.6σ as control)",
                 fontsize=11, color=INK)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    (ROOT / "figures").mkdir(exist_ok=True)
    fig.savefig(ROOT / "figures/wave2_alma_spectra.png", dpi=130)


if __name__ == "__main__":
    main()
