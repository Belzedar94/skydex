"""Aggregate lane-9 census + per-target HRCCS results into results/lane9_hrccs_results.json."""
import glob
import json
import os
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lane9_hrccs"

census = json.load(open(DATA / "census" / "census_summary.json"))
downloads = {}
for d in sorted(glob.glob(str(DATA / "espresso_*"))):
    fs = glob.glob(d + "/*.fits")
    downloads[os.path.basename(d)] = dict(n_files=len(fs), MB_on_disk=round(sum(os.path.getsize(f) for f in fs) / 1e6, 1))
targets = {}
for f in sorted(glob.glob(str(DATA / "results_*.json"))):
    r = json.load(open(f))
    r["phase_coverage"].pop("phases", None)
    targets[r["target"]] = r
out = dict(
    lane="9 - high-resolution ground-based spectroscopy (ESO archive HRCCS)",
    date="2026-12",
    archive_census=dict(source="ESO Science Archive TAP ivoa.ObsCore (https://archive.eso.org/tap_obs), public Phase 3 products",
                        per_target=census,
                        carmenes_dr1="CARMENES DR1 archive (carmenes.cab.inta-csic.es) timed out from this host; not used",
                        notes="Wolf 1069 (dec +58) has no ESO Phase 3 spectra; it is a CARMENES-only target."),
    downloads=dict(method="HTTP byte-range slices (640-790 nm; WAVE/FLUX/ERR/QUAL) of ESO ESPRESSO S1D ADP products, "
                          "re-written as FITS with original primary headers",
                   per_dataset=downloads,
                   total_MB=round(sum(v["MB_on_disk"] for v in downloads.values()), 1)),
    targets=targets,
    robustness_ccf_baseline_removed={t: json.load(open(DATA / f"robust_{t}.json")) for t in targets
                                     if (DATA / f"robust_{t}.json").exists()},
    cross_window_consistency=json.load(open(DATA / "consistency.json")) if (DATA / "consistency.json").exists() else None,
    telluric_track_diagnostic=json.load(open(DATA / "diag_telluric_track.json"))
    if (DATA / "diag_telluric_track.json").exists() else None,
    verdict=dict(
        detections=[],
        summary="No planet-frame signal passes all of: S/N>=3, phase-shuffle FAP<0.01, cyclic-ephemeris FAP<0.01, "
                "physically possible implied radius, and cross-window (grey-reflector) consistency. All results "
                "are upper limits; archival ESPRESSO limits are 3-5e-4 (reflected light) and 3e-3 to 4e-2 (O2), "
                "1e3-5e4 times above the expected contrast of the planets.")
)
json.dump(out, open(ROOT / "results" / "lane9_hrccs_results.json", "w"), indent=1)
print(json.dumps({k: {"n": v["n_spectra"], "lim_full": v["expectation"]["archive_3sig_limit_full"],
                      "lim_o2": v["expectation"]["archive_3sig_limit_o2"],
                      "expected": v["expectation"]["eps_full_phase_expected"]} for k, v in targets.items()}, indent=1))
print("downloads", out["downloads"]["total_MB"], "MB")

# ---- markdown tables for the report ----
rows = []
for k, v in targets.items():
    e = v["expectation"]
    c = v["ccf"]
    inj = {(d["template"], round(d["kp_inj"], 1)): d for d in v["injection_recovery"]}
    thr = [d["throughput"] for d in v["injection_recovery"] if d["template"] == "full"]
    rows.append(f"| {v['planet']} | {v['n_spectra']} | {v['total_exptime_h']:.1f} | {v['median_snr']:.0f} | "
                f"{v['phase_coverage']['n_bins_10_filled']}/10 | {c['full']['best_physical']['snr']:.2f} "
                f"(FAP {c['full']['best_physical']['fap_phase_shuffle']:.2f}/{c['full']['best_physical']['fap_cyclic_ephemeris']:.2f}) | "
                f"{c['o2']['best_physical']['snr']:.2f} (FAP {c['o2']['best_physical']['fap_phase_shuffle']:.2f}/{c['o2']['best_physical']['fap_cyclic_ephemeris']:.2f}) | "
                f"{min(thr):.2f}-{max(thr):.2f} | {e['archive_3sig_limit_full']:.1e} | {e['archive_3sig_limit_o2']:.1e} | "
                f"{v['photon_noise_sigma_eps_at_kp_sin60']['full'] * 3:.1e} | {e['eps_full_phase_expected']:.1e} | "
                f"{e['factor_above_expected_full']:.0f} |")
print("\n".join(rows))
for k, v in targets.items():
    print("\n##", k, "windows")
    for name, d in v["ccf"].items():
        b = d["best_physical"]
        print(f"| {name} | {b['snr']:.2f} | {b['kp']:.0f} | {b['vsys']:.1f} | {b['fap_phase_shuffle']:.3f} | "
              f"{b['fap_cyclic_ephemeris']:.3f} | {b['implied_radius_Re_if_real_Ag0p3']:.0f} | {d['sigma_eps_emp_at_kp_sin60']:.1e} |")
    p = v["elt_andes_projection_hours_for_5sigma"]
    print("ELT:", {kk: f"{vv:.2g}" for kk, vv in p.items() if kk != "assumptions"})
    print("band:", json.dumps(v["band_tests"])[:1500])
    print("sysrem:", {kk: (round(vv["best_phys_snr"], 2), f"{vv['sigma_eps_emp']:.1e}") for kk, vv in v["sysrem_sweep_full"].items()})
    print("check:", v["injection_at_limit_check"], "eph:", v["ephemeris"]["rv_fit"])
