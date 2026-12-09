#!/usr/bin/env python3
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def percentile(values: list[float], q: float) -> float:
    s = sorted(values)
    if not s:
        raise ValueError("empty list")
    idx = (len(s) - 1) * q / 100.0
    lo = int(math.floor(idx))
    hi = int(math.ceil(idx))
    if lo == hi:
        return s[lo]
    return s[lo] + (s[hi] - s[lo]) * (idx - lo)


def main() -> int:
    with (HERE / "silver_wd_candidates.csv").open(encoding="utf-8", newline="") as f:
        silver_rows = {int(r["source_id"]): r for r in csv.DictReader(f)}

    gaia_by_sid: dict[int, list[dict[str, str]]] = {}
    with (HERE / "gaia_dr4_silver4_epoch_phot.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            gaia_by_sid.setdefault(int(r["source_id"]), []).append(r)

    archival = json.loads((HERE / "archival_followup_summary.json").read_text(encoding="utf-8"))
    candidates = archival["candidates"]

    expected_order = [
        (5266565932888683904, "J0646-7107", 5, 5, 0),
        (5411745104625657344, "J0954-4540", 7, 6, 0),
        (1211746751082986880, "J1513+1840", 0, 0, 0),
        (2212797391765189760, "J2239+6655", 0, 0, 0),
    ]

    assert len(silver_rows) == 4, f"Expected 4 silver candidates, got {len(silver_rows)}"
    total_gaia_transits = sum(len(v) for v in gaia_by_sid.values())
    assert total_gaia_transits == 354, f"Expected 354 Gaia transits, got {total_gaia_transits}"

    print("Gaia DR4 Silver-4 White-Dwarf Deep-Dimming Verification (100% offline)")
    print("=" * 72)

    for sid, short_name, exp_in_win, exp_dq0, exp_flat in expected_order:
        srow = silver_rows[sid]
        grows = gaia_by_sid[sid]
        cand = candidates[str(sid)]
        assert cand["short_name"] == short_name

        gmags = [float(r["g_mag"]) for r in grows if r["g_mag"]]
        q25_raw = percentile(gmags, 25.0)
        max_dg_raw = max(gmags) - q25_raw
        max_dg_clean = float(srow["max_delta_g_mag"])
        flux_drop_pct = 100.0 * float(srow["max_flux_drop_frac"])

        assert len(grows) == int(srow["n_transits_raw"])
        assert abs(q25_raw - float(cand["gaia_dip"]["g_q25"])) < 0.002
        assert abs(max_dg_raw - float(cand["gaia_dip"]["deepest_delta_g"])) < 0.002

        fc = cand["falsification_check"]
        assert fc["n_in_window_external_epochs"] == exp_in_win
        assert fc["n_in_window_dq_zero_verified"] == exp_dq0
        assert fc["n_in_window_flat_within_0p10mag"] == exp_flat
        assert fc["falsification_triggered_ge2_flat"] is False
        assert cand["sparcl_spectroscopy"]["n_spectra_within_7p2_arcsec"] == 0

        z_scores = [ep["z_score"] for ep in fc["in_window_epochs"]]
        z_summary = f"{min(z_scores):.1f}-{max(z_scores):.1f} sigma" if z_scores else "none in-window"
        print(
            f"{short_name} ({sid}) | {srow['regime']} | G={float(srow['phot_g_mean_mag']):.2f} "
            f"| d={float(srow['distance_pc']):.1f} pc | Gaia clean dG=+{max_dg_clean:.2f} mag "
            f"({flux_drop_pct:.1f}% drop, {srow['n_dip_transits']} tr/{srow['n_dip_visits']} vis, "
            f"{float(srow['dip_span_days']):.1f} d)"
        )
        print(
            f"  External in-window: {exp_in_win} epochs ({exp_dq0} mask-verified, {exp_flat} flat, {z_summary}) "
            f"| SPARCL spectra: 0"
        )

    j0646 = candidates["5266565932888683904"]
    j0646_in = {ep["obs_key"]: ep for ep in j0646["falsification_check"]["in_window_epochs"]}
    assert abs(j0646_in["c4d_170222_034323_g"]["delta_mag"] - 1.4066) < 1e-4
    assert abs(j0646_in["c4d_170222_034323_g"]["z_score"] - 73.93) < 0.05
    assert abs(j0646_in["c4d_170224_012811_g"]["delta_mag"] - 1.6221) < 1e-4
    assert abs(j0646_in["c4d_170224_012811_g"]["z_score"] - 31.44) < 0.05
    assert abs(j0646_in["c4d_170530_230905_i"]["delta_mag"] - 0.7742) < 1e-4
    assert abs(j0646_in["c4d_170530_230905_i"]["z_score"] - 28.39) < 0.05

    j0954 = candidates["5411745104625657344"]
    j0954_in = {ep["obs_key"]: ep for ep in j0954["falsification_check"]["in_window_epochs"]}
    assert abs(j0954_in["c4d_190428_003457_r"]["delta_mag"] - 0.2948) < 1e-4
    assert abs(j0954_in["c4d_190428_003457_r"]["z_score"] - 8.96) < 0.05
    assert abs(j0954_in["20190507112454"]["delta_mag"] - 0.3105) < 1e-4
    assert abs(j0954_in["20190508110859"]["delta_mag"] - 0.3153) < 1e-4
    assert abs(j0954_in["20190508110859"]["z_score"] - 11.47) < 0.05

    j1513 = candidates["1211746751082986880"]
    j1513_frames = {fr["obs_key"]: fr for fr in j1513["decam_frames"]}
    assert abs(j1513_frames["c4d_170327_085321_g"]["diff_phot"]["delta_mag_ap2p0"] - 0.2923) < 1e-4
    assert abs(j1513_frames["c4d_170327_085321_g"]["diff_phot"]["z_score"] - 22.16) < 0.05
    assert abs(j1513_frames["c4d_170327_085105_r"]["diff_phot"]["delta_mag_ap2p0"] - 0.3365) < 1e-4
    assert abs(j1513_frames["c4d_170327_085105_r"]["diff_phot"]["z_score"] - 3.75) < 0.05

    j2239 = candidates["2212797391765189760"]
    assert j2239["ps1_dr2_and_ptf"]["ps1_dr2_n_detections"] == 67
    assert j2239["ps1_dr2_and_ptf"]["ptf_level1_n_images"] == 0

    print("-" * 72)
    print("ALL CHECKS PASSED (4/4 candidates, 354 Gaia transits, 0 flat in-window).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
