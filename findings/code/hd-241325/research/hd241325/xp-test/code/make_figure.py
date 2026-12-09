"""Figure for the XP blue-excess test.  python -I make_figure.py [--results ../data/full_results.json] [--config A_xp_teffprior]"""
import argparse
import json
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
TARGET_C, CTRL_C = "#257de0", "#9c9c9c"
SCEN_C = ["#f47230", "#00b894", "#f2a600", "#ee7fac", "#6a4ce2"]
NAMED = ["M1=1.5 (FLAME RVS): 2 x 1.31", "M1=2.05 (FLAME XP): 2 x 1.50", "M1=2.5 (TESS): 2 x 1.55",
         "M1=3.29 (nss_masses): 2 x 1.87", "M1=4.5: 2 x 2.18"]
SHORT = ["M1 1.5\n2x1.31 (F5)", "M1 2.05\n2x1.50 (F2)", "M1 2.5 TESS\n2x1.55 (F0)", "M1 3.29\n2x1.87 (A5)",
         "M1 4.5\n2x2.18 (A1)"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default=str(HERE.parent / "data" / "full_results.json"))
    ap.add_argument("--config", default="A_xp_teffprior")
    ap.add_argument("--out", default=str(HERE.parent / "fig-xp-test.png"))
    a = ap.parse_args()
    R = json.load(open(a.results))
    C = R["configs"][a.config]
    tg = str(R["target"])
    ctrl = C["controls_used"]
    lab = C["_labels"]
    xp = np.array([l.startswith("XP") for l in lab])
    lam = np.array(C["_lam"])
    res = {k: np.array(v)[xp] for k, v in C["_resid"].items()}
    allc = np.array([res[k] for k in ctrl])
    tmpl = allc.mean(axis=0)
    loo = np.array([res[k] - (allc.sum(axis=0) - res[k]) / (len(ctrl) - 1) for k in ctrl])
    rt = res[tg] - tmpl

    plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                         "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False})
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1.35, 1]})
    m = lam >= 390
    red = (lam >= 550) & (lam <= 900)
    lo, hi = np.percentile(loo, [2.5, 97.5], axis=0)
    p16, p84 = np.percentile(loo, [16, 84], axis=0)
    ax1.fill_between(lam[m], 100 * lo[m], 100 * hi[m], color=CTRL_C, alpha=0.25, lw=0,
                     label=f"{len(ctrl)} control giants, 95% range")
    ax1.fill_between(lam[m], 100 * p16[m], 100 * p84[m], color=CTRL_C, alpha=0.45, lw=0, label="controls, 68% range")
    for i, n in enumerate(NAMED):
        pf = np.array(C["scenarios"][n]["_pair_over_model_target"])[xp]
        pf = (1 + pf) / (1 + np.median(pf[red])) - 1  # shape left after the giant's scale is refitted
        ax1.plot(lam[m], 100 * pf[m], color=SCEN_C[i], lw=1.5, ls="--",
                 label=f"added pair, {SHORT[i].splitlines()[0]}, red end renormalised")
    ax1.plot(lam[m], 100 * rt[m], color=TARGET_C, lw=2, marker="o", ms=3.5, label="HD 241325")
    ax1.axhline(0, color=INK2, lw=0.8)
    ax1.set_xlabel("wavelength (nm)")
    ax1.set_ylabel("data / single-giant model - 1 - control template (%)")
    ax1.set_ylim(-15, 40)
    ax1.set_xlim(385, 1005)
    ax1.grid(color=GRID, lw=0.6)
    ax1.set_title("Gaia DR3 XP residuals after the control template", color=INK, loc="left")
    ax1.legend(fontsize=7, frameon=False, loc="upper right")

    rng = np.random.default_rng(1)
    for i, n in enumerate(NAMED):
        s = C["scenarios"][n]
        nb = np.array(list(s["controls_beta_hat"].values()))
        ib = np.array(list(s["injected_beta_hat"].values()))
        x0 = i
        ax2.scatter(x0 - 0.18 + rng.uniform(-0.07, 0.07, nb.size), 100 * nb, s=9, color=CTRL_C, lw=0,
                    label="controls as observed" if i == 0 else None)
        ax2.scatter(x0 + 0.18 + rng.uniform(-0.07, 0.07, ib.size), 100 * ib, s=9, color=SCEN_C[i], lw=0,
                    label="controls + injected pair" if i == 0 else None)
        ax2.plot([x0 + 0.05, x0 + 0.31], [100 * s["beta_G_pred"]] * 2, color=INK, lw=1.2,
                 label="predicted pair share of G" if i == 0 else None)
        ax2.scatter([x0], [100 * s["target_beta_hat"]], marker="D", s=40, color=TARGET_C, edgecolor="white", lw=1,
                    zorder=5, label="HD 241325" if i == 0 else None)
    ax2.axhline(0, color=INK2, lw=0.8)
    ax2.set_ylim(-5, 12)
    ax2.text(0.99, 0.01, "a few points above 12% are off scale (mainly a 4870 K control)", transform=ax2.transAxes,
             ha="right", va="bottom", fontsize=6.5, color=INK2)
    ax2.set_xticks(range(len(NAMED)))
    ax2.set_xticklabels(SHORT, fontsize=7.5)
    ax2.set_ylabel("fitted pair share of Gaia G flux, beta_hat (%)")
    ax2.grid(color=GRID, lw=0.6, axis="y")
    ax2.set_title("Free-amplitude pair fit, per scenario", color=INK, loc="left")
    ax2.legend(fontsize=7, frameon=False, loc="upper left", ncol=2)
    fig.tight_layout()
    fig.savefig(a.out, dpi=130)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
