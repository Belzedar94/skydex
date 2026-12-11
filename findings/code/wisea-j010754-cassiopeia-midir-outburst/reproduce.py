#!/usr/bin/env python3
"""
Deterministic, self-contained reproduction script for WISEA J010754.97+653944.5 (wisea-j010754-cassiopeia-midir-outburst).

Uses Python 3 standard library ONLY (zero external packages or network calls required
to recompute every number quoted in the Skydex finding from the attached derived tables).
Pass `--json` to emit the complete computed dictionary for programmatic zero-drift checks.

Run:
    python3 findings/code/wisea-j010754-cassiopeia-midir-outburst/reproduce.py
"""
from __future__ import annotations

import csv
import json
import math
import random
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WISE_ZP_JY = {"w1": 309.540, "w2": 171.787, "w3": 31.674, "w4": 8.363}
WISE_LAM_UM = {"w1": 3.3526, "w2": 4.6028, "w3": 11.5608, "w4": 22.0883}


def median(vals: list[float]) -> float:
    return float(statistics.median(vals))


def mad_sigma(vals: list[float]) -> float:
    m = median(vals)
    return 1.4826 * median([abs(x - m) for x in vals])


def pearson_r(xs: list[float], ys: list[float]) -> float:
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return num / (dx * dy) if dx > 0 and dy > 0 else 0.0


