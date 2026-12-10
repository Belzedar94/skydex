"""Standalone verification script for Roman PFAC transient candidate SN_1B_149014.

Default mode (offline, stdlib only):
    python3 findings/code/roman-pfac-sn149014/verify_roman_pfac_sn149014.py

Optional live MAST verification (requires `requests`, `numpy`, `asdf`):
    python3 findings/code/roman-pfac-sn149014/verify_roman_pfac_sn149014.py --live
Streams pinned NASA Roman L2 `_cal.asdf` files directly in RAM from MAST without
writing raw science frames to disk.
"""
from __future__ import annotations

import argparse
import io
import json
import math
from pathlib import Path
from typing import Any, Dict


HERE = Path(__file__).resolve().parent
CAL_PATH = HERE / "calibrated_5band_tighten.json"
MAST_DOWNLOAD_URL = "https://mast.stsci.edu/api/v0.1/Download/file"
NJY_AB_ZP = 31.4


def verify_offline(cal: Dict[str, Any]) -> None:
    tgt = cal["target"]
    lc = cal["lightcurve_5band_chip_zp_calibrated"]
    zp = cal["differential_chip_zp_calibration"]
    fits = cal["template_fits_chip_zp_calibrated"]

    print(f"Target: SN_1B_149014 (roman-pfac-sn149014)")
    print(f"Coords: RA={tgt['ra_deg']:.6f} deg, Dec={tgt['dec_deg']:+.6f} deg | Clean L2 frames: {cal['n_clean_exposures']}")

    by_f: Dict[str, list] = {}
    for row in lc:
        by_f.setdefault(row["filter"], []).append(row)
    for k in by_f:
        by_f[k].sort(key=lambda x: x["dt_days"])

    f129 = by_f["F129"]
    f158 = by_f["F158"]
    dm129 = f129[-1]["r2p5_cal"]["mag_tot"] - f129[0]["r2p5_cal"]["mag_tot"]
    er129 = math.hypot(f129[-1]["r2p5_cal"]["merr"], f129[0]["r2p5_cal"]["merr"])
    dm158 = f158[-1]["r2p5_cal"]["mag_tot"] - f158[0]["r2p5_cal"]["mag_tot"]
    er158 = math.hypot(f158[-1]["r2p5_cal"]["merr"], f158[0]["r2p5_cal"]["merr"])
    print(f"\n[1] Chip-ZP calibrated L2 fades (r=2.5 px EE-corrected):")
    print(f"    F129 (+{f129[0]['dt_days']:.1f}d -> +{f129[-1]['dt_days']:.1f}d): dmag = +{dm129:.3f} +/- {er129:.3f} ({dm129/er129:.1f} sigma)")
    print(f"    F158 (+{f158[0]['dt_days']:.1f}d -> +{f158[-1]['dt_days']:.1f}d): dmag = +{dm158:.3f} +/- {er158:.3f} ({dm158/er158:.1f} sigma)")

    print("\n[2] 17-star differential chip-ZP control RMS:")
    for flt in ("F158", "F129", "F106", "F184"):
        info = zp.get(flt, {})
        rms = info.get("post_cal_bright_star_rms_mag")
        raw = info.get("raw_chip_to_chip_rms_mag")
        print(f"    {flt}: raw chip RMS = {raw:.4f} mag -> post-cal bright-star RMS = {rms:.4f} mag")

    main_fit = fits["cal_r2p5_plus_d9_masked_psf"]
    ia = main_fit["sn_ia"]
    mc = main_fit["model_comparison"]
    p_bic = mc.get("bic_only_probs", {}).get("P_SN_total")
    p_phys = mc.get("phys_prior_probs", {}).get("P_SN_total")
    print(f"\n[3] 5-band template fit (N={main_fit['n_obs']}): Type Ia z = {ia['z']:.3f}, BIC = {ia['bic']:.2f}, P_SN(BIC) = {p_bic:.4f}, P_SN(phys) = {p_phys:.4f}")

    assert cal["n_clean_exposures"] >= 45
    assert dm129 > 0.70 and dm129 / er129 > 5.0
    assert dm158 > 0.45 and dm158 / er158 > 4.5
    print("\nALL OFFLINE CHECKS PASSED.")


def verify_live_subset(cal: Dict[str, Any]) -> None:
    import asdf
    import numpy as np
    import requests

    tgt = cal["target"]
    ra0, dec0 = tgt["ra_deg"], tgt["dec_deg"]
    key_obs = [
        "r0108402002001001001_0011_wfi16_f158",
        "r0108408002001001001_0009_wfi17_f158",
        "r0108413002001002001_0002_wfi18_f158",
    ]
    print("\n--- LIVE RAM-STREAMING VERIFICATION FROM MAST ---")
    for obs_id in key_obs:
        uri = f"mast:ROMAN/product/{obs_id}_cal.asdf"
        r = requests.get(MAST_DOWNLOAD_URL, params={"uri": uri}, timeout=90)
        r.raise_for_status()
        with asdf.open(io.BytesIO(r.content), lazy_load=False) as af:
            rom = af.tree["roman"]
            img = np.asarray(rom["data"], dtype=np.float64)
            dq = np.asarray(rom["dq"], dtype=np.uint32)
            wcs = rom["meta"]["wcs"]
            px, py = [float(v) for v in wcs.invert(ra0, dec0)]
            ix, iy = int(round(px)), int(round(py))
            box = img[iy - 16 : iy + 17, ix - 16 : ix + 17]
            dqb = dq[iy - 16 : iy + 17, ix - 16 : ix + 17]
            yy, xx = np.mgrid[iy - 16 : iy + 17, ix - 16 : ix + 17]
            rr = np.hypot(xx - px, yy - py)
            ann = (rr >= 7.0) & (rr <= 14.0) & np.isfinite(box) & ((dqb & 1) == 0)
            bg = float(np.median(box[ann]))
            sig = float(1.4826 * np.median(np.abs(box[ann] - bg)))
            ap = rr <= 2.5
            area_sr = float(rom["meta"]["photometry"]["pixel_area"])
            mjy_sr_to_njy = area_sr * 1e15
            flux_njy = float(np.sum(box[ap] - bg)) * mjy_sr_to_njy
            err_njy = sig * math.sqrt(int(np.sum(ap))) * mjy_sr_to_njy
            mag = NJY_AB_ZP - 2.5 * math.log10(max(1e-6, flux_njy))
            print(f"  LIVE {obs_id}: flux_raw(r=2.5)={flux_njy:.1f}+/-{err_njy:.1f} nJy, mag={mag:.3f} AB")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true", help="Re-stream 3 pinned Roman L2 frames in RAM from MAST")
    args = ap.parse_args()
    cal = json.loads(CAL_PATH.read_text(encoding="utf-8"))
    verify_offline(cal)
    if args.live:
        verify_live_subset(cal)


if __name__ == "__main__":
    main()
