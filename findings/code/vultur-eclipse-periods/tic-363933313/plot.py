"""Render the seven TESS sectors and published Gaia spectroscopic result."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent


def render(out):
    profiles = pd.read_csv(ROOT / "profile.csv")
    events = pd.read_csv(ROOT / "events.csv")
    pair = pd.read_csv(ROOT / "gaia-pair.csv", dtype={"source_id": str})
    gaia = pair.loc[pair.period.notna()].squeeze(axis=0)
    plt.rcParams.update(
        {
            "font.size": 11,
            "font.family": "DejaVu Sans",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.labelcolor": "#203347",
            "xtick.color": "#425466",
            "ytick.color": "#425466",
            "axes.edgecolor": "#A9B4BF",
            "figure.facecolor": "white",
            "savefig.facecolor": "white",
        }
    )
    fig = plt.figure(figsize=(13.2, 6.9))
    grid = fig.add_gridspec(
        1,
        3,
        left=0.075,
        right=0.975,
        bottom=0.32,
        top=0.75,
        wspace=0.43,
        width_ratios=[1.10, 1.1, 0.93],
    )
    fig.text(
        0.075,
        0.925,
        "TIC 363933313 has two eclipses per 4.6866-day orbit",
        fontsize=22,
        weight="bold",
        color="#162a40",
    )
    fig.text(
        0.075,
        0.858,
        "TESS sees the eclipses at the target position. Gaia spectroscopy independently recovers the same period.",
        fontsize=12.5,
        color="#415669",
    )
    for i, (name, lab, col, ylim) in enumerate(
        [
            ("primary", "Primary eclipse", "#146b83", (-12.8, 1.0)),
            ("secondary", "Secondary eclipse", "#a65024", (-1.15, 0.20)),
        ]
    ):
        ax = fig.add_subplot(grid[0, i])
        view = profiles.query("event==@name")
        for _, s in view.groupby("sector"):
            ax.plot(s.hours, -s.loss_pct, color=col, alpha=0.25, lw=1.05)
        avg = view.groupby("hours").loss_pct.median()
        ax.plot(avg.index, -avg.values, color=col, lw=2.7)
        ax.axhline(0, color="#8093a2", ls="--", lw=0.7)
        ax.set_title(lab, loc="left", weight="bold", fontsize=14, pad=10)
        ax.set(
            xlabel="Hours from predicted eclipse",
            xlim=(-3.3, 3.3),
            ylim=ylim,
            xticks=[-3, -2, -1, 0, 1, 2, 3],
        )
        ax.set_ylabel("Flux change (%)", labelpad=4)
        ev = events.query("event==@name")
        ax.text(
            0.04,
            0.06,
            f"{len(ev)} events  ·  {ev.depth_pct.median():.2f}% core depth",
            transform=ax.transAxes,
            fontsize=9.3,
            color=col,
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.88, pad=2),
        )
    ax = fig.add_subplot(grid[0, 2])
    image = pd.read_csv(ROOT / "sector-66-image.csv")
    im = image.pivot(
        index="y_from_tic_px", columns="x_from_tic_px", values="loss_e_per_s"
    ).to_numpy()
    ax.imshow(
        im,
        origin="lower",
        cmap="cividis",
        interpolation="nearest",
        vmin=0,
        vmax=np.max(im),
        extent=(-0.5, 14.5, -0.5, 14.5),
    )
    x, y = -image.x_from_tic_px.min(), -image.y_from_tic_px.min()
    ax.plot(x, y, marker="+", mec="white", mew=1.6, ms=13, zorder=5)
    ax.set(xlim=(3.5, 11.5), ylim=(3.5, 11.5), xticks=[], yticks=[])
    ax.set_title("Where light was lost", fontsize=14, loc="left", weight="bold", pad=10)
    ax.set_xlabel("Sector 66   ·   + TIC position", labelpad=8)
    ax.set_anchor("N")
    fig.text(
        0.075,
        0.222,
        "Thin lines show individual sectors. Heavy lines show their median. The secondary occurs at orbital phase ≈ 0.48.",
        color="#43586a",
        fontsize=10,
    )
    fig.add_artist(
        plt.Line2D(
            [0.075, 0.975],
            [0.175, 0.175],
            transform=fig.transFigure,
            color="#c3cdd5",
            lw=0.9,
        )
    )
    fig.text(
        0.075,
        0.121,
        f"Gaia DR4 reports a {gaia.period:.6f}-day spectroscopic orbit with a {gaia.semi_amplitude_primary:.2f} km/s velocity semi-amplitude on the brighter source.",
        fontsize=11.7,
        weight="bold",
        color="#19344a",
    )
    fig.text(
        0.075,
        0.070,
        f"The Gaia pair is {gaia.pair_separation_mas / 1000:.3f}″ apart. TESS blends both stars. Chakraborty et al. (2020) already flagged this signal as a likely eclipsing binary.",
        fontsize=10.4,
        color="#43586a",
    )
    fig.savefig(out, dpi=165, pil_kwargs={"lossless": True, "method": 6})
    plt.close(fig)


if __name__ == "__main__":
    render(ROOT.parents[2] / "assets/vultur-eclipse-periods/tic-363933313.webp")
