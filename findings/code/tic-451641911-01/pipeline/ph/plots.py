"""One-page vetting sheet per candidate signal (static PNG, light surface).

Palette: first three slots of the validated default categorical palette
(blue #2a78d6 = data, orange #eb6834 = model / second series); raw points in a
recessive gray; ink/grid tokens from the same reference."""
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.gridspec import GridSpec  # noqa: E402

from .search import phase_dist  # noqa: E402

SURFACE, INK, INK2, MUTED = "#fcfcfb", "#0b0b0b", "#52514e", "#898781"
GRID, AXIS, RAW = "#e1e0d9", "#c3c2b7", "#c9c7bf"
BLUE, ORANGE = "#2a78d6", "#eb6834"

plt.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
    "axes.edgecolor": AXIS, "axes.linewidth": 0.8, "axes.labelcolor": INK2,
    "axes.titlecolor": INK, "axes.titlesize": 10, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.labelsize": 9,
    "xtick.color": MUTED, "ytick.color": MUTED, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "xtick.labelcolor": INK2, "ytick.labelcolor": INK2,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "grid.linestyle": "-",
    "axes.spines.top": False, "axes.spines.right": False,
    "font.family": "sans-serif", "font.sans-serif": ["DejaVu Sans"],
    "legend.frameon": False, "legend.fontsize": 8, "legend.labelcolor": INK2,
})


def year_of(btjd):
    """Calendar year of a TESS time stamp (BTJD = BJD - 2457000)."""
    return int(np.floor(2014.0 + (btjd + 2457000 - 2456658.5) / 365.25))


def _num(v, fmt):
    try:
        v = float(v)
    except (TypeError, ValueError):
        return "?"
    return format(v, fmt) if np.isfinite(v) else "?"


def binned(x, y, w, edges):
    idx = np.digitize(x, edges) - 1
    ok = (idx >= 0) & (idx < len(edges) - 1)
    ws = np.bincount(idx[ok], weights=w[ok], minlength=len(edges) - 1)
    ys = np.bincount(idx[ok], weights=(w * y)[ok], minlength=len(edges) - 1)
    good = ws > 0
    cen = 0.5 * (edges[1:] + edges[:-1])
    return cen[good], ys[good] / ws[good], 1 / np.sqrt(ws[good])


def _ppm(ax):
    ax.set_ylabel("brightness change (ppm)")


def _fold_panel(ax, x_h, y, w, dur_h, depth, half_h, nbins=None, show_raw=True, label=None, color=BLUE):
    sel = np.abs(x_h) < half_h
    if show_raw:
        ax.plot(x_h[sel], (y[sel] - 1) * 1e6, ".", ms=1.5, color=RAW, alpha=0.6, zorder=1, rasterized=True)
    nb = nbins or max(12, int(2 * half_h / (dur_h / 4)))
    c, m, e = binned(x_h[sel], y[sel], w[sel], np.linspace(-half_h, half_h, nb + 1))
    ax.errorbar(c, (m - 1) * 1e6, e * 1e6, fmt="o", ms=4.5, color=color, mec=SURFACE, mew=0.8,
                elinewidth=0.9, capsize=0, zorder=3, label=label)
    return c, m, e


def _box(ax, dur_h, depth_ppm, half_h):
    xs = [-half_h, -dur_h / 2, -dur_h / 2, dur_h / 2, dur_h / 2, half_h]
    ys = [0, 0, -depth_ppm, -depth_ppm, 0, 0]
    ax.plot(xs, ys, color=ORANGE, lw=1.4, zorder=4, label="box model")


