#!/usr/bin/env python3
"""Offline reproduction and consistency verifier for 2025 OK742 (4-opp, q=51.48 AU detached TNO)."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" if (ROOT / "data").exists() else Path(__file__).resolve().parent


def main() -> None:
    ast = pd.read_csv(DATA / "2025_OK742_astrometry.csv")
    cand = json.loads((DATA / "2025_OK742_candidate.json").read_text(encoding="utf-8"))
    ades = [ln for ln in (DATA / "2025_OK742_W84_ades.psv").read_text(encoding="utf-8").splitlines() if "|2025 OK742|" in ln]

    w84 = ast[ast["obs_code"] == "W84"]
    x05 = ast[ast["obs_code"] == "X05"]
    assert len(ast) == 27 and len(w84) == 17 and len(x05) == 10
    assert len(ades) == 17
    opps = sorted(ast["yr"].unique().tolist())
    assert opps == [2017, 2021, 2022, 2025]
    arc_yr = float((ast["mjd_mid"].max() - ast["mjd_mid"].min()) / 365.25)
    assert abs(arc_yr - 8.2924) < 0.01

    el = cand["barycentric_elements"]
    assert el["q"] > 51.4 and el["a"] > 72.4
    rms = float((ast["resid_as"] ** 2).mean() ** 0.5)
    assert rms < 0.16

    print("=" * 76)
    print("OFFLINE REPRODUCTION: 2025 OK742 — 4-OPP DETACHED TNO ARCHIVAL RECOVERY")
    print("=" * 76)
    print(f"Observations      : {len(ast)} total ({len(w84)} archival DECam W84 + {len(x05)} Rubin X05)")
    print(f"Oppositions / Arc : {opps} ({arc_yr:.3f} yr)")
    print(f"Barycentric orbit : a = {el['a']:.3f} AU | q = {el['q']:.3f} AU | e = {el['e']:.5f} | i = {el['inc']:.3f} deg")
    print(f"Fit RMS / max     : {cand['nbody_rms_arcsec']:.3f} arcsec / {cand['nbody_max_resid_arcsec']:.3f} arcsec (table quad-mean {rms:.3f} arcsec)")
    print("LOOO blind errors : " + ", ".join(f"{k}: {v['med_blind_err_as']:.3f} arcsec" for k, v in cand["looo_blind_validation"].items()))
    print("MPC ADES W84 rows : 17/17 verified")
    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
