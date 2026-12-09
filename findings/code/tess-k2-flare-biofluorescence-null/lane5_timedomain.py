"""Lane 5 orchestrator: Experiment 1 (flare-induced biofluorescence orbital-phase test) and
Experiment 2 (orbit-to-orbit phase-curve variability) on real TESS / Kepler / K2 photometry.

Usage:
  .venv/bin/python scripts/lane5_download.py          # fetch FITS from MAST (once)
  .venv/bin/python scripts/lane5_timedomain.py        # run both experiments + figures + JSON
  .venv/bin/python scripts/lane5_timedomain.py --reuse  # rebuild figures/JSON from raw results
"""
from __future__ import annotations

import json
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")

import numpy as np  # noqa: E402
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(__file__))
import lane5_common as C  # noqa: E402

BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
    "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 2,
})


def fig_exp1(e1):
    C.FIGS.mkdir(exist_ok=True)
    cat = e1["catalogs"]["Proxima/TESS-120s"]
    eph = C.get_ephemerides()
    e = eph["Proxima Cen b"]
    tpk = np.array([x["t_peak"] for x in cat["flares"]])
    ed = np.array([x["ed_s"] for x in cat["flares"]])
    phi = ((tpk - e["T0"]) / e["P"]) % 1
    rec = next(r for r in e1["planet_tests"] if r["dataset"] == "Proxima/TESS-120s" and r["planet"] == "Proxima Cen b")
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
    ax[0].scatter(phi, ed, s=10, color=BLUE, alpha=0.55, lw=0, label="flares (TESS 2-min)")
    bins = np.linspace(0, 1, 11)
    med = [np.median(ed[(phi >= a) & (phi < b)]) if np.any((phi >= a) & (phi < b)) else np.nan
           for a, b in zip(bins[:-1], bins[1:])]
    ax[0].plot(0.5 * (bins[:-1] + bins[1:]), med, color=ORANGE, marker="o", ms=5, label="binned median ED")
    ax[0].set_yscale("log")
    ax[0].axvspan(0.25, 0.75, color=GRID, alpha=0.5, lw=0)
    ax[0].text(0.5, 0.02, "planet near full phase", ha="center", va="bottom", color=INK2, fontsize=8,
               transform=ax[0].get_xaxis_transform())
    ax[0].set_xlabel("Proxima b orbital phase (0 = inferior conjunction)")
    ax[0].set_ylabel("flare equivalent duration [s]")
    ax[0].set_title(f"Proxima Cen: {len(ed)} flares vs Proxima b phase", color=INK, fontsize=10)
    ax[0].legend(frameon=False, fontsize=8, loc="upper left")
    # null distribution of beta (random periods) is summarised by percentiles
    b = rec["tests"]["beta_lnED_vs_Phi"]
    lo, hi = b["null_p2p5_p97p5"]
    rows = [r for r in e1["planet_tests"] if r.get("status") == "tested"]
    labels = [f"{r['planet']}\n[{r['dataset'].split('/')[1]}]" for r in rows]
    y = np.arange(len(rows))
    for i, r in enumerate(rows):
        bb = r["tests"]["beta_lnED_vs_Phi"]
        l2, h2 = bb["null_p2p5_p97p5"]
        ax[1].plot([l2, h2], [i, i], color=GRID, lw=6, solid_capstyle="round")
        ax[1].plot(bb["observed"], i, "o", color=BLUE if bb["p_random_period"] > 0.05 else ORANGE, ms=6)
    ax[1].set_yticks(y)
    ax[1].set_yticklabels(labels, fontsize=7)
    ax[1].axvline(0, color=INK2, lw=0.8)
    ax[1].set_xlabel("slope of ln(ED) vs Lambert phase function Φ")
    ax[1].set_title("observed (dot) vs 95% random-period null (bar)", color=INK, fontsize=10)
    fig.tight_layout()
    fig.savefig(C.FIGS / "lane5_exp1_flare_phase.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 3.4))
    rows = [r for r in e1["planet_tests"] if r.get("status") == "tested"]
    vals = [r["upper_limits"]["fluorescent_albedo_A_F_UL95"] for r in rows]
    y = np.arange(len(rows))
    ax.scatter(vals, y, color=BLUE, s=30, zorder=3, label="95% upper limit on fluorescent albedo A_F")
    ax.axvline(1, color=ORANGE, lw=1.5, label="A_F ≈ 1 (generous physical maximum)")
    ax.set_xscale("log")
    ax.set_yticks(y)
    ax.set_yticklabels([f"{r['planet']} [{r['dataset'].split('/')[1]}]" for r in rows], fontsize=7)
    ax.set_xlabel("effective TESS/Kepler-band fluorescent geometric albedo A_F  (ε = A_F (Rp/a)²)")
    ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(0.06, 1.0))
    ax.set_title("Flare-echo biofluorescence limits: gap to physical plausibility", color=INK, fontsize=10)
    fig.tight_layout()
    fig.savefig(C.FIGS / "lane5_exp1_upper_limits.png", dpi=150)
    plt.close(fig)


