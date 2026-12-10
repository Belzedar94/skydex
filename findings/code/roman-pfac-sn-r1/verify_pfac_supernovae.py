"""Standalone verification script for Roman PFAC 6-supernova batch (lead: PFAC-SN-R1).

Default mode (offline, stdlib only):
    python3 findings/code/roman-pfac-sn-r1/verify_pfac_supernovae.py

Optional live MAST verification (requires `requests`, `numpy`, `asdf`):
    python3 findings/code/roman-pfac-sn-r1/verify_pfac_supernovae.py --live
Streams pinned NASA Roman L2 `_cal.asdf` files directly in RAM from MAST without
writing raw science frames to disk, independently re-measuring PFAC-SN-R1 before
explosion (F106 WFI18, Day +9) and after explosion (F106 WFI01, Day +61).
"""
from __future__ import annotations

import argparse
import io
import json
import math
from pathlib import Path
from typing import Any, Dict


HERE = Path(__file__).resolve().parent
SUMMARY_PATH = HERE / "pfac_6_supernovae_summary.json"
MAST_DOWNLOAD_URL = "https://mast.stsci.edu/api/v0.1/Download/file"
NJY_AB_ZP = 31.4


def verify_offline(data: Dict[str, Any]) -> None:
    sv = data["survey"]
    transients = data["confirmed_transients"]
    print(f"Survey: {sv['program']}")
    print(
        f"Area: {sv['total_eff_area_deg2']:.6f} deg^2 ({sv['n_patches']} patches) | "
        f"5-sigma diff depth: {sv['median_mag5_diff_ab']:.2f} AB"
    )
    print(
        f"Blind controls: REAL={sv['total_real_candidates']}, "
        f"NULL_EARLY={sv['total_null_early_candidates']}, "
        f"NULL_LATE={sv['total_null_late_candidates']} | "
        f"Multi-band confirmed={sv['confirmed_multiband_count']}, "
        f"Single-band rejected={sv['rejected_single_band_count']}"
    )

    p00_ctrl = data["patches"][0]["blind_sn149014_recovery"]
    print(f"Blind SN_1B_149014 recovery in P00: +{p00_ctrl['max_pos_snr_3px']:.2f} sigma")

    print("\nConfirmed multi-band transients:")
    for t in transients:
        print(
            f"  {t['id']:12s} [{t['tier']:6s}] {t['direction']:6s} "
            f"({t['ra_deg']:.6f}, {t['dec_deg']:+.6f}) "
            f"diff={t['diff_snr_mf']:.2f}s ({t['diff_mag_ab']:.2f} AB) "
            f"dithers={t['dither_pass']} bands={','.join(t['confirmed_bands'])}"
        )

    r1 = transients[0]
    assert r1["id"] == "PFAC-SN-R1"
    f106 = r1["band_summaries"]["F106"]
    f184 = r1["band_summaries"]["F184"]
    print(
        f"\nLead PFAC-SN-R1 check: F106 {f106['mags'][0]:.2f} ({f106['snrs'][0]:.2f}s) -> "
        f"{f106['mags'][1]:.2f} AB ({f106['snrs'][1]:.2f}s); "
        f"F184 {f184['mags'][0]:.2f} ({f184['snrs'][0]:.2f}s) -> "
        f"{f184['mags'][1]:.2f} AB ({f184['snrs'][1]:.2f}s)"
    )

    assert sv["total_null_early_candidates"] == 0
    assert sv["total_null_late_candidates"] == 0
    assert sv["confirmed_multiband_count"] == 6
    assert p00_ctrl["max_pos_snr_3px"] >= 7.0
    assert f106["snrs"][0] < 2.0 and f106["snrs"][1] > 20.0
    assert f184["snrs"][0] < 2.0 and f184["snrs"][1] > 5.0
    print("\nALL OFFLINE CHECKS PASSED.")


def verify_live_r1(data: Dict[str, Any]) -> None:
    import asdf
    import numpy as np
    import requests

    r1 = data["confirmed_transients"][0]
    ra0, dec0 = r1["ra_deg"], r1["dec_deg"]
    key_obs = [
        ("BEFORE (Day +9, WFI18 F106)", "r0108406001001001001_0009_wfi18_f106"),
        ("EXPLODED (Day +61, WFI01 F106)", "r0108413001001001004_0001_wfi01_f106"),
    ]
    print("\n--- LIVE RAM-STREAMING VERIFICATION FROM MAST (PFAC-SN-R1) ---")
    for label, obs_id in key_obs:
        uri = f"mast:ROMAN/product/{obs_id}_cal.asdf"
        resp = requests.get(MAST_DOWNLOAD_URL, params={"uri": uri}, timeout=90)
        resp.raise_for_status()
        with asdf.open(io.BytesIO(resp.content), lazy_load=False) as af:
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
            ann = (rr >= 7.0) & (rr <= 14.0) & np.isfinite(box) & (dqb == 0)
            bg = float(np.median(box[ann]))
            sig = float(1.4826 * np.median(np.abs(box[ann] - bg)))
            ap = (rr <= 3.0) & np.isfinite(box) & (dqb == 0)
            area_sr = float(rom["meta"]["photometry"]["pixel_area"])
            mjy_sr_to_njy = area_sr * 1e15
            flux_njy = float(np.sum(box[ap] - bg)) * mjy_sr_to_njy
            err_njy = sig * math.sqrt(int(np.sum(ap))) * mjy_sr_to_njy
            snr = flux_njy / max(err_njy, 1e-6)
            mag = NJY_AB_ZP - 2.5 * math.log10(max(1e-6, flux_njy))
            dq_nz = int(np.sum(dqb[rr <= 3.0] != 0))
            print(
                f"  {label}: flux(r=3)={flux_njy:.1f}+/-{err_njy:.1f} nJy "
                f"(SNR={snr:.2f}, mag={mag:.3f} AB, DQ_nz={dq_nz})"
            )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--live",
        action="store_true",
        help="Re-stream 2 pinned Roman L2 F106 frames for PFAC-SN-R1 directly in RAM from MAST",
    )
    args = ap.parse_args()
    data = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    verify_offline(data)
    if args.live:
        verify_live_r1(data)


if __name__ == "__main__":
    main()
