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
from typing import Any, Dict, List


DATA_PATH = Path(__file__).resolve().parent / "l2_photometry_summary.json"
MAST_DOWNLOAD_URL = "https://mast.stsci.edu/api/v0.1/Download/file"
NJY_AB_ZP = 31.4


def verify_offline(data: Dict[str, Any]) -> None:
    tgt = data["target"]
    coadds = data["f158_2dither_coadds"]
    singles = [m for m in data["single_exposure_l2_measurements"] if m.get("included", True)]
    excluded = [m for m in data["single_exposure_l2_measurements"] if not m.get("included", True)]

    print(f"Target: {tgt['working_name']} ({tgt['id']})")
    print(f"Coords: RA={tgt['ra_deg']:.6f} deg, Dec={tgt['dec_deg']:+.6f} deg (PID {tgt['proposal_id']} {tgt['field']})")

    # 1. Verify 2-dither F158 coadd fade (Day +13 peak -> Day +61 tail)
    peak = min(coadds, key=lambda x: x["mag_ab"])
    last = coadds[-1]
    dmag_coadd = last["mag_ab"] - peak["mag_ab"]
    dmag_err = math.hypot(last["merr_ab"], peak["merr_ab"])
    flux_drop_pct = 100.0 * (1.0 - last["flux_njy"] / peak["flux_njy"])
    sig_coadd = (peak["flux_njy"] - last["flux_njy"]) / math.hypot(peak["err_njy"], last["err_njy"])
    print(
        f"\n[1] F158 2-dither L2 coadd fade (Day +{peak['dt_days']:.0f} -> +{last['dt_days']:.0f}): "
        f"{peak['mag_ab']:.2f}+/-{peak['merr_ab']:.2f} -> {last['mag_ab']:.2f}+/-{last['merr_ab']:.2f} AB "
        f"(dmag = +{dmag_coadd:.2f} +/- {dmag_err:.2f}, -{flux_drop_pct:.1f}% flux, {sig_coadd:.1f} sigma)"
    )

    # 2. Verify F129 single-exposure L2 fade (Day +2.5 -> Day +60.7)
    f129 = sorted([m for m in singles if m["filter"] == "F129"], key=lambda x: x["dt_days"])
    dmag_129 = f129[-1]["mag_ap3"] - f129[0]["mag_ap3"]
    derr_129 = math.hypot(f129[-1]["merr"], f129[0]["merr"])
    sig_129 = (f129[0]["flux_njy"] - f129[-1]["flux_njy"]) / math.hypot(f129[0]["err_njy"], f129[-1]["err_njy"])
    print(
        f"[2] F129 single-exposure L2 fade (Day +{f129[0]['dt_days']:.1f} -> +{f129[-1]['dt_days']:.1f}): "
        f"{f129[0]['mag_ap3']:.2f}+/-{f129[0]['merr']:.2f} -> {f129[-1]['mag_ap3']:.2f}+/-{f129[-1]['merr']:.2f} AB "
        f"(dmag = +{dmag_129:.2f} +/- {derr_129:.2f}, {sig_129:.1f} sigma)"
    )

    # 3. Verify 5-band peak SED near peak (F087 vs F129/F158 vs F184)
    f087 = [m for m in singles if m["filter"] == "F087"][0]
    f158_pk = min([m for m in singles if m["filter"] == "F158"], key=lambda x: x["mag_ap3"])
    f184_0 = [m for m in singles if m["filter"] == "F184"][0]
    blue_cliff = f087["mag_ap3"] - f158_pk["mag_ap3"]
    blue_err = math.hypot(f087["merr"], f158_pk["merr"])
    red_drop = f184_0["mag_ap3"] - f158_pk["mag_ap3"]
    red_err = math.hypot(f184_0["merr"], f158_pk["merr"])
    print(
        f"[3] Peaked NIR SED near max light:\n"
        f"    F087 (0.87 um) = {f087['mag_ap3']:.2f} +/- {f087['merr']:.2f} AB ({f087['flux_njy']:.1f} nJy)\n"
        f"    F129 (1.29 um) = {f129[0]['mag_ap3']:.2f} +/- {f129[0]['merr']:.2f} AB ({f129[0]['flux_njy']:.1f} nJy)\n"
        f"    F158 (1.58 um) = {f158_pk['mag_ap3']:.2f} +/- {f158_pk['merr']:.2f} AB ({f158_pk['flux_njy']:.1f} nJy)\n"
        f"    F184 (1.84 um) = {f184_0['mag_ap3']:.2f} +/- {f184_0['merr']:.2f} AB ({f184_0['flux_njy']:.1f} nJy)\n"
        f"    Blue cliff (F087 - F158) = +{blue_cliff:.2f} +/- {blue_err:.2f} mag\n"
        f"    Red drop   (F184 - F158) = +{red_drop:.2f} +/- {red_err:.2f} mag"
    )

    # 4. Verify detector independence & astrometric stability
    dets = sorted(set(m["detector"] for m in singles))
    dras = [m["dra_mas"] for m in singles if m["dra_mas"] is not None]
    ddecs = [m["ddec_mas"] for m in singles if m["ddec_mas"] is not None]
    ra_rms = math.sqrt(sum((x - sum(dras) / len(dras)) ** 2 for x in dras) / len(dras))
    dec_rms = math.sqrt(sum((y - sum(ddecs) / len(ddecs)) ** 2 for y in ddecs) / len(ddecs))
    print(
        f"[4] Detector independence & astrometry: {len(dets)} WFI chips ({', '.join(dets)}), "
        f"centroid RMS = ({ra_rms:.1f}, {dec_rms:.1f}) mas over 61 d"
    )
    print(f"[5] Excluded frames: {len(excluded)} ({', '.join(m['obs_id'] for m in excluded)})")

    assert len(dets) == 5, "Expected 5 independent WFI detectors"
    assert dmag_coadd > 0.50 and sig_coadd > 4.0, "Expected >4 sigma F158 fade"
    assert dmag_129 > 0.80 and sig_129 > 4.0, "Expected >4 sigma F129 fade"
    assert blue_cliff > 1.0 and red_drop > 1.0, "Expected >1 mag blue and red spectral drops"
    print("\nALL OFFLINE CHECKS PASSED.")


def verify_live_subset(data: Dict[str, Any]) -> None:
    import asdf
    import numpy as np
    import requests

    tgt = data["target"]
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
            ap = rr <= 3.0
            area_sr = float(rom["meta"]["photometry"]["pixel_area"])
            mjy_sr_to_njy = area_sr * 1e15
            flux_njy = float(np.sum(box[ap] - bg)) * mjy_sr_to_njy
            err_njy = sig * math.sqrt(int(np.sum(ap))) * mjy_sr_to_njy
            mag = NJY_AB_ZP - 2.5 * math.log10(max(1e-6, flux_njy))
            print(f"  LIVE {obs_id}: flux={flux_njy:.1f}+/-{err_njy:.1f} nJy, mag={mag:.3f} AB, dnu={int(np.sum((dqb[ap]&1)!=0))}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true", help="Re-stream 3 pinned Roman L2 frames in RAM from MAST")
    args = ap.parse_args()
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    verify_offline(data)
    if args.live:
        verify_live_subset(data)


if __name__ == "__main__":
    main()
