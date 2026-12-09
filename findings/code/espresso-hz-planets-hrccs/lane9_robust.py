"""Lane 9 robustness check: per-epoch CCF baseline removal + re-derived nulls, from saved ccf_<target>.npz.

For each epoch and template, alpha_i(v) = num_i(v)/den_i(v) is the per-epoch contrast CCF. Broad (non-Doppler-
tracked) offsets are removed by subtracting median_{|v|>60 km/s} alpha_i(v) (i.e. num -= den * baseline).
Maps, empirical S/N, phase-shuffle and cyclic-ephemeris FAPs are then recomputed exactly as in lane9_hrccs.py.
Writes data/lane9_hrccs/robust_<target>.json.
"""
import json
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lane9_hrccs as L  # noqa: E402

for t in sys.argv[1:] or ["proxima", "ross128", "gj887", "hd20794"]:
    f = L.DATA / f"ccf_{t}.npz"
    rj = L.DATA / f"results_{t}.json"
    if not f.exists() or not rj.exists():
        print("skip", t)
        continue
    d = np.load(f)
    res = json.load(open(rj))
    vg, ph, v_orb = d["vgrid"], d["phases"], res["v_orb_kms"]
    kps = np.arange(0, 101, 1.0)
    vsys = np.arange(-40, 40.01, 0.5)
    far = np.abs(vg) > 60
    out = {}
    rng = np.random.default_rng(7)
    for name in res["ccf"]:
        num, den = d[f"{name}_num"].copy(), d[f"{name}_den"]
        alpha = num / np.where(den > 0, den, np.inf)
        base = np.median(alpha[:, far], axis=1)
        num = num - den * base[:, None]
        eps, sig = L.kp_vsys_map(vg, num, den, ph, kps, vsys, v_orb)
        z, scale = L.emp_snr(eps, sig, vsys)
        phys = (kps[:, None] >= 5) & (kps[:, None] <= v_orb * 1.02) & (np.abs(vsys[None]) <= 3)
        ib = np.unravel_index(np.argmax(np.where(phys, z, -np.inf)), z.shape)
        kp_p, vs_p = kps[(kps >= 5) & (kps <= v_orb * 1.02)], vsys[np.abs(vsys) <= 3]
        sh = [np.max(L.kp_vsys_map(vg, num, den, rng.permutation(ph), kp_p, vs_p, v_orb)[0] /
                     L.kp_vsys_map(vg, num, den, ph, kp_p, vs_p, v_orb)[1] / scale) for _ in range(300)]
        cy = []
        for dph in np.linspace(0.1, 0.9, 161):
            e0, s0 = L.kp_vsys_map(vg, num, den, (ph + dph) % 1, kp_p, vs_p, v_orb)
            cy.append(np.max(e0 / s0 / scale))
        sh, cy = np.array(sh), np.array(cy)
        out[name] = dict(best_phys_snr=float(z[ib]), kp=float(kps[ib[0]]), vsys=float(vsys[ib[1]]),
                         eps=float(eps[ib]),
                         fap_shuffle=float((np.sum(sh >= z[ib]) + 1) / (sh.size + 1)),
                         fap_cyclic=float((np.sum(cy >= z[ib]) + 1) / (cy.size + 1)),
                         map_mean_snr=float(np.mean(z)), map_std_snr=float(np.std(z)))
        print(f"[{t}] {name}: SNR {z[ib]:.2f} @({kps[ib[0]]:.0f},{vsys[ib[1]]:.1f}) FAPs {out[name]['fap_shuffle']:.3f}/"
              f"{out[name]['fap_cyclic']:.3f}  map mean {np.mean(z):+.2f}", flush=True)
    json.dump(out, open(L.DATA / f"robust_{t}.json", "w"), indent=1)
