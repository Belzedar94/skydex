"""Draw the TIC 314001570 figure from the archived measurements."""

import argparse
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def draw(data, out):
    a = (
        pd.read_csv(data / "positions.csv")
        .query("phase == 'Gaia'")
        .sort_values("sector")
    )
    e = pd.read_csv(data / "windows.csv")
    fig = plt.figure(figsize=(12, 6.6))
    fig.subplots_adjust(0.085, 0.28, 0.97, 0.75, wspace=0.46)
    gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 1.15, 1])
    dark = "#193449"
    blue = "#176979"
    red = "#ae5029"
    fig.text(
        0.066,
        0.916,
        "A known binary leaves a second signal in the TIC 314001570 field",
        fontsize=19.3,
        weight="bold",
        color=dark,
    )
    fig.text(
        0.066,
        0.85,
        "Gaia predicted the eclipse times of TIC 314001495 before we measured the TESS pixels.",
        fontsize=12.1,
        color=dark,
    )
    ax = fig.add_subplot(gs[0])
    markers = a.loc[a.sector == 37].iloc[0]
    im = (
        pd.read_csv(data / "sector-37-image.csv")
        .pivot(index="y", columns="x", values="loss_e_per_s")
        .to_numpy()
    )
    v = np.max(np.abs(im))
    ax.imshow(
        im, origin="lower", cmap="RdBu_r", vmin=-v, vmax=v, interpolation="nearest"
    )
    ax.plot(
        markers.binary_x,
        markers.binary_y,
        "o",
        ms=17,
        mec="#191919",
        mfc="none",
        mew=1.35,
        label="Gaia binary",
    )
    ax.plot(
        markers.target_x,
        markers.target_y,
        "+",
        color="#172733",
        ms=13,
        mew=1.8,
        label="VULTUR target",
    )
    ax.set(xlim=(1.5, 10.5), ylim=(1.5, 10.5), xticks=[], yticks=[])
    ax.legend(loc="lower left", fontsize=8.7, framealpha=0.94, handletextpad=0.4)
    ax.set_title(
        "Where the light was lost", loc="left", fontsize=12, pad=11, weight="bold"
    )
    ax.set_xlabel("Sector 37  ·  red = less light in eclipse", fontsize=9)
    ax = fig.add_subplot(gs[1])
    y = np.arange(len(a))
    ax.plot(a.from_gaia, y, "o", color=blue, label="To Gaia binary")
    ax.plot(a.from_tic, y, "s", ms=5, color=red, label="To VULTUR target")
    for ii, row in enumerate(a.itertuples()):
        ax.plot(
            [row.from_gaia, row.from_tic], [ii, ii], color="#c9d1d7", lw=1, zorder=0
        )
    ax.set(
        yticks=y,
        yticklabels=[f"S{v}" for v in a.sector],
        ylim=(-0.62, len(a) - 0.38),
        xlim=(0, 54),
    )
    ax.invert_yaxis()
    ax.set_xlabel("Distance from eclipse centroid (″)", fontsize=9)
    ax.set_title(
        "Six independent sector stacks", loc="left", fontsize=12, pad=11, weight="bold"
    )
    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.16),
        ncol=2,
        frameon=False,
        fontsize=8,
        handletextpad=0.2,
        columnspacing=0.5,
    )
    ax = fig.add_subplot(gs[2])
    repeat = e[e.cycle != 0]
    seed = e[e.cycle == 0].iloc[0]
    sector_index = {s: i for i, s in enumerate(sorted(e.sector.unique()))}
    ax.scatter(
        repeat.sector.map(sector_index),
        repeat.ppm / 1000,
        alpha=0.35,
        s=11,
        color=blue,
        edgecolors="none",
        label="Other covered cycles",
    )
    ax.plot(
        sector_index[seed.sector],
        seed.ppm / 1000,
        "D",
        color=red,
        ms=7,
        label="VULTUR event",
    )
    ax.axhline(0, lw=0.7, color="#99a8b3")
    ax.set(
        xticks=list(sector_index.values()),
        xticklabels=list(sector_index),
        xlabel="TESS sector",
        ylabel="Window depth (parts per thousand)",
    )
    ax.tick_params(axis="x", labelrotation=0, labelsize=8)
    ax.set_title(
        "At the VULTUR event phase", loc="left", fontsize=12, pad=11, weight="bold"
    )
    ax.legend(frameon=False, loc="upper right", fontsize=8.3)
    for aa in fig.axes[1:]:
        aa.spines[["top", "right"]].set_visible(False)
        aa.spines[["left", "bottom"]].set_color("#aeb9c1")
    fig.text(
        0.066,
        0.147,
        f"{a.n.sum()} covered primary-eclipse windows at the published 0.420083-day period localize to the neighbor, 46.1″ away.",
        fontsize=11.1,
        color=dark,
        weight="bold",
    )
    fig.text(
        0.066,
        0.096,
        f"At the phase of VULTUR’s much larger dip, the other {len(repeat)} QLP windows have a median depth of {repeat.ppm.median():.0f} ppm. The original event remains unexplained.".replace(
            "-", "−"
        ),
        fontsize=10.1,
        color=dark,
    )
    fig.text(
        0.066,
        0.048,
        "NASA TESS / MAST TESScut and MIT QLP, ESA Gaia DR4 and the Gaia DR3 eclipsing-binary catalog, Project VULTUR.",
        fontsize=8.8,
        color="#576774",
    )
    fig.savefig(
        out,
        dpi=165,
        bbox_inches="tight",
        pad_inches=0.2,
        pil_kwargs={"lossless": True, "method": 6},
    )
    plt.close(fig)


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=root / "tic-314001570")
    parser.add_argument(
        "--out",
        type=Path,
        default=root.parents[1] / "assets/vultur-eclipse-periods/tic-314001570.webp",
    )
    args = parser.parse_args()
    draw(args.data, args.out)
