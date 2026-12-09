"""Which star is dimming? Pixel-level source test for a transit candidate.

Per sector (TESScut 11x11 FFI cutouts, background NOT subtracted by TESScut):
  1. subtract a per-frame sky level (median of the faintest 30% of pixels);
  2. for every transit, fit a straight line per pixel to the frames just before and
     after it and measure the light lost during the transit (e-/s per pixel);
     average over transits with inverse-variance weights -> loss map + error map;
  3. model the direct image as Gaussian PSFs at the Gaia DR3 positions (G < 17.5
     inside the cutout, proper motion propagated) with fluxes from Gaia G, fitting a
     common PSF width, a common position offset and a flux scale;
  4. for each star k, fit loss_map = a_k * PSF_k and record chi^2. The star whose
     PSF best explains where the light was lost is the likely source; for a
     neighbour, a_k / flux_k is the eclipse depth it would need.
Chi^2 is summed over sectors per hypothesis (the source is the same star every year).

Usage: python pixel_source_test.py <TIC> [signal_number]
"""
import io
import json
import os
import sys
import urllib.parse
import urllib.request

import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.table import Table
from astropy.wcs import WCS
from scipy.optimize import least_squares

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ph.config import RESULTS, WORK  # noqa: E402

tic_id = int(sys.argv[1])
kk = int(sys.argv[2]) if len(sys.argv) > 2 else 1
fit = json.load(open(os.path.join(RESULTS, "deep", f"TIC{tic_id}_s{kk}_fit.json")))
P, T0, T14 = fit["P"]["median"], fit["t0_btjd"]["median"], fit["T14_h"]["median"] / 24
depth_lc = fit["k"]["median"] ** 2
star = pd.read_csv(os.path.join(WORK, "tic_d60_T11.5_dwarfs.csv")).set_index("ID").loc[tic_id]
gaia_id = int(star["GAIA"])

q = ("SELECT source_id, ra, dec, pmra, pmdec, phot_g_mean_mag FROM gaiadr3.gaia_source WHERE 1=CONTAINS("
     f"POINT('ICRS', ra, dec), CIRCLE('ICRS', {star.ra}, {star.dec}, {200 / 3600})) AND phot_g_mean_mag < 20.5")
url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
    {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q})
gaia = Table.read(io.BytesIO(urllib.request.urlopen(url, timeout=180).read()), format="csv").to_pandas()
gaia["pmra"] = gaia.pmra.fillna(0); gaia["pmdec"] = gaia.pmdec.fillna(0)
hit = np.where(gaia.source_id.values == gaia_id)[0]
if hit.size:
    it = hit[0]
else:  # TIC carries the Gaia DR2 id; fall back to the brightest DR3 source within 10"
    sep0 = np.hypot((gaia.ra - star.ra) * np.cos(np.radians(star.dec)), gaia.dec - star.dec) * 3600
    near = np.where(sep0 < 10)[0]
    it = near[np.argmin(gaia.phot_g_mean_mag.values[near])]
print(f"target = Gaia DR3 {gaia.source_id.values[it]} (G {gaia.phot_g_mean_mag.values[it]:.2f}); {len(gaia)} Gaia stars with G < 20.5 within 200\"")


def psf_stack(xs, ys, sig, shape):
    yy, xx = np.indices(shape)
    return np.exp(-((xx[None] - xs[:, None, None]) ** 2 + (yy[None] - ys[:, None, None]) ** 2) / (2 * sig ** 2))