def fig_exp2(e2):
    T = e2["targets"]
    n = len(T)
    ncol = 3
    nrow = int(np.ceil(n / ncol))
    fig, axs = plt.subplots(nrow, ncol, figsize=(11, 2.6 * nrow))
    for ax, r in zip(axs.flat, T):
        ep = r["epochs"]
        if not ep:
            ax.set_title(r["key"] + " (no epochs)", fontsize=9)
            continue
        t = np.array([x["t_mid"] for x in ep]) - 2454833.0
        A = np.array([x["A1"] for x in ep]) * 1e6
        s = np.array([x["sA1"] for x in ep]) * 1e6
        ax.errorbar(t, A, s, fmt="o", ms=3, color=AQUA if r["control"] else BLUE, elinewidth=0.8, capsize=0)
        ax.axhline(0, color=INK2, lw=0.8)
        v = r["variability"]
        if "A_wmean" in v:
            ax.axhline(v["A_wmean"] * 1e6, color=ORANGE, lw=1.2)
        pr = v.get("p_chi2_A_random_period")
        ax.set_title(f"{r['key']}  ({v.get('n_epochs')} epochs, p_var={pr:.2f})" if pr is not None else r["key"],
                     fontsize=8.5, color=INK)
        ax.set_xlabel("BJD − 2454833", fontsize=7)
        ax.set_ylabel("A₁ [ppm]", fontsize=7)
    for ax in list(axs.flat)[n:]:
        ax.axis("off")
    fig.suptitle("Per-epoch first-harmonic phase-curve semi-amplitude (orange = weighted mean)", fontsize=10, color=INK)
    fig.tight_layout()
    fig.savefig(C.FIGS / "lane5_exp2_epoch_amplitudes.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 3.4))
    y = np.arange(len(T))
    for i, r in enumerate(T):
        ul = r["global_fit"]["A1_UL95_ppm"]
        pred = r["physics"]["predicted_reflected_semi_amp_ppm_Ag0p3"]
        ax.plot([pred, ul], [i, i], color=GRID, lw=4, solid_capstyle="round", zorder=1)
        ax.scatter(ul, i, color=BLUE, s=30, zorder=3, label="95% UL / measured scale (A₁)" if i == 0 else None)
        ax.scatter(pred, i, color=ORANGE, s=30, zorder=3, label="Lambert reflected, A_g=0.3" if i == 0 else None)
        if r["control"]:
            ax.scatter(abs(r["global_fit"]["A1_ppm"]), i, marker="D", color=AQUA, s=24, zorder=4,
                       label="measured A₁ (hot-Jupiter control)" if r["key"].startswith("HAT") else None)
    ax.set_xscale("log")
    ax.set_yticks(y)
    ax.set_yticklabels([r["key"] for r in T], fontsize=7)
    ax.set_xlabel("phase-curve semi-amplitude [ppm]")
    fig.legend(frameon=False, fontsize=7, loc="lower center", ncol=3)
    fig.subplots_adjust(bottom=0.25)
    ax.set_title("Phase-curve sensitivity vs expected reflected-light signal", color=INK, fontsize=10)
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    fig.savefig(C.FIGS / "lane5_exp2_sensitivity.png", dpi=150)
    plt.close(fig)


def main(reuse: bool):
    raw1 = C.RESULTS / "lane5_exp1_raw.json"
    raw2 = C.RESULTS / "lane5_exp2_raw.json"
    if not reuse or not raw1.exists():
        import lane5_exp1
        raw1.write_text(json.dumps(C.jsonable(lane5_exp1.run()), indent=1))
    if not reuse or not raw2.exists():
        import lane5_exp2
        out, _ = lane5_exp2.run()
        raw2.write_text(json.dumps(C.jsonable(out), indent=1))
    e1 = json.loads(raw1.read_text())
    e2 = json.loads(raw2.read_text())
    fig_exp1(e1)
    fig_exp2(e2)
    manifest = json.loads((C.DATA / "manifest.json").read_text())
    combined = dict(
        lane="lane5_timedomain",
        generated="2026-12-08",
        data=dict(n_fits=manifest["n_files"], total_MB=manifest["total_MB"],
                  source="MAST (astroquery.mast.Observations): TESS SPOC 2-min/20-s lc.fits, Kepler llc, K2 slc"),
        ephemerides=C.get_ephemerides(),
        experiment1_flare_biofluorescence=e1,
        experiment2_phase_curve_variability=e2,
        figures=sorted(str(p.relative_to(C.ROOT)) for p in C.FIGS.glob("lane5_*.png")),
    )
    (C.RESULTS / "lane5_timedomain_results.json").write_text(json.dumps(C.jsonable(combined), indent=1))
    print("wrote", C.RESULTS / "lane5_timedomain_results.json")


if __name__ == "__main__":
    main("--reuse" in sys.argv)
