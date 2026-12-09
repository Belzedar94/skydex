"""Plot the measured dips and independent sector-by-sector positions."""

import argparse
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def render(data, output):
    curves = pd.read_csv(data / "profiles.csv").query("tic == 297958526")
    fits = pd.read_csv(data / "positions.csv").query("tic == 462454008")
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.8))
    fig.subplots_adjust(left=0.085, right=0.975, top=0.74, bottom=0.22, wspace=0.32)
    ink = "#183044"
    teal = "#087b76"
    rust = "#a24721"
    fig.text(
        0.045,
        0.94,
        "Two single-dip candidates revisited with TESS",
        fontsize=20,
        weight="bold",
        color=ink,
    )
    fig.text(
        0.045,
        0.87,
        "Seven eclipses establish a repeat interval in one field. Seven difference images identify the neighbor in the other.",
        fontsize=10,
        color=ink,
    )
    ax = axes[0]
    for _, part in curves.groupby("sector"):
        ax.plot(part.hours, part.flux_change_pct, color="#91b5c6", lw=1, alpha=0.85)
    med = curves.groupby("hours").flux_change_pct.median()
    ax.plot(
        med.index, med.values, color="#135d79", lw=2.6, label="Median across sectors"
    )
    ax.set(
        xlabel="Hours from each measured eclipse center",
        ylabel="Flux change (%)",
        xlim=(-6.5, 6.5),
    )
    ax.set_title(
        "HD 144343  ·  repeats every 23.112 days",
        loc="left",
        fontsize=11,
        color=ink,
        weight="bold",
    )
    ax.legend(loc="lower left", fontsize=8, frameon=False)
    ax = axes[1]
    ra, dec = 151.160928, -59.512807

    def xy(ra2, dec2):
        return ((ra2 - ra) * np.cos(np.deg2rad(dec)) * 3600, (dec2 - dec) * 3600)

    east, north = xy(fits.wcs_ra, fits.wcs_dec)
    ax.axhline(0, color="#d9e1e4", lw=0.8)
    ax.scatter(
        *xy(151.15080664, -59.51272000),
        s=145,
        facecolors="none",
        edgecolors=rust,
        lw=1.6,
        zorder=3,
        label="TIC 462454007 · cataloged binary candidate",
    )
    ax.scatter(
        east,
        north,
        s=19,
        color=teal,
        zorder=4,
        label="Missing light · one point per sector",
    )
    ax.scatter(
        0,
        0,
        marker="+",
        color=ink,
        lw=2,
        s=115,
        label="TIC 462454008 · reported target",
    )
    ax.set_title(
        "Where the 12.198-day eclipse falls",
        loc="left",
        fontsize=11,
        color=ink,
        weight="bold",
    )
    ax.set(
        xlabel="East of reported target (arcsec)",
        ylabel="North (arcsec)",
        xlim=(-26, 5),
        ylim=(-10, 10),
    )
    ax.legend(loc="upper center", frameon=False, fontsize=7.4)
    for a in axes:
        a.spines[["top", "right"]].set_visible(False)
        a.grid(axis="y", alpha=0.13)
        a.tick_params(labelsize=9)
    fig.text(
        0.045,
        0.047,
        "TESS QLP light curves and MAST full-frame pixels  ·  Project VULTUR events  ·  IJspeert et al. (2024) eclipsing-binary catalog",
        fontsize=8.5,
        color="#425c69",
    )
    fig.savefig(output, dpi=175, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--data", type=Path, default=Path(__file__).resolve().parent)
    cli.add_argument("--out", type=Path, required=True)
    args = cli.parse_args()
    render(args.data, args.out)