chi_total = np.zeros(len(gaia))
per_sector = []
for path in sorted(p for p in os.listdir(os.path.join(WORK, "tesscut")) if p.startswith(f"tic{tic_id}_s") and p.endswith("_11px.fits")):
    sec = int(path.split("_s")[1][:4])
    with fits.open(os.path.join(WORK, "tesscut", path)) as h:
        d = h[1].data
        wcs = WCS(h[2].header)
        t, flux, qual = d["TIME"], d["FLUX"].astype(float), d["QUALITY"]
    good = (qual == 0) & np.isfinite(t) & np.all(np.isfinite(flux), axis=(1, 2))
    t, flux = t[good], flux[good]
    if t.size < 100 or np.nanmax(np.nanmedian(flux, axis=0)) <= 0:
        continue
    sky = np.array([np.median(np.sort(fr.ravel())[: int(0.3 * fr.size)]) for fr in flux])
    flux = flux - sky[:, None, None]
    direct = np.median(flux, axis=0)
    shape = direct.shape
    # Gaia positions at this sector's epoch
    yr = 2014.0 + (np.median(t) + 2457000 - 2456658.5) / 365.25
    dt = yr - 2016.0
    ra = gaia.ra + gaia.pmra * dt / 3.6e6 / np.cos(np.radians(gaia.dec))
    dec = gaia.dec + gaia.pmdec * dt / 3.6e6
    px, py = wcs.world_to_pixel_values(ra.values, dec.values)
    inside = (px > -2) & (px < shape[1] + 1) & (py > -2) & (py < shape[0] + 1)
    idx = np.where(inside)[0]
    if it not in idx:
        continue
    relflux = 10 ** (-0.4 * (gaia.phot_g_mean_mag.values[idx] - gaia.phot_g_mean_mag.values[it]))

    def model_direct(p):
        sig, dx, dy, scale, bg = p
        stack = psf_stack(px[idx] + dx, py[idx] + dy, sig, shape)
        return scale * np.tensordot(relflux, stack, axes=1) + bg

    sol = least_squares(lambda p: (model_direct(p) - direct).ravel(), [0.9, 0, 0, direct.max(), 0],
                        bounds=([0.4, -1.5, -1.5, 0, -1e4], [2.5, 1.5, 1.5, 1e7, 1e4]))
    sig, dx, dy, scale, bg = sol.x
    stack = psf_stack(px[idx] + dx, py[idx] + dy, sig, shape)
    # light lost during transits, per pixel
    ep = np.round((t - T0) / P)
    losses, variances = [], []
    for e in np.unique(ep):
        tc = T0 + e * P
        intr = np.abs(t - tc) < 0.5 * T14
        side = (np.abs(t - tc) > 0.75 * T14) & (np.abs(t - tc) < 0.75 * T14 + 0.3)
        if intr.sum() < 2 or np.sum(side & (t < tc)) < 3 or np.sum(side & (t > tc)) < 3:
            continue
        A = np.vstack([np.ones(side.sum()), t[side] - tc]).T
        y = flux[side].reshape(side.sum(), -1)
        coef, *_ = np.linalg.lstsq(A, y, rcond=None)
        pred = np.vstack([np.ones(intr.sum()), t[intr] - tc]).T @ coef
        loss = np.mean(pred - flux[intr].reshape(intr.sum(), -1), axis=0)
        var = np.var(y - A @ coef, axis=0, ddof=2) / intr.sum() + 1e-12
        losses.append(loss); variances.append(var)
    if len(losses) < 2:
        continue
    losses, variances = np.array(losses), np.array(variances)
    w = 1 / variances
    loss = (np.sum(w * losses, axis=0) / np.sum(w, axis=0)).reshape(shape)
    err = (1 / np.sqrt(np.sum(w, axis=0))).reshape(shape)
    # inflate errors by the scatter between transits if it exceeds the formal errors
    chi_between = np.sum(w * (losses - loss.ravel()) ** 2, axis=0) / max(len(losses) - 1, 1)
    err = err * np.sqrt(np.maximum(1.0, np.median(chi_between)))
    m = np.ones(shape, bool)
    chis, amps = [], []
    for j in range(len(idx)):
        M = stack[j]
        a = np.sum(M * loss / err ** 2) / np.sum(M ** 2 / err ** 2)
        chis.append(np.sum(((loss - a * M) / err) ** 2))
        amps.append(a)
    chis = np.array(chis); amps = np.array(amps)
    j_t = list(idx).index(it)
    star_flux_t = scale * relflux[j_t] * 2 * np.pi * sig ** 2
    depth_target = amps[j_t] * 2 * np.pi * sig ** 2 / star_flux_t
    full = np.full(len(gaia), np.nan); full[idx] = chis
    chi_total = np.where(np.isfinite(full), chi_total + full, chi_total + np.nan)
    best = idx[np.argmin(chis)]
    snr_total = np.sum(loss) / np.sqrt(np.sum(err ** 2))
    rec = {"sector": sec, "n_transits": int(len(losses)), "psf_sigma_px": float(sig),
           "loss_total_snr": float(snr_total), "depth_if_on_target_ppm": float(depth_target * 1e6),
           "chi2_target": float(chis[j_t]), "best_source_gaia": int(gaia.source_id.values[best]),
           "best_source_sep_arcsec": float(np.hypot((ra.values[best] - ra.values[it]) * np.cos(np.radians(dec.values[it])),
                                                     dec.values[best] - dec.values[it]) * 3600),
           "best_source_G": float(gaia.phot_g_mean_mag.values[best]),
           "delta_chi2_target_minus_best": float(chis[j_t] - chis.min())}
    nearest = [j for j in np.argsort(np.hypot(px[idx] - px[it], py[idx] - py[it]))[1:6]]
    rec["nearest_neighbours"] = [{"G": float(gaia.phot_g_mean_mag.values[idx[j]]),
                                  "sep_arcsec": float(np.hypot(px[idx[j]] - px[it], py[idx[j]] - py[it]) * 21.0),
                                  "delta_chi2_vs_target": float(chis[j] - chis[j_t])} for j in nearest]
    per_sector.append(rec)
    print(f"S{sec}: {rec['n_transits']} transits, total light-loss S/N {snr_total:.1f}; on-target depth {depth_target * 1e6:.0f} ppm; "
          f"best-matching star: {'TARGET' if best == it else 'neighbour'} (G {rec['best_source_G']:.1f}, {rec['best_source_sep_arcsec']:.0f}\"), "
          f"target worse by Δχ² = {rec['delta_chi2_target_minus_best']:.1f}")
    print("      nearest stars (G, sep, how much worse than the target): " + "; ".join(
        f"G{n['G']:.1f} {n['sep_arcsec']:.0f}\" {n['delta_chi2_vs_target']:+.1f}" for n in rec["nearest_neighbours"]))

ok = np.isfinite(chi_total)
print("\nAll sectors combined (same source every year):")
order = np.argsort(np.where(ok, chi_total, np.inf))
sep = np.hypot((gaia.ra - gaia.ra[it]) * np.cos(np.radians(gaia.dec[it])), gaia.dec - gaia.dec[it]) * 3600
for j in order[:6]:
    print(f"   {'TARGET   ' if j == it else 'neighbour'} G {gaia.phot_g_mean_mag[j]:5.2f}  sep {sep[j]:5.1f}\"  total χ² {chi_total[j]:.1f}"
          f"  (Δχ² vs best {chi_total[j] - chi_total[order[0]]:+.1f})")
json.dump({"per_sector": per_sector, "combined": [{"gaia": int(gaia.source_id[j]), "G": float(gaia.phot_g_mean_mag[j]),
            "sep_arcsec": float(sep[j]), "chi2": float(chi_total[j]), "is_target": bool(j == it)} for j in order[:15] if ok[j]]},
          open(os.path.join(RESULTS, "deep", f"TIC{tic_id}_pixel_source_test.json"), "w"), indent=1)
