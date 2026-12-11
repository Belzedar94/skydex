"""Score and plot TIC 66955501 against fixed orbital timing predictions."""
import argparse
import csv
import json
from pathlib import Path

import matplotlib
import numpy as np
from astropy.time import Time

matplotlib.use("Agg")
import matplotlib.pyplot as plt

DATA = Path(__file__).resolve().parent
INK = "#1b3141"
TEAL = "#08796f"


def projected_delay(orbit, bjd_tdb, reference_jd_tcb):
    """Unscaled Keplerian delay in minutes at arrival times in BJD TDB."""
    periastron = Time(
        reference_jd_tcb + orbit["t_periastron"], format="jd", scale="tcb"
    ).tdb.jd
    period = orbit["period"]
    eccentricity = orbit["eccentricity"]
    mean_anomaly = 2 * np.pi * (np.asarray(bjd_tdb) - periastron) / period
    eccentric_anomaly = mean_anomaly.copy()
    for _ in range(12):
        error = eccentric_anomaly - eccentricity * np.sin(eccentric_anomaly) - mean_anomaly
        eccentric_anomaly -= error / (1 - eccentricity * np.cos(eccentric_anomaly))

    omega = np.deg2rad(orbit["arg_periastron"])
    axis_light_minutes = (
        orbit["semi_amplitude_primary"] * period * 1440
        * np.sqrt(1 - eccentricity**2) / (2 * np.pi * 299792.458)
    )
    return axis_light_minutes * (
        (np.cos(eccentric_anomaly) - eccentricity) * np.sin(omega)
        + np.sqrt(1 - eccentricity**2) * np.sin(eccentric_anomaly) * np.cos(omega)
    )


def ephemeris_design(dates):
    return np.column_stack([np.ones(len(dates)), (dates - dates.mean()) / 365.25])


def check_tess_scales(model):
    """Recompute the two signed scales from the three TESS campaigns."""
    campaigns = model["campaigns"]
    dates = np.array([2457000 + c["btjd"] for c in campaigns])
    timings = np.array([c["timing_min"] for c in campaigns])
    for model_name in ("true", "wrong"):
        delay = projected_delay(
            model[f"{model_name}_orbit"], dates, model["gaia_reference_jd_tcb"]
        )
        design = np.column_stack([ephemeris_design(dates), delay])
        coefficients, _, rank, _ = np.linalg.lstsq(design, timings, rcond=None)
        if rank != 3 or not np.isclose(
            coefficients[-1], model[f"signed_{model_name}_scale"], atol=1e-8, rtol=0
        ):
            raise ValueError(f"TESS campaigns do not reproduce the {model_name} orbit scale")
        print(f"TESS {model_name} orbit scale: {coefficients[-1]:+.6f}")


def measure(rows):
    """Independently refit each model's epoch and period at fixed orbital signal."""
    timing = {key: np.array([float(row[key]) for row in rows]) for key in
              ("bjd_effective", "shift_min", "sigma68_min", "orbit_min", "control_min")}
    if any(not np.all(np.isfinite(field)) for field in timing.values()):
        raise ValueError("Nonfinite value in the seasonal timing table")
    error = timing["sigma68_min"]
    if np.any(error <= 0):
        raise ValueError("Seasonal timing errors must be positive")
    dates = timing["bjd_effective"]
    design = ephemeris_design(dates)
    signal = {"linear": np.zeros_like(dates), "orbit": timing["orbit_min"],
              "control": timing["control_min"]}
    stats = {}
    for name, delay in signal.items():
        response = timing["shift_min"] - delay
        fit, _, rank, _ = np.linalg.lstsq(design / error[:, None], response / error, rcond=None)
        if rank < 2:
            raise ValueError("An epoch and period need at least two distinct observation dates")
        residual = response - design @ fit
        stats[name] = {
            "adjusted": timing["shift_min"] - design @ fit,
            "rms": np.sqrt(np.mean(residual**2)),
            "chi2": np.sum((residual / error)**2),
        }
    return dates, error, stats


def decimal_year(dates):
    return Time(dates, format="jd", scale="tdb").decimalyear


