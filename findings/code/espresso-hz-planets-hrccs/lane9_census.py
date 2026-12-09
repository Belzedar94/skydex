"""Lane 9 — ESO Science Archive census of high-resolution spectra for nearby HZ-planet hosts.

Queries ivoa.ObsCore on https://archive.eso.org/tap_obs (public Phase 3 products) per target cone
(radius sized to cover proper motion over 2003-2026) and writes per-target ECSV + a JSON summary.
"""
import json
import pathlib
import time

import numpy as np
import pyvo

OUT = pathlib.Path(__file__).resolve().parents[1] / "data" / "lane9_hrccs" / "census"
OUT.mkdir(parents=True, exist_ok=True)
TARGETS = {  # name: (ra_deg, dec_deg at ~2014 epoch, radius_deg covering 2003-2026 proper motion)
    "Proxima Cen": (217.4220, -62.6760, 0.06), "Barnard's Star": (269.4497, 4.733, 0.06),
    "Ross 128": (176.9370, 0.8010, 0.04), "Teegarden's Star": (43.2583, 16.8770, 0.05),
    "GJ 1002": (1.6740, -7.5410, 0.04), "Wolf 1069": (306.522, 58.573, 0.03),
    "LHS 1140": (11.2474, -15.2713, 0.03), "HD 20794": (49.9817, -43.0698, 0.04),
    "tau Ceti": (26.0170, -15.9375, 0.04), "GJ 887": (346.4661, -35.853, 0.06),
    "GJ 1061": (53.9990, -44.5114, 0.03), "TRAPPIST-1": (346.6223, -5.0414, 0.03)}
INSTR = ("HARPS", "ESPRESSO", "UVES", "CRIRES", "NIRPS", "FEROS")


def main():
    tap = pyvo.dal.TAPService("https://archive.eso.org/tap_obs")
    summary = {}
    for name, (ra, de, r) in TARGETS.items():
        q = f"""SELECT target_name, instrument_name, dp_id, dataproduct_type, t_min, t_exptime, em_min, em_max,
        em_res_power, snr, access_url, access_estsize, obs_release_date, s_ra, s_dec FROM ivoa.ObsCore
        WHERE instrument_name IN {INSTR} AND CONTAINS(POINT('ICRS',s_ra,s_dec), CIRCLE('ICRS',{ra},{de},{r}))=1"""
        t0 = time.time()
        for _ in range(3):
            try:
                t = tap.search(q, maxrec=100000).to_table()
                break
            except Exception as e:  # network / TAP hiccup
                print(name, "retry", e, flush=True)
                time.sleep(5)
        else:
            summary[name] = {"error": "query failed"}
            continue
        t.write(OUT / f"{name.replace(' ', '_').replace(chr(39), '')}.ecsv", overwrite=True)
        per = {}
        for ins in sorted(set(t["instrument_name"])):
            s = t[t["instrument_name"] == ins]
            emin = np.asarray(s["em_min"], float)
            emax = np.asarray(s["em_max"], float)
            snr = np.ma.filled(np.ma.asarray(s["snr"], dtype=float), np.nan)
            per[ins] = {"n": int(len(s)), "mjd_min": float(np.min(s["t_min"])), "mjd_max": float(np.max(s["t_min"])),
                        "lam_min_nm": float(emin.min() * 1e9), "lam_max_nm": float(emax.max() * 1e9),
                        "median_snr": float(np.nanmedian(snr)) if np.isfinite(snr).any() else None,
                        "total_MB": float(np.sum(s["access_estsize"]) / 1024),
                        "covers_O2A_759_770": int(((emin < 759e-9) & (emax > 770e-9)).sum()),
                        "covers_fluor_730_745": int(((emin < 730e-9) & (emax > 745e-9)).sum()),
                        "covers_fluor_680_690": int(((emin < 680e-9) & (emax > 690e-9)).sum())}
        summary[name] = per
        print(f"== {name} ({time.time() - t0:.0f}s)", json.dumps(per), flush=True)
    json.dump(summary, open(OUT / "census_summary.json", "w"), indent=1)


if __name__ == "__main__":
    main()
