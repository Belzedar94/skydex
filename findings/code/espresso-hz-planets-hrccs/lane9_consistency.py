"""Lane 9 cross-window consistency test for flagged CCF peaks.

A grey (or red-edge-enhanced) reflector that produced contrast eps at (Kp, Vsys) in one window must also appear in
the telluric-free 650-680 nm control window and in the full-band template at the same (Kp, Vsys), with predicted
S/N = eps / sigma_eps(that template). Flags: any best-physical peak with S/N >= 3 or a FAP < 0.05.
Writes data/lane9_hrccs/consistency.json.
"""
import json
import pathlib

import numpy as np

DATA = pathlib.Path(__file__).resolve().parents[1] / "data" / "lane9_hrccs"
out = {}
for t in ["proxima", "ross128", "gj887", "hd20794"]:
    r = json.load(open(DATA / f"results_{t}.json"))
    m = np.load(DATA / f"maps_{t}.npz")
    kps, vsys = m["kps"], m["vsys"]
    out[t] = {}
    for name, d in r["ccf"].items():
        b = d["best_physical"]
        if not (b["snr"] >= 3 or b["fap_phase_shuffle"] < 0.05 or b["fap_cyclic_ephemeris"] < 0.05):
            continue
        a, c = int(np.argmin(np.abs(kps - b["kp"]))), int(np.argmin(np.abs(vsys - b["vsys"])))
        eps = float(m[f"{name}_eps"][a, c])
        chk = {}
        for ref in ("full", "star_ctrl_650_680"):
            if ref == name:
                continue
            e_ref, z_ref = float(m[f"{ref}_eps"][a, c]), float(m[f"{ref}_snr"][a, c])
            sig_ref = e_ref / z_ref if z_ref != 0 else np.nan
            chk[ref] = dict(observed_snr=z_ref, predicted_snr_if_grey=float(eps / sig_ref), eps_ref=e_ref)
        out[t][name] = dict(kp=b["kp"], vsys=b["vsys"], snr=b["snr"], eps=eps,
                            fap_shuffle=b["fap_phase_shuffle"], fap_cyclic=b["fap_cyclic_ephemeris"],
                            implied_radius_Re=b["implied_radius_Re_if_real_Ag0p3"], cross_window=chk)
        print(t, name, json.dumps(out[t][name]))
json.dump(out, open(DATA / "consistency.json", "w"), indent=1)