def render(output, model, results):
    asas_dates = results["ASAS-SN"][0]
    dates = np.linspace(asas_dates.min() - 90, asas_dates.max() + 60, 1400)
    curve = model["signed_true_scale"] * projected_delay(
        model["true_orbit"], dates, model["gaia_reference_jd_tcb"]
    )
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
        "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    })
    fig = plt.figure(figsize=(11.8, 5.5), facecolor="white")
    fig.text(.067, .907, "A 1,044-day clock in the eclipses of TIC 66955501",
             fontsize=21, weight="bold")
    fig.text(.069, .847, "Gaia supplied the outer orbit. Three TESS campaigns fixed "
             "the timing prediction before the ground test.", fontsize=11, color="#435d6c")

    ax = fig.add_axes([.073, .215, .58, .50])
    ax.axhline(0, color="#b0bcc0", lw=1)
    ax.plot(decimal_year(dates), curve, color=TEAL, lw=2, label="Gaia + TESS prediction", zorder=2)
    bar = fig.add_axes([.761, .252, .193, .4])
    fig.text(.761, .752, "Timing error", fontsize=13, weight="bold")
    largest_rms = 0.
    for survey, color, marker, ypos in [
        ("ASAS-SN", "#a24a1c", "o", 1.5), ("ZTF", "#2366a1", "D", .48)
    ]:
        times, error, stats = results[survey]
        ax.errorbar(decimal_year(times), stats["orbit"]["adjusted"], yerr=error, fmt=marker,
                    ms=4.7, mec=color, mfc="white" if survey == "ZTF" else color, ecolor=color,
                    capsize=2.5, lw=.95, label=f"{survey} · {len(times)} seasons", zorder=4)
        for name, position, shade in [("linear", ypos + .11, "#abb7bf"), ("orbit", ypos - .16, TEAL)]:
            rms = stats[name]["rms"]
            largest_rms = max(largest_rms, rms)
            bar.barh(position, rms, .18, color=shade)
            bar.text(rms + .2, position, f"{rms:.1f}", va="center", fontsize=9, weight="bold")
        bar.text(0, ypos + .34, survey, fontsize=10.5, weight="bold")

    years = decimal_year(dates)
    ax.set(xlabel="Observation year", ylabel="Eclipse timing offset (minutes)",
           xlim=(years.min(), years.max()), xticks=np.arange(2014, 2027, 2))
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="upper left", frameon=False, ncol=3, fontsize=8,
              bbox_to_anchor=(-.015, 1.165), handlelength=2.1, columnspacing=1.3)
    bar.set(xlim=(0, largest_rms * 1.23), ylim=(-.12, 2), yticks=[],
            xticks=np.arange(0, largest_rms * 1.2, 5), xlabel="Minutes RMS")
    bar.spines[["left", "right", "top"]].set_visible(False)
    fig.text(.761, .712, "Linear clock", color="#677983", fontsize=9)
    fig.text(.852, .712, "With orbit", color=TEAL, fontsize=9, weight="bold")
    fig.text(.069, .077, "Points show seasonal timing shifts with night-bootstrap uncertainties. "
             "Each survey has its own fitted eclipse epoch and inner period.", fontsize=9, color="#435d6c")
    fig.text(.069, .043, "ASAS-SN was the 12-target test. ZTF was a separate follow-up on this system.    "
             "Sources  ·  Gaia DR4, MAST QLP, ASAS-SN, ZTF/IRSA.", fontsize=8.7, color="#435d6c")
    options = {"pil_kwargs": {"lossless": True, "method": 6}} if output.suffix.lower() == ".webp" else {}
    fig.savefig(output, dpi=190, **options)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, nargs="?", help="Optional plot path (.webp or .png)")
    args = parser.parse_args()
    model = json.loads((DATA / "orbit.json").read_text())
    with (DATA / "season-timings.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))

    check_tess_scales(model)
    print("survey    minima    seasons   RMS linear/orbit [min]    chi2 linear/orbit/control")
    results = {}
    for survey in ("ASAS-SN", "ZTF"):
        for conjunction in ("both", "1", "2"):
            selected = [r for r in rows if r["survey"] == survey and r["conjunction"] == conjunction]
            if len(selected) < 5:  # Ground protocol requires at least five usable seasons.
                continue
            dates, error, stats = measure(selected)
            if conjunction == "both":
                results[survey] = dates, error, stats
            print(f"{survey:9} {conjunction:8} {len(dates):5}      "
                  f"{stats['linear']['rms']:6.2f}/{stats['orbit']['rms']:.2f}            "
                  f"{stats['linear']['chi2']:.2f}/{stats['orbit']['chi2']:.2f}/"
                  f"{stats['control']['chi2']:.2f}")
    if args.output is not None:
        render(args.output, model, results)


if __name__ == "__main__":
    main()