def ang_sep_arcsec(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    r1, d1, r2, d2 = map(math.radians, (ra1, dec1, ra2, dec2))
    sin_d = math.sin(0.5 * (d2 - d1))
    sin_r = math.sin(0.5 * (r2 - r1))
    a = min(1.0, sin_d * sin_d + math.cos(d1) * math.cos(d2) * sin_r * sin_r)
    return math.degrees(2.0 * math.asin(math.sqrt(a))) * 3600.0


def linear_slope(xs: list[float], ys: list[float]) -> float:
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den if den > 0 else 0.0


def sed_alpha(mags: dict[str, float | None], bands: list[str]) -> float | None:
    xs, ys = [], []
    for b in bands:
        m = mags.get(b)
        if m is None:
            continue
        f_jy = WISE_ZP_JY[b] * (10.0 ** (-0.4 * m))
        lam = WISE_LAM_UM[b]
        xs.append(math.log10(lam))
        ys.append(math.log10(f_jy / lam))
    return linear_slope(xs, ys) if len(xs) >= 2 else None


def load_exposures(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def group_visits(rows: list[dict[str, str]], gap_days: float = 30.0, min_frames: int = 3) -> list[dict[str, float | int | str]]:
    ordered = sorted(rows, key=lambda r: float(r["mjd"]))
    groups: list[list[dict[str, str]]] = []
    for r in ordered:
        m = float(r["mjd"])
        if not groups or (m - float(groups[-1][-1]["mjd"])) > gap_days:
            groups.append([r])
        else:
            groups[-1].append(r)

    out = []
    v_idx = 0
    for g in groups:
        if len(g) < min_frames:
            continue
        v_idx += 1
        mjds = [float(r["mjd"]) for r in g]
        ras = [float(r["ra"]) for r in g]
        decs = [float(r["dec"]) for r in g]
        w1s = [float(r["w1mpro"]) for r in g]
        w2s = [float(r["w2mpro"]) for r in g]
        w1sigs = [float(r["w1sigmpro"]) for r in g if r["w1sigmpro"] != ""]
        w2sigs = [float(r["w2sigmpro"]) for r in g if r["w2sigmpro"] != ""]
        w1_m, w2_m = median(w1s), median(w2s)
        w1_mad, w2_mad = mad_sigma(w1s), mad_sigma(w2s)
        w1_sig = median(w1sigs) if w1sigs else 0.0
        w2_sig = median(w2sigs) if w2sigs else 0.0
        n = len(g)
        mjd_m = median(mjds)
        out.append({
            "visit_idx": v_idx,
            "survey": g[0]["survey"],
            "n_frames": n,
            "mjd_med": mjd_m,
            "year": 2000.0 + (mjd_m - 51544.5) / 365.25,
            "ra_med": median(ras),
            "dec_med": median(decs),
            "w1_med": w1_m,
            "w1_mad": w1_mad,
            "w1_err": max(w1_mad, w1_sig) / math.sqrt(n),
            "w2_med": w2_m,
            "w2_mad": w2_mad,
            "w2_err": max(w2_mad, w2_sig) / math.sqrt(n),
            "w1_w2_med": median([a - b for a, b in zip(w1s, w2s)]),
            "w1_odd_med": median(w1s[0::2]),
            "w1_even_med": median(w1s[1::2]) if len(w1s) > 1 else w1s[0],
            "w2_odd_med": median(w2s[0::2]),
            "w2_even_med": median(w2s[1::2]) if len(w2s) > 1 else w2s[0],
        })
    return out


def compute_all() -> dict:
    meta = json.loads((HERE / "controls_and_sed.json").read_text(encoding="utf-8"))
    exp_rows = load_exposures(HERE / "single_exposures.csv")
    mep_rows = [r for r in exp_rows if r["survey"] == "AllWISE_MEP"]
    neo_rows = [r for r in exp_rows if r["survey"] == "NEOWISE_R"]

    mep_vis = group_visits(mep_rows, gap_days=30.0, min_frames=3)
    neo_vis = group_visits(neo_rows, gap_days=30.0, min_frames=3)
    all_vis = mep_vis + neo_vis

    w1s = [float(v["w1_med"]) for v in neo_vis]
    w2s = [float(v["w2_med"]) for v in neo_vis]
    yrs = [float(v["year"]) for v in neo_vis]
    cols = [float(v["w1_w2_med"]) for v in neo_vis]

    i1_b = min(range(len(w1s)), key=lambda i: w1s[i])
    i1_f = max(range(len(w1s)), key=lambda i: w1s[i])
    i2_b = min(range(len(w2s)), key=lambda i: w2s[i])
    i2_f = max(range(len(w2s)), key=lambda i: w2s[i])

    dw1 = w1s[i1_f] - w1s[i1_b]
    dw2 = w2s[i2_f] - w2s[i2_b]
    flux_w1 = 10.0 ** (0.4 * dw1)
    flux_w2 = 10.0 ** (0.4 * dw2)
    r_12 = pearson_r(w1s, w2s)
    lag1_w2 = pearson_r(w2s[:-1], w2s[1:])

    cent_shift = ang_sep_arcsec(
        float(neo_vis[i2_b]["ra_med"]), float(neo_vis[i2_b]["dec_med"]),
        float(neo_vis[i2_f]["ra_med"]), float(neo_vis[i2_f]["dec_med"]),
    )

    dw1_odd = max(float(v["w1_odd_med"]) for v in neo_vis) - min(float(v["w1_odd_med"]) for v in neo_vis)
    dw1_even = max(float(v["w1_even_med"]) for v in neo_vis) - min(float(v["w1_even_med"]) for v in neo_vis)
    dw2_odd = max(float(v["w2_odd_med"]) for v in neo_vis) - min(float(v["w2_odd_med"]) for v in neo_vis)
    dw2_even = max(float(v["w2_even_med"]) for v in neo_vis) - min(float(v["w2_even_med"]) for v in neo_vis)

    w1_sorted = sorted(w1s)
    w2_sorted = sorted(w2s)
    sec_dw1 = w1_sorted[-2] - w1_sorted[1]
    sec_dw2 = w2_sorted[-2] - w2_sorted[1]

    all_w1 = [float(v["w1_med"]) for v in all_vis]
    all_w2 = [float(v["w2_med"]) for v in all_vis]
    dw1_14yr = max(all_w1) - min(all_w1)
    dw2_14yr = max(all_w2) - min(all_w2)
    w2_2010_med = median([float(v["w2_med"]) for v in mep_vis]) if mep_vis else w2s[0]
    dw2_vs_2010 = w2_2010_med - w2s[i2_b]

    # AllWISE 4-band SED spectral slope (ONLY compute alpha(3.4-22) when W4 is a real A/B/C detection!)
    sed = meta["allwise_sed"]
    pq = str(sed.get("ph_qual", "UUUU"))
    valid_mags = {
        b: (sed.get(f"{b}mpro") if i < len(pq) and pq[i] in ("A", "B", "C") else None)
        for i, b in enumerate(["w1", "w2", "w3", "w4"])
    }
    w4_detected = valid_mags["w4"] is not None
    a322 = sed_alpha(valid_mags, ["w1", "w2", "w3", "w4"]) if w4_detected else None
    a312 = sed_alpha(valid_mags, ["w1", "w2", "w3"]) if valid_mags["w3"] is not None else None

    # Shuffled-epoch temporal-coherence null (200 deterministic permutations)
    rng = random.Random(123)
    raw_w2 = [float(r["w2mpro"]) for r in neo_rows]
    sizes = [int(v["n_frames"]) for v in neo_vis]
    real_med_mad = median([float(v["w2_mad"]) for v in neo_vis])
    n_beat = 0
    shuf_mads, shuf_lags = [], []
    for _ in range(200):
        shuffled = raw_w2[:]
        rng.shuffle(shuffled)
        idx = 0
        s_meds, s_mads = [], []
        for sz in sizes:
            seg = shuffled[idx : idx + sz]
            idx += sz
            s_meds.append(median(seg))
            s_mads.append(mad_sigma(seg))
        smad = median(s_mads)
        slag = pearson_r(s_meds[:-1], s_meds[1:])
        shuf_mads.append(smad)
        shuf_lags.append(slag)
        if smad <= real_med_mad * 1.5 and slag >= lag1_w2 * 0.8:
            n_beat += 1

    # Local 4-arcmin matched-brightness control neighbors
    nbs = meta["local_neighbor_control"]["neighbors"]
    nb_dw2 = [float(x["delta_w2"]) for x in nbs]
    nb_med = median(nb_dw2)
    nb_mad = mad_sigma(nb_dw2)
    nb_max = max(nb_dw2)
    sigma_outlier = (dw2 - nb_med) / nb_mad if nb_mad > 0 else 0.0

    return {
        "meta": meta,
        "n_mep_frames": len(mep_rows),
        "n_mep_vis": len(mep_vis),
        "n_neo_frames": len(neo_rows),
        "n_neo_vis": len(neo_vis),
        "n_tot_frames": len(mep_rows) + len(neo_rows),
        "n_tot_vis": len(all_vis),
        "neo_yr_min": min(yrs),
        "neo_yr_max": max(yrs),
        "w1_bright": w1s[i1_b], "w1_bright_yr": yrs[i1_b],
        "w1_faint": w1s[i1_f], "w1_faint_yr": yrs[i1_f],
        "w2_bright": w2s[i2_b], "w2_bright_yr": yrs[i2_b],
        "w2_faint": w2s[i2_f], "w2_faint_yr": yrs[i2_f],
        "col_min": min(cols), "col_max": max(cols),
        "dw1": dw1, "dw2": dw2,
        "flux_w1": flux_w1, "flux_w2": flux_w2,
        "r_12": r_12, "lag1_w2": lag1_w2,
        "bright_faint_centroid_shift_arcsec": cent_shift,
        "dw1_odd": dw1_odd, "dw1_even": dw1_even,
        "dw2_odd": dw2_odd, "dw2_even": dw2_even,
        "sec_dw1": sec_dw1, "sec_dw2": sec_dw2,
        "dw1_14yr": dw1_14yr, "dw2_14yr": dw2_14yr,
        "dw2_vs_2010": dw2_vs_2010,
        "w4_detected": w4_detected,
        "alpha_3p4_22": a322,
        "alpha_3p4_12": a312,
        "real_med_mad": real_med_mad,
        "shuf_med_mad": median(shuf_mads),
        "shuf_med_lag1": median(shuf_lags),
        "shuf_n_beat": n_beat,
        "nb_n": len(nbs),
        "nb_med": nb_med,
        "nb_mad": nb_mad,
        "nb_max": nb_max,
        "sigma_outlier": sigma_outlier,
        "all_vis": all_vis,
    }


def main() -> None:
    res = compute_all()
    if "--json" in sys.argv:
        print(json.dumps(res, indent=2))
        return

    meta = res["meta"]
    sed = meta["allwise_sed"]
    pq = str(sed.get("ph_qual", "UUUU"))
    a322_s = f"{res['alpha_3p4_22']:+.3f}" if res["alpha_3p4_22"] is not None else "N/A (W4 upper limit)"
    a312_s = f"{res['alpha_3p4_12']:+.3f}" if res["alpha_3p4_12"] is not None else "N/A"
    w4_s = f"{sed.get('w4mpro'):.3f} +/- {sed.get('w4sigmpro'):.3f}" if res["w4_detected"] else f">{sed.get('w4mpro'):.3f} (95% upper limit, ph_qual=U)"

    print(f"=== {meta['name']} ({meta['cwise_name']}) ===")
    print(f"Coords (ICRS): RA={meta['ra_deg']:.7f} deg, Dec={meta['dec_deg']:+.7f} deg | Galactic: l={meta['glon_deg']:.4f} deg, b={meta['glat_deg']:+.4f} deg")
    print(f"AllWISE 2010 SED (ph_qual={pq}): W1={sed.get('w1mpro')} W2={sed.get('w2mpro')} W3={sed.get('w3mpro')} W4={w4_s} | alpha(3.4-22)={a322_s} alpha(3.4-12)={a312_s}")
    print(f"Exposures: {res['n_mep_frames']} AllWISE MEP ({res['n_mep_vis']} visits) + {res['n_neo_frames']} strict NEOWISE-R ({res['n_neo_vis']} visits)")
    print(f"NEOWISE-R strict amplitude: dW1={res['dw1']:.3f} mag ({res['flux_w1']:.2f}x), dW2={res['dw2']:.3f} mag ({res['flux_w2']:.2f}x), r(W1,W2)={res['r_12']:.4f}, lag1(W2)={res['lag1_w2']:.4f}")
    print(f"14-yr full amplitude (2010-2024): dW1={res['dw1_14yr']:.3f} mag, dW2={res['dw2_14yr']:.3f} mag | bright-vs-faint centroid shift={res['bright_faint_centroid_shift_arcsec']:.3f} arcsec")
    print(f"Split-half odd/even: dW1=[{res['dw1_odd']:.3f}, {res['dw1_even']:.3f}], dW2=[{res['dw2_odd']:.3f}, {res['dw2_even']:.3f}] | 2nd-extreme: dW1={res['sec_dw1']:.3f}, dW2={res['sec_dw2']:.3f}")
    print(f"Shuffled coherence null (200 perms): real_mad={res['real_med_mad']:.4f} vs shuf={res['shuf_med_mad']:.4f} | real_lag1={res['lag1_w2']:.4f} vs shuf={res['shuf_med_lag1']:.4f} | beat_both={res['shuf_n_beat']}/200")
    print(f"Local 4' matched neighbors (n={res['nb_n']}): med_dW2={res['nb_med']:.4f} +/- {res['nb_mad']:.4f} mag (max={res['nb_max']:.3f}) -> target is {res['sigma_outlier']:.1f}-sigma outlier")
    unw = meta["unwise_audit"]
    print(f"unWISE W2 invvar FITS diff ({unw['bright_slice']} vs {unw['faint_slice']}): flux_ratio={unw['flux_ratio']:.2f}x, centroid_offset={unw['diff_centroid_arcsec']:.3f} arcsec")
    print("\nVisit-by-visit light curve (AllWISE MEP + strict NEOWISE-R; med(W1-W2) is frame-wise median):")
    print(f"{'Epoch':>8s} {'Survey':>11s} {'N':>3s} {'W1':>7s} {'eW1':>6s} {'W2':>7s} {'eW2':>6s} {'med(W1-W2)':>10s}")
    for v in res["all_vis"]:
        print(f"{v['year']:8.3f} {v['survey']:>11s} {int(v['n_frames']):3d} {v['w1_med']:7.3f} {v['w1_err']:6.3f} {v['w2_med']:7.3f} {v['w2_err']:6.3f} {v['w1_w2_med']:+10.3f}")


if __name__ == "__main__":
    main()
