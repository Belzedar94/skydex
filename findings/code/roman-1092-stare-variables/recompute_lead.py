#!/usr/bin/env python3
"""Recompute the period, amplitude, epoch and phase-folded points of the lead object (Gaia DR4 5222578389675365888,
star #5314 of the Roman program 1092 stare) from lead_lightcurve.csv. Standard library and numpy only.

Usage:  python3 findings/code/roman-1092-stare-variables/recompute_lead.py            (prints the quoted numbers)
        python3 findings/code/roman-1092-stare-variables/recompute_lead.py --points   (also prints phase, flux, error)

Method
  1. Weighted floating-mean sinusoid periodogram (equivalent to a generalised Lomb-Scargle), 0.5-14 h.
  2. The single-wave period P1 is refined with a two-harmonic Fourier fit on a fine grid; its error is the half-width of
     the chi-square interval after rescaling the errors to reduced chi-square 1.
  3. The light curve is taken to be that of a contact binary, so the orbital period is 2 x P1 (an assumption; the
     F-test on the odd harmonics, printed below, measures how strongly the two minima differ).
  4. A four-harmonic Fourier series on 2 x P1 gives maximum, the two minima and the time of the deeper minimum
     nearest the middle of the continuous block. Errors come from 300 residual-bootstrap refits (fixed seed).
  The same steps are repeated on the aperture flux and on the independent image-level photometry as a cross-check.
"""
import csv, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
F184_MEAN = 20.103          # AB magnitude of the catalogue mean flux (relative flux 1.0)
SEED, NBOOT = 7, 300


def load():
    with open(os.path.join(HERE, "lead_lightcurve.csv"), newline="") as f:
        rows = list(csv.DictReader(f))
    return {k: np.array([float(r[k]) for r in rows]) for k in rows[0]}


def design(th, P, K):
    M = [np.ones(len(th))]
    for h in K:
        M += [np.sin(2 * np.pi * h * th / P), np.cos(2 * np.pi * h * th / P)]
    return np.array(M).T


def chi2(th, y, s, P, K):
    M = design(th, P, K); w = 1 / s ** 2
    c = np.linalg.lstsq(M * np.sqrt(w)[:, None], y * np.sqrt(w), rcond=None)[0]
    return float((w * (y - M @ c) ** 2).sum()), c


def model_curve(P, K, c, tt):
    return design(tt, P, K) @ c


def analyse(th, y, s, rng):
    # 1. periodogram
    freqs = np.linspace(1 / 14, 1 / 0.5, 20000)
    c0 = float((((y - np.average(y, weights=1 / s ** 2)) / s) ** 2).sum())
    power = np.array([1 - chi2(th, y, s, 1 / f, (1,))[0] / c0 for f in freqs])
    P1 = 1 / freqs[power.argmax()]
    # 2. refine with two harmonics
    grid = np.linspace(P1 * 0.93, P1 * 1.07, 561)
    c2 = np.array([chi2(th, y, s, P, (1, 2))[0] for P in grid])
    P1 = grid[c2.argmin()]; red = c2.min() / (len(th) - 5)
    inside = grid[c2 < c2.min() + red]; eP1 = (inside.max() - inside.min()) / 2
    # 3. odd-harmonic test on the doubled period
    ce, _ = chi2(th, y, s, 2 * P1, (2, 4)); ca, _ = chi2(th, y, s, 2 * P1, (1, 2, 3, 4))
    F_odd = ((ce - ca) / 4) / (ca / (len(th) - 9))
    P, K = 2 * P1, (1, 2, 3, 4)

    def summary(Pf, yy):
        _, c = chi2(th, yy, s, Pf, K)
        tt = np.linspace(7.8, 15.6, 4000); m = model_curve(Pf, K, c, tt)        # the continuous block
        loc = np.where((m[1:-1] < m[:-2]) & (m[1:-1] <= m[2:]))[0] + 1
        if len(loc) == 0:
            loc = np.array([m.argmin()])
        best = loc[np.argmin(m[loc])]
        cand = [j for j in loc if m[j] - m[best] < 0.003]
        best = min(cand, key=lambda j: abs(tt[j] - 11.7))
        return tt[best], m.max(), m.min(), c
    tmin, fmax, fmin, c = summary(P, y)
    resid = y - design(th, P, K) @ c
    boots = []
    for _ in range(NBOOT):
        yb = design(th, P, K) @ c + rng.choice(resid, len(resid))
        g = np.linspace(P1 - 3 * eP1, P1 + 3 * eP1, 41)
        Pb = g[int(np.argmin([chi2(th, yb, s, q, (1, 2))[0] for q in g]))]
        _, a, b, cb = summary(2 * Pb, yb)
        tl = np.linspace(tmin - Pb / 4, tmin + Pb / 4, 600)
        boots.append((Pb, tl[np.argmin(model_curve(2 * Pb, K, cb, tl))], a, b))
    boots = np.array(boots)
    # depths of the two minima over one cycle
    tt = np.linspace(0, P, 2000); m = model_curve(P, K, c, tt)
    loc = np.where((np.roll(m, 1) > m) & (np.roll(m, -1) >= m))[0]; d = np.sort(m[loc])[:2]
    return dict(power=float(power.max()), P1_h=float(P1), eP1_h=float(eP1), F_odd=float(F_odd), P_d=float(P / 24),
                eP_d=float(2 * max(eP1, boots[:, 0].std()) / 24), tmin_h=float(tmin), etmin_d=float(boots[:, 1].std() / 24),
                fmax=float(fmax), fmin=float(fmin), amp=float(fmax - fmin), eamp=float(np.hypot(boots[:, 2].std(), boots[:, 3].std())),
                min1=float(d[0]), min2=float(d[-1]), rms=float(resid.std()), red=float(red), n=int(len(th)))