def vetting_sheet(path, tic, star_row, sig, interp, lcd, spec_period, spec_sde, products, known_hits=()):
    t, f, dy, season, prod = lcd["t"], lcd["f"], lcd["dy"], lcd["season"], lcd["prod"]
    w = 1 / dy.astype(float) ** 2
    P, t0, D = sig["period"], sig["t0"], sig["duration_h"] / 24
    dur_h, depth = sig["duration_h"], sig["depth_ppm"]
    x_h = phase_dist(t, P, t0) * 24
    half_h = max(3 * dur_h, 5.0)
    seasons = np.unique(season)

    fig = plt.figure(figsize=(15, 12.5))
    gs = GridSpec(5, 6, figure=fig, height_ratios=[0.55, 1.0, 1.0, 1.15, 1.15], hspace=0.62, wspace=0.42,
                  left=0.055, right=0.985, top=0.965, bottom=0.05)

    # ---- header text
    ax = fig.add_subplot(gs[0, :]); ax.axis("off")
    title = f"TIC {tic}   ·   P = {P:.5f} d   ·   depth {depth:.0f} ± {sig['depth_err_ppm']:.0f} ppm   ·   " \
            f"duration {dur_h:.2f} h   ·   ≈{interp['rp_earth']:.2f} Earth radii"
    ax.text(0, 0.95, title, fontsize=14, fontweight="bold", color=INK, va="top")
    dist = star_row.get("d", np.nan)
    star = (f"Star: Tmag {_num(star_row.get('Tmag'), '.2f')}, {_num(dist, '.1f')} pc "
            f"({_num(float(dist) * 3.2616 if dist == dist else np.nan, '.0f')} light-years), "
            f"Teff {_num(star_row.get('Teff'), '.0f')} K, R {_num(star_row.get('rad'), '.2f')} Rsun, "
            f"M {_num(star_row.get('mass'), '.2f')} Msun")
    stats = (f"S/N {sig['snr_red']:.1f} (red-noise corrected; white {sig['snr_white']:.1f})   SDE {sig['sde']:.1f}   "
             f"{sig['n_transits']} transits with data   odd/even Δ {sig['oddeven_sigma']:.1f}σ   "
             f"secondary {sig['secondary_sigma']:.1f}σ   duration/expected {interp['dur_ratio']:.2f}")
    flags = "Flags: " + (", ".join(interp["flags"]) if interp["flags"] else "none")
    known = "Known objects on this star: " + ("; ".join(known_hits) if known_hits else "none in TOI / CTOI / confirmed / TCE lists")
    for i, s in enumerate((star, stats, flags, known)):
        ax.text(0, 0.62 - 0.21 * i, s, fontsize=9.5, color=INK2 if i != 2 else INK, va="top")

    # ---- periodogram
    ax = fig.add_subplot(gs[1, :])
    ax.plot(spec_period, spec_sde, color=BLUE, lw=0.8)
    ax.set_xscale("log")
    ax.set_xlabel("trial period (days)"); ax.set_ylabel("detection strength (SDE)")
    ax.set_title("Transit search periodogram (all sectors combined)")
    for k, lab in ((0.5, "P/2"), (2.0, "2P")):
        if spec_period.min() < P * k < spec_period.max():
            ax.axvline(P * k, color=AXIS, lw=0.8, zorder=0)
            ax.text(P * k, ax.get_ylim()[1], lab, color=MUTED, fontsize=8, ha="center", va="bottom")
    ax.plot([P], [sig["sde"]], "o", ms=7, color=ORANGE, mec=SURFACE, mew=1.2, zorder=5)
    ax.annotate(f"{P:.4f} d", (P, sig["sde"]), xytext=(8, -4), textcoords="offset points", color=INK, fontsize=9)

    # ---- light curve, one small panel per observing season
    n_s = min(len(seasons), 6)
    sub = GridSpec(1, n_s, figure=fig, left=0.055, right=0.985, wspace=0.08,
                   top=gs[2, :].get_position(fig).y1, bottom=gs[2, :].get_position(fig).y0)
    lo, hi = np.percentile((f - 1) * 1e6, [0.3, 99.7])
    for j, s in enumerate(seasons[:n_s]):
        ax = fig.add_subplot(sub[0, j])
        m = season == s
        ax.plot(t[m], (f[m] - 1) * 1e6, ".", ms=1.2, color=RAW, alpha=0.7, rasterized=True)
        edges = np.arange(t[m].min(), t[m].max() + 1 / 12, 1 / 12)
        c, mm, _ = binned(t[m], f[m], w[m], edges)
        ax.plot(c, (mm - 1) * 1e6, ".", ms=2.5, color=BLUE)
        ep = np.arange(np.ceil((t[m].min() - t0) / P), np.floor((t[m].max() - t0) / P) + 1)
        tt = t0 + ep * P
        has = np.array([np.any(np.abs(t[m] - x) < D / 2) for x in tt], bool)
        ax.plot(tt[has], np.full(int(has.sum()), lo), "^", ms=5, color=ORANGE, mec=SURFACE, mew=0.6, clip_on=False)
        ax.set_ylim(lo, hi)
        secs = sorted({products[k]["sector"] for k in np.unique(prod[m])})
        ax.set_title(f"{year_of(t[m].min())}: sector {', '.join(map(str, secs))}", fontsize=9)
        ax.set_xlabel("time (BTJD)")
        if j == 0:
            _ppm(ax)
        else:
            ax.tick_params(labelleft=False)
        ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(3))
    fig.text(0.985, gs[2, :].get_position(fig).y1 + 0.032, "▲ = predicted transit with data",
             ha="right", fontsize=8, color=INK2)

    # ---- folded primary, odd/even, secondary
    ax1 = fig.add_subplot(gs[3, 0:2])
    _fold_panel(ax1, x_h, f, w, dur_h, depth, half_h, label="binned data")
    _box(ax1, dur_h, depth, half_h)
    ax1.set_title("All transits folded"); ax1.set_xlabel("hours from mid-transit"); _ppm(ax1)
    ylim = (min(-2.2 * depth, ax1.get_ylim()[0] * 0.5), max(1.2 * depth, 300))
    yl = np.percentile((f[np.abs(x_h) < half_h] - 1) * 1e6, [1, 99])
    ax1.set_ylim(min(yl[0], -1.6 * depth), max(yl[1], 0.8 * depth))
    ax1.legend(loc="lower right")
    ylim = ax1.get_ylim()

    ax2 = fig.add_subplot(gs[3, 2:4], sharey=ax1)
    ep = np.round((t - t0) / P).astype(int)
    for parity, col, name in ((1, BLUE, "odd"), (0, ORANGE, "even")):
        m = (ep % 2) == parity
        dv = sig["odd_ppm"] if parity else sig["even_ppm"]
        _fold_panel(ax2, x_h[m], f[m], w[m], dur_h, depth, half_h, show_raw=False, color=col,
                    label=f"{name} transits: {dv:.0f} ppm")
    ax2.set_title(f"Odd vs even transits (difference {sig['oddeven_sigma']:.1f}σ)")
    ax2.set_xlabel("hours from mid-transit"); ax2.legend(loc="lower right")
    ax2.set_ylim(ylim)

    ax3 = fig.add_subplot(gs[3, 4:6], sharey=ax1)
    x_sec = phase_dist(t, P, t0 + P / 2) * 24
    _fold_panel(ax3, x_sec, f, w, dur_h, depth, half_h)
    ax3.axhline(-depth, color=ORANGE, lw=1.0, zorder=2)
    ax3.text(-half_h * 0.95, -depth, "primary depth", color=INK2, fontsize=8, va="bottom")
    ax3.set_title("Half an orbit later: secondary eclipse?")
    ax3.text(0.02, 0.97, f"measured {sig['secondary_ppm']:.0f} ppm ({sig['secondary_sigma']:.1f}σ)", transform=ax3.transAxes,
             fontsize=8.5, color=INK2, va="top")
    ax3.set_xlabel("hours from phase 0.5"); ax3.set_ylim(ylim)

    # ---- per-season folds and per-transit depths
    with_tr = [s_ for s_ in seasons if np.any((season == s_) & (np.abs(x_h) < dur_h / 2))]
    fold_seasons = (with_tr + [s_ for s_ in seasons if s_ not in with_tr])[:4]
    n_f = len(fold_seasons)
    sub2 = GridSpec(1, n_f + 2, figure=fig, left=0.055, right=0.985, wspace=0.12,
                    width_ratios=[1] * n_f + [0.28, 2.0],
                    top=gs[4, :].get_position(fig).y1, bottom=gs[4, :].get_position(fig).y0)
    ps = {x["season"]: x for x in sig["per_season"]}
    for j, s in enumerate(fold_seasons):
        ax = fig.add_subplot(sub2[0, j], sharey=ax1)
        m = season == s
        if np.any(np.abs(x_h[m]) < half_h):
            _fold_panel(ax, x_h[m], f[m], w[m], dur_h, depth, half_h, show_raw=True)
        _box(ax, dur_h, depth, half_h)
        d_s = ps.get(int(s), {})
        dtxt = f"{d_s.get('depth', np.nan) * 1e6:.0f} ± {d_s.get('err', np.nan) * 1e6:.0f} ppm" if d_s.get("depth") is not None else "no data"
        ax.set_title(f"{year_of(t[m].min())} only: {dtxt}", fontsize=9)
        ax.set_xlabel("hours"); ax.set_ylim(ylim)
        if j == 0:
            _ppm(ax)
        else:
            ax.tick_params(labelleft=False)

    ax = fig.add_subplot(sub2[0, n_f + 1])
    tr = sig["transits"]
    if tr["epoch"]:
        x = np.arange(len(tr["epoch"]))
        dpt, err = np.array(tr["depth_ppm"], float), np.array(tr["err_ppm"], float)
        ax.axhline(0, color=AXIS, lw=0.8)
        ax.axhline(depth, color=ORANGE, lw=1.2, label=f"average {depth:.0f} ppm")
        ax.errorbar(x, dpt, err, fmt="o", ms=4.5, color=BLUE, mec=SURFACE, mew=0.8, elinewidth=0.9,
                    label="individual transits")
        tt = t0 + np.array(tr["epoch"]) * P
        brk = np.where(np.diff(tt) > 60)[0]
        for b in brk:
            ax.axvline(b + 0.5, color=MUTED, lw=0.8)
        ax.set_xlabel("transit number (vertical lines = gaps between years)")
        ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
        ax.legend(loc="upper right", ncol=2)
    ax.set_ylabel("depth (ppm)")
    ax.set_title(f"Each transit on its own (largest share of signal: {sig['single_frac'] * 100:.0f}%)")

    fig.savefig(path, dpi=100)
    plt.close(fig)
