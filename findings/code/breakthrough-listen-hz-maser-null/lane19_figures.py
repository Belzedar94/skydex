"""Lane 19 figures: radio line-window spectra, and the 'sensitivity gap' summary."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "lane19_ood_nonthermal"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9, "axes.edgecolor": AXIS, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.titlecolor": INK, "axes.grid": True,
                     "grid.color": GRID, "grid.linewidth": 0.6, "axes.spines.top": False, "axes.spines.right": False})


def radio_fig():
    z = np.load(OUT / "radio_combined_spectra.npz")
    keys = sorted({k.rsplit("|", 1)[0] for k in z.files})
    keys = [k for k in keys if "OH_1612" not in k] + [k for k in keys if "OH_1612" in k]
    n = len(keys)
    ncol = 4
    nrow = int(np.ceil(n / ncol))
    fig, axs = plt.subplots(nrow, ncol, figsize=(13, 2.1 * nrow), squeeze=False)
    for ax, k in zip(axs.flat, keys):
        f, s, w = z[k + "|freq"], z[k + "|snr1"], z[k + "|win"].astype(bool)
        # 4-channel (11 kHz) boxcar for display
        ss = np.convolve(np.nan_to_num(s), np.ones(4) / 2.0, mode="same")
        lo, hi = f[w].min(), f[w].max()
        pad = 1.5 * (hi - lo)
        m = (f > lo - pad) & (f < hi + pad)
        ax.plot(f[m], ss[m], color=BLUE, lw=0.6)
        ax.axvspan(lo, hi, color=AQUA, alpha=0.12, lw=0)
        ax.axhline(5, color=ORANGE, lw=1.0, ls="--")
        ax.axhline(-5, color=ORANGE, lw=1.0, ls="--")
        ax.set_ylim(-8, 12)
        host, line = k.split("|")
        ax.set_title(f"{host.replace('_', ' ')} - {line}", fontsize=8.5)
        ax.tick_params(labelsize=7)
    for ax in axs.flat[n:]:
        ax.axis("off")
    for ax in axs[:, 0]:
        ax.set_ylabel("SNR (11 kHz boxcar)")
    for ax in axs[-1, :]:
        ax.set_xlabel("topocentric freq (MHz)")
    fig.suptitle("Breakthrough Listen GBT spectra at biogenic-maser lines (ON or ON-OFF, coarse-channel flattened). "
                 "Shaded: star RV +- planet orbital velocity window. Dashed: +-5 sigma", fontsize=9.5, color=INK)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    fig.savefig(FIG / "lane19_radio_maser_windows.png", dpi=150)
    plt.close(fig)


def gap_fig():
    R = json.loads((ROOT / "results" / "lane19_ood_nonthermal.json").read_text())
    rows = []  # (label, limit, expectation, unit)
    for r in R["channel_A_nightside"]["results"]:
        rows.append((f"A1 nightside glow  {r['planet']} ({'K2' if 'K2' in r['dataset'] else 'TESS'})",
                     r["planetwide_milky_sea_equiv_grey"], 1.0))
    for t in R["channel_A_flaretail"]["tests"]:
        rows.append((f"A2 flare DF yield  {t['planet']} ({'K2' if 'K2' in t['dataset'] else 'TESS'})",
                     t["delayed_fluor_yield_95_upper"], 1e-5))
    # B1 (masers) is excluded: its realistic gap (|tau| needed / |tau| achievable ~ 1e10-1e76) is a
    # physical impossibility, not a sensitivity gap -- see the report table instead.
    labels = [r[0] for r in rows]
    ratio = np.array([r[1] / r[2] for r in rows])
    fig, ax = plt.subplots(figsize=(10, 0.32 * len(rows) + 1.4))
    y = np.arange(len(rows))[::-1]
    ax.hlines(y, 1, ratio, color=BLUE, lw=2)
    ax.plot(ratio, y, "o", color=BLUE, ms=6, mec="white", mew=1.5)
    ax.axvline(1, color=INK2, lw=1)
    ax.set_xscale("log")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=7.5)
    ax.set_xlabel("sensitivity gap = 95% upper limit / Earth-analog expectation   (1 = an Earth-like biosphere would be detected)")
    ax.set_xlim(0.3, 1e13)
    ax.set_title("Lane 19: 95% limits vs an Earth-like biosphere (A1: planet-wide milky sea; A2: DF yield 1e-5)", fontsize=10)
    for yy, rr in zip(y, ratio):
        ax.text(rr * 1.6, yy, f"10^{np.log10(rr):.0f}", va="center", fontsize=7, color=INK)
    fig.tight_layout()
    fig.savefig(FIG / "lane19_sensitivity_gap.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    radio_fig()
    gap_fig()
    print("figures written")