def main():
    D = load(); th = D["hours"]
    res = {}
    for name, fcol, ecol in (("PSF flux (L4 catalogue)", "flux_psf", "err_psf"), ("0.4-arcsec aperture flux (L4 catalogue)", "flux_ap", "err_ap"),
                             ("image-level aperture photometry (L2 pixels)", "flux_pix", "err_ap")):
        res[name] = analyse(th, D[fcol], D[ecol], np.random.default_rng(SEED))
    r = res["PSF flux (L4 catalogue)"]
    # barycentric time of the model minimum: interpolate the BJD column at tmin
    epoch = float(np.interp(r["tmin_h"], th, D["bjd_tdb"]))
    print("Lead object: Gaia DR4 5222578389675365888 (star #5314), Roman WFI F184, program 1092")
    print(f"exposures used                      {r['n']}  (span {th[-1] - th[0]:.2f} h, {(th[-1] - th[0]) / (r['P_d'] * 24):.2f} cycles)")
    print(f"periodogram peak power              {r['power']:.3f}")
    print(f"single-wave period                  {r['P1_h']:.4f} +/- {r['eP1_h']:.4f} h")
    print(f"adopted period (2 x single-wave)    {r['P_d']:.4f} +/- {r['eP_d']:.4f} d   ({r['P_d'] * 24:.3f} h)")
    print(f"odd-harmonic F statistic (4, {r['n'] - 9})   {r['F_odd']:.1f}")
    print(f"epoch of deeper minimum (BJD_TDB)   {epoch:.4f} +/- {r['etmin_d']:.4f}")
    print(f"model maximum / minimum flux        {r['fmax']:.4f} / {r['fmin']:.4f}")
    print(f"peak-to-peak amplitude              {100 * r['amp']:.2f} +/- {100 * r['eamp']:.2f} % of mean flux  ({2.5 * np.log10(r['fmax'] / r['fmin']):.3f} mag)")
    print(f"depths of the two minima            {100 * (1 - r['min1'] / r['fmax']):.1f} % and {100 * (1 - r['min2'] / r['fmax']):.1f} % of maximum light")
    print(f"F184 range (AB)                     {F184_MEAN - 2.5 * np.log10(r['fmax']):.2f} - {F184_MEAN - 2.5 * np.log10(r['fmin']):.2f}")
    print(f"residual scatter about the model    {100 * r['rms']:.2f} %   (median error bar {100 * np.median(D['err_psf']):.2f} %)")
    # split-half check: semi-amplitude of the single wave (period fixed) in each half of the continuous block, and in the
    # 16 scattered exposures taken before it
    blk = np.where(th > 7.5)[0]; h1, h2, pre = blk[:len(blk) // 2], blk[len(blk) // 2:], np.where(th <= 7.5)[0]
    sa = []
    for idx in (h1, h2, pre):
        _, c = chi2(th[idx], D["flux_psf"][idx], D["err_psf"][idx], r["P1_h"], (1,))
        M = design(th[idx], r["P1_h"], (1,)); w = 1 / D["err_psf"][idx] ** 2
        cov = np.linalg.inv((M * w[:, None]).T @ M); a = np.hypot(c[1], c[2])
        sa.append((a, np.sqrt((c[1] ** 2 * cov[1, 1] + c[2] ** 2 * cov[2, 2]) / a ** 2), len(idx)))
    print("split-half check, single-wave semi-amplitude at the fixed period:")
    for lab, (a, e, n) in zip(("first half of the continuous block", "second half of the continuous block", "scattered exposures before the block"), sa):
        print(f"  {lab:38s} {100 * a:.2f} +/- {100 * e:.2f} %  ({n} exposures)")
    print("cross-check, same analysis on the other two flux measurements:")
    for name in list(res)[1:]:
        q = res[name]
        print(f"  {name:45s} P = {q['P_d']:.4f} +/- {q['eP_d']:.4f} d, amplitude {100 * q['amp']:.2f} +/- {100 * q['eamp']:.2f} %")
    a_psf, a_ap, a_pix = (res[k]["amp"] for k in res)
    print(f"  amplitude ratios: aperture/PSF {a_ap / a_psf:.2f}, image-level/PSF {a_pix / a_psf:.2f}")
    phase = ((D["bjd_tdb"] - epoch) / r["P_d"]) % 1.0
    if "--points" in sys.argv:
        print("phase,flux_psf,err_psf,flux_ap,err_ap")
        for k in np.argsort(phase):
            print(f"{phase[k]:.4f},{D['flux_psf'][k]:.5f},{D['err_psf'][k]:.5f},{D['flux_ap'][k]:.5f},{D['err_ap'][k]:.5f}")


if __name__ == "__main__":
    main()
