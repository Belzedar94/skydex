"""Make the comparison figure from the calibrated event and control tables."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator
import numpy as np
import pandas as pd
from astropy.time import Time

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results"
GREEN = "#087066"
INK = "#18313f"
GREY = "#617787"


def main():
    optical = pd.read_csv(OUT / "events-sub_ref.csv").sort_values("bjd")
    v = pd.read_csv(OUT / "vista-differential.csv")
    infrared = v[v.hours.abs() <= 2].sort_values("mjdobs")
    controls = pd.read_csv(OUT / "vista-event-controls.csv")
    fig = plt.figure(figsize=(12.7, 6.55), facecolor="white")
    fig.text(
        0.066,
        0.929,
        "Ground telescopes caught TIC 438357439 dimming",
        fontsize=22,
        weight="bold",
        color=INK,
    )
    fig.text(
        0.066,
        0.875,
        "Eclipse times fixed from TESS alone   ·   28.81389-day recurrence",
        fontsize=12,
        color=GREY,
    )
    grid = fig.add_gridspec(
        1,
        2,
        left=0.075,
        right=0.98,
        top=0.72,
        bottom=0.28,
        width_ratios=[1.65, 1.0],
        wspace=0.38,
    )
    ax = fig.add_subplot(grid[0, 0])
    ir = fig.add_subplot(grid[0, 1])
    ax.set_title(
        "ASAS-SN  ·  ten predicted eclipses",
        fontsize=14,
        weight="bold",
        color=INK,
        loc="left",
        pad=13,
    )
    for i, ev in enumerate(optical.itertuples()):
        ax.plot([i, i], [ev.target, ev.neighbor], color="#adc5c4", lw=1.3, zorder=1)
    x = np.arange(len(optical))
    ax.scatter(
        x,
        optical.target,
        s=49,
        facecolors="white",
        edgecolors=GREY,
        linewidths=1.6,
        zorder=3,
        label="TIC 438342844  ·  original target",
    )
    ax.scatter(
        x,
        optical.neighbor,
        s=52,
        color=GREEN,
        zorder=4,
        label="TIC 438357439  ·  neighbor",
    )
    dates = [
        t[:10] for t in Time(optical.bjd.to_numpy(), format="jd", scale="tdb").isot
    ]
    ax.set_xticks(x, dates, rotation=48, ha="right", fontsize=8)
    ax.set_xlabel("Ground observing date")
    ax.set_ylabel("Flux loss relative to local baseline (%)")
    ax.set_ylim(-8, 22)
    ax.yaxis.set_major_locator(MultipleLocator(5))
    ax.legend(
        loc="lower left",
        bbox_to_anchor=(-0.02, -0.49),
        frameon=False,
        fontsize=9,
        ncol=2,
        handletextpad=0.3,
        columnspacing=0.6,
    )
    ir.set_title(
        "VISTA  ·  August 10, 2010",
        fontsize=14,
        weight="bold",
        color=INK,
        loc="left",
        pad=13,
    )
    for i, r in enumerate(infrared.itertuples()):
        c = controls[controls.catid == r.catid].sort_values("sourceid")
        loss = 100 * (1 - 10 ** (-0.4 * (c.delta_mag - r.comparison_median)))
        ir.scatter(
            i + np.linspace(-0.13, 0.13, len(c)), loss, s=21, color="#a3adb4", zorder=2
        )
        ir.scatter(i, r.loss_pct, s=72, color=GREEN, zorder=4)
        ir.annotate(
            f"{r.loss_pct:.1f}%",
            (i, r.loss_pct),
            xytext=(0, 10),
            textcoords="offset points",
            ha="center",
            color=GREEN,
            weight="bold",
        )
    ir.set(
        ylabel="Flux loss relative to field stars (%)",
        xlim=(-0.43, 1.43),
        ylim=(-8, 22),
    )
    ir.set_xticks([0, 1], [f"+{v:.2f} h" for v in infrared.hours])
    ir.set_xlabel("Time after predicted eclipse center")
    ir.yaxis.set_major_locator(MultipleLocator(5))
    ir.legend(
        handles=[
            Line2D(
                [0],
                [0],
                ls="",
                marker="o",
                color="#a3adb4",
                markersize=5,
                label="10 comparison stars per exposure",
            )
        ],
        loc="lower left",
        bbox_to_anchor=(-0.02, -0.49),
        frameon=False,
        fontsize=9,
    )
    for a in [ax, ir]:
        a.spines[["top", "right"]].set_visible(False)
        a.spines[["bottom", "left"]].set_color("#a8b8bf")
        a.tick_params(color="#a8b8bf", labelcolor=INK)
        a.axhline(0, color="#6e808b", lw=0.9, zorder=0)
        a.grid(axis="y", color="#e5ebee", lw=0.7)
        a.set_axisbelow(True)
    fig.text(
        0.067,
        0.035,
        "ASAS-SN points are medians of same-image measurements in each four-hour window. The two VISTA exposures sample one eclipse.",
        fontsize=9.8,
        color=GREY,
    )
    asset = ROOT.parent.parent / "assets" / ROOT.name / "ground-eclipses.png"
    fig.savefig(asset, dpi=115)
    plt.close(fig)


if __name__ == "__main__":
    main()
