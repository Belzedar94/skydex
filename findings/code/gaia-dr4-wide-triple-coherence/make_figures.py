#!/usr/bin/env python3
"""
Generate the publication vector figure (fig_coherence.pdf) for paper.tex
directly from results.json produced by analyze.py.

Usage:
  python3 findings/code/gaia-dr4-wide-triple-coherence/make_figures.py
"""
from __future__ import annotations

import json
import math
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent


def wilson_ci(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    p = k / n
    d = 1.0 + z * z / n
    c = (p + z * z / (2.0 * n)) / d
    h = z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n) / d
    return max(0.0, c - h), min(1.0, c + h)


def main() -> None:
    res = json.loads((HERE / "results.json").read_text(encoding="utf-8"))

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 8.5,
        "axes.labelsize": 9.0,
        "axes.titlesize": 9.5,
        "xtick.labelsize": 8.0,
        "ytick.labelsize": 8.0,
        "legend.fontsize": 7.0,
        "axes.linewidth": 0.8,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })

    fig, (ax1, ax2) = plt.subplots(
        1, 2,
        figsize=(11.4, 4.55),
        gridspec_kw={"width_ratios": [1.12, 1.05], "wspace": 0.62},
    )

    # =========================================================================
    # Panel (a): Chiral Co-Rotation Curve across 50 - 55,000 AU
    # =========================================================================
    ax1.axvspan(500, 2000, color="#ede9fe", alpha=0.65, zorder=0, label=None)
    ax1.axhline(50.0, color="#64748b", lw=1.0, ls="--", zorder=1)
    ax1.text(
        1000.0, 42.1, "Prestellar core zone\n(500–2,000 AU)",
        ha="center", va="bottom", fontsize=7.0, color="#5b21b6", style="italic",
    )

    # Unbinned MLE model curves (combined barycentric, N = 10,494)
    m_comb = res["mle_bary_combined"]
    s_grid = np.geomspace(52.0, 28000.0, 300)
    sh = m_comb["hill2"]["s_half_au"]
    alpha = m_comb["hill2"]["alpha"]
    f_hill = 100.0 * (0.5 + 0.5 / (1.0 + (s_grid / sh) ** alpha))
    a0 = m_comb["a0_exp"]
    sc = m_comb["sc_exp_au"]
    f_exp = 100.0 * (0.5 + a0 * np.exp(-s_grid / sc))

    ax1.plot(
        s_grid, f_hill, color="#0369a1", lw=1.8, zorder=4,
        label=rf"Power-law MLE ($s_{{1/2}}={sh:.0f}$ AU, $\alpha={alpha:.2f}$)",
    )
    ax1.plot(
        s_grid, f_exp, color="#1e293b", lw=1.2, ls=":", zorder=4,
        label=rf"Exponential MLE ($A_0={a0:.3f}$, $s_c={sc:.0f}$ AU)",
    )

    # Gaia DR4 barycentric core (<=4", N = 8,602)
    b_core = res["bins_bary_core"]
    ax1.errorbar(
        [b["med_au"] for b in b_core],
        [100.0 * b["f_pro"] for b in b_core],
        yerr=[100.0 * b["se"] for b in b_core],
        fmt="o", ms=5.0, color="#0284c7", ecolor="#0284c7", elinewidth=1.1,
        capsize=2.2, zorder=6,
        label=f"Gaia DR4 barycentric $\\leq 4''$ ($N={res['counts']['bary_clean_core']:,}$)",
    )

    # El-Badry+2021 x DR4 ultra-wide (>4", N = 1,892)
    b_uw = res["bins_ultrawide_elbadry"]
    ax1.errorbar(
        [b["med_au"] for b in b_uw],
        [100.0 * b["f_pro"] for b in b_uw],
        yerr=[100.0 * b["se"] for b in b_uw],
        fmt="D", ms=4.5, color="#d97706", ecolor="#d97706", elinewidth=1.1,
        capsize=2.2, zorder=5,
        label=f"El-Badry+21 $\\times$ DR4 $>4''$ ($N={res['counts']['ultrawide_elbadry_gt4as']:,}$)",
    )

    # Parity-null control v_rad (combined, N = 10,494)
    b_comb = res["bins_bary_combined"]
    ax1.errorbar(
        [b["med_au"] * 1.04 for b in b_comb],
        [100.0 * b["rad_f"] for b in b_comb],
        yerr=[100.0 * b["rad_se"] for b in b_comb],
        fmt="s", ms=3.6, mfc="white", mec="#64748b", ecolor="#94a3b8",
        elinewidth=0.9, capsize=1.6, zorder=3,
        label=f"Parity-null $v_{{\\rm rad}}$ ($N={res['counts']['combined_barycentric']:,}$)",
    )

    # Physical null optical_pair (N = 7,544)
    b_opt = res["optical_pair_null"]["bins"]
    ax1.errorbar(
        [b["med_au"] * 0.96 for b in b_opt],
        [100.0 * b["f_pro"] for b in b_opt],
        yerr=[100.0 * b["se"] for b in b_opt],
        fmt="^", ms=4.5, color="#dc2626", ecolor="#dc2626", elinewidth=1.0,
        capsize=2.0, zorder=5,
        label=f"Physical null optical_pair ($N={res['counts']['optical_pair_null_clean']:,}$)",
    )

    ax1.set_xscale("log")
    ax1.set_xlim(55.0, 26000.0)
    ax1.set_ylim(41.0, 84.5)
    ax1.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}" if x >= 1 else f"{x}"))
    ax1.set_xlabel(r"Projected outer separation $s$ (AU)")
    ax1.set_ylabel(r"Chiral co-rotation fraction $f_{\rm pro}$ (%)")
    ax1.set_title("(a) Orbital Coherence Across 50–55,000 AU", fontweight="bold", pad=6)
    ax1.grid(True, which="major", ls=":", lw=0.45, color="#cbd5e1", zorder=0)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.94, edgecolor="#cbd5e1")

    # Right y-axis: naive 3D mutual inclination <Phi> = 180 * (1 - f_pro)
    ax1_r = ax1.twinx()
    ax1_r.set_ylim(180.0 * (1.0 - 41.0 / 100.0), 180.0 * (1.0 - 84.5 / 100.0))
    ax1_r.set_ylabel(r"Naive $\langle\Phi\rangle = 180^\circ(1 - f_{\rm pro})$ (deg)", color="#475569")
    ax1_r.tick_params(axis="y", colors="#475569")
    ax1_r.set_yticks([90, 80, 70, 60, 50, 40, 30])

    # =========================================================================
    # Panel (b): Independent Confirmations, Disjoint Splits & Null Controls
    # =========================================================================
    b_lt600 = [b for b in b_comb if b["hi_au"] <= 600]
    k_b600 = sum(b["k"] for b in b_lt600)
    n_b600 = sum(b["n"] for b in b_lt600)
    kr_b600 = sum(b["rad_k"] for b in b_lt600)

    sp = res["splits_lt600au"]
    q = res["quadruples_2plus2"]
    w = res["wds_ground_check"]
    uw_300 = res["bins_ultrawide_elbadry"][0]
    opt_all = res["optical_pair_null"]["all"]

    # (label, k, n, color, marker)
    rows = [
        # Confirmations
        ("Barycentric $<600$ AU", k_b600, n_b600, "#0284c7", "o"),
        ("El-Badry+21 $>4''$ (300–1k AU)", uw_300["k"], uw_300["n"], "#d97706", "D"),
        ("WDS 20–241 yr ($<1$ kAU)", w["cross_instr_lt1000"]["k"], w["cross_instr_lt1000"]["n"], "#059669", "P"),
        ("2+2 Quads spin ($<500$ AU)", q["spin_spin_lt500"]["k"], q["spin_spin_lt500"]["n"], "#7c3aed", "*"),
        ("2+2 Quads spin ($<1$ kAU)", q["spin_spin_lt1000"]["k"], q["spin_spin_lt1000"]["n"], "#7c3aed", "h"),
        None,  # separator
        # Disjoint splits (<600 AU)
        ("Primary binary ($<600$ AU)", sp["primary_binary"]["k"], sp["primary_binary"]["n"], "#0369a1", "o"),
        ("Secondary binary ($<600$ AU)", sp["secondary_binary"]["k"], sp["secondary_binary"]["n"], "#0369a1", "o"),
        ("Ecliptic North ($<600$ AU)", sp["ecliptic_north"]["k"], sp["ecliptic_north"]["n"], "#0284c7", "s"),
        ("Ecliptic South ($<600$ AU)", sp["ecliptic_south"]["k"], sp["ecliptic_south"]["n"], "#0284c7", "s"),
        ("Short $P<350$ d ($<600$ AU)", sp["short_period_lt350d"]["k"], sp["short_period_lt350d"]["n"], "#0ea5e9", "v"),
        ("RP Linear only ($<600$ AU)", sp["rp_linear_only"]["k"], sp["rp_linear_only"]["n"], "#0ea5e9", "^"),
        None,  # separator
        # Null controls
        ("optical_pair null (all)", opt_all["k"], opt_all["n"], "#dc2626", "^"),
        ("Parity-null $v_{\\rm rad}$ ($<600$ AU)", kr_b600, n_b600, "#64748b", "s"),
        ("WDS ground ($\\geq 1$ kAU)", w["cross_instr_ge1000"]["k"], w["cross_instr_ge1000"]["n"], "#dc2626", "P"),
        ("2+2 Quads spin ($\\geq 1$ kAU)", q["spin_spin_ge1000"]["k"], q["spin_spin_ge1000"]["n"], "#dc2626", "h"),
    ]

    ax2.axvline(50.0, color="#64748b", lw=1.0, ls="--", zorder=1)
    y_positions = []
    y_labels = []
    y = len(rows)
    for item in rows:
        if item is None:
            ax2.axhline(y + 0.15, color="#e2e8f0", lw=0.8, zorder=0)
            y -= 0.7
            continue
        label, k, n, color, marker = item
        f = 100.0 * k / n
        lo, hi = wilson_ci(k, n)
        lo_p, hi_p = 100.0 * lo, 100.0 * hi
        ms = 6.5 if marker == "*" else 4.6
        ax2.errorbar(
            f, y, xerr=[[f - lo_p], [hi_p - f]],
            fmt=marker, ms=ms, color=color, ecolor=color,
            elinewidth=1.1, capsize=2.0, zorder=5,
        )
        ax2.text(
            101.5, y, f"{f:4.1f}% ({n:,})",
            ha="right", va="center", fontsize=6.9, color="#334155",
        )
        y_positions.append(y)
        y_labels.append(label)
        y -= 1.0

    ax2.set_yticks(y_positions)
    ax2.set_yticklabels(y_labels, fontsize=7.4)
    ax2.set_xlim(30.0, 103.0)
    ax2.set_xticks([35, 45, 50, 55, 65, 75, 85])
    ax2.set_ylim(y + 0.3, len(rows) + 0.85)
    ax2.set_xlabel("Co-rotation / same-spin fraction (%) [95% Wilson CI]")
    ax2.set_title("(b) Independent Verification & Null Controls", fontweight="bold", pad=6)
    ax2.grid(True, axis="x", ls=":", lw=0.45, color="#cbd5e1", zorder=0)

    out_pdf = HERE / "fig_coherence.pdf"
    fig.savefig(out_pdf, format="pdf", bbox_inches="tight", metadata={"Creator": "make_figures.py", "Title": "Gaia DR4 Wide-Triple Orbital Coherence"})
    plt.close(fig)
    print(f"Wrote {out_pdf} ({out_pdf.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
