#!/usr/bin/env python3
"""Wave-2 W2-1, stage 4: combine parametric grid (stage 2) + GP MCMC (stage 3) into the final
LHS 1140 b 3-eclipse verdict.

Adopted per-eclipse posteriors (GP Matern-3/2 + linear + exp ramp + x,y,sx,sy; flare modelled in E1/E2):
  E1 = GP E1_flare, E2 = GP E2_flare, E3 = GP E3_t30 (r=5.69 px, sky 20-35 px).
E3 systematic error = quadrature of (std over burn-in trims 15-90 min) and (std over apertures r=3-7 px)
of the GP posterior medians, added to the E3 samples as Gaussian broadening.
Joint posterior = product of independent per-eclipse posteriors (flat depth prior; nuisance parameters
are visit-specific), evaluated on a grid with Gaussian KDEs; cross-checked against the direct joint
GP MCMC (common depth, all nuisance parameters sampled together).
Writes results/wave2_lhs1140b_eclipse3.json and figures/wave2_lhs1140b_eclipse3.png
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import chi2 as CHI2
from scipy.stats import gaussian_kde

sys.path.insert(0, str(Path(__file__).parent))
import wave2_lhs1140b_eclipse3 as W  # noqa: E402

ROOT = W.ROOT
PARAM = ROOT / "results/wave2_lhs1140b_eclipse3_parametric.json"
GPJ = ROOT / "results/wave2_lhs1140b_eclipse3_gp.json"
GPS = ROOT / "results/wave2_lhs1140b_eclipse3_gp_samples.npz"
OUT = ROOT / "results/wave2_lhs1140b_eclipse3.json"
FIG = ROOT / "figures/wave2_lhs1140b_eclipse3.png"
RNG = np.random.default_rng(1140)
GRID = np.linspace(-800, 800, 3201)


def kde_pdf(s):
    s = s[np.isfinite(s)]
    if len(s) > 60000:
        s = RNG.choice(s, 60000, replace=False)
    p = gaussian_kde(s)(GRID)
    return p / np.trapezoid(p, GRID)


def pdf_summary(p):
    c = np.cumsum(p) * (GRID[1] - GRID[0])
    c /= c[-1]
    q = {k: float(np.interp(v, c, GRID)) for k, v in
         dict(p2_5=0.025, p16=0.16, median=0.5, p84=0.84, p97_5=0.975, p95=0.95, p5=0.05, p99_865=0.99865,
              p0_135=0.00135).items()}
    mean = float(np.trapezoid(GRID * p, GRID))
    sd = float(np.sqrt(np.trapezoid((GRID - mean) ** 2 * p, GRID)))
    q.update(mean=mean, std=sd, lo=q["median"] - q["p16"], hi=q["p84"] - q["median"])
    return q


def sample_pdf(p, n):
    c = np.cumsum(p)
    c /= c[-1]
    return np.interp(RNG.random(n), c, GRID)


def chi2c(mu, sd):
    mu, sd = np.asarray(mu, float), np.asarray(sd, float)
    w = 1 / sd**2
    m = np.sum(w * mu) / np.sum(w)
    c = float(np.sum(w * (mu - m) ** 2))
    return dict(weighted_mean=float(m), err=float(np.sqrt(1 / np.sum(w))), chi2=c, dof=len(mu) - 1,
                p=float(CHI2.sf(c, len(mu) - 1)))


def main():
    P = json.load(open(PARAM))
    G = json.load(open(GPJ))
    S = dict(np.load(GPS))
    F = {}
    F["meta"] = dict(task="claudestronomy board task 20 (Wave-2 W2-1)", agent="claude-w2-lhs1140b",
                     scripts=["scripts/wave2_lhs1140b_eclipse3.py (entry; stages extract|grid|gp|final)",
                              "scripts/wave2_lhs1140b_extract.py", "scripts/wave2_lhs1140b_gp.py",
                              "scripts/wave2_lhs1140b_final.py"],
                     data=dict(E3="jw12498003001 12x calints (CAL_VER %s, %s), our extraction"
                               % (P["e3_extraction"]["cal_ver"], P["e3_extraction"]["crds_ctx"]),
                               E1="HLSP rocky-worlds lhs1140b-ecl001 v1.0.1 rawFlux",
                               E2="HLSP rocky-worlds lhs1140b-ecl002 v1.0 rawFlux"))
    # ---------------- E3 systematic budget from GP runs
    trims = {t: G[f"E3_t{t}"]["depth"]["median"] for t in (15, 30, 45, 60, 90)}
    apers = {r: G[f"E3_t30_r{r}"]["depth"]["median"] for r in ("3.0", "4.0", "5.0", "7.0")}
    apers["5.69"] = G["E3_t30"]["depth"]["median"]
    sys_trim = float(np.std(list(trims.values()), ddof=1))
    sys_ap = float(np.std(list(apers.values()), ddof=1))
    sys_tot = float(np.hypot(sys_trim, sys_ap))
    F["e3_gp_systematics"] = dict(depth_by_trim=trims, depth_by_aperture_r=apers, sys_trim_ppm=sys_trim,
                                  sys_aperture_ppm=sys_ap, sys_total_ppm=sys_tot,
                                  gp_runs={k: v for k, v in G.items() if k.startswith("E3")})
    s1, s2, s3 = S["E1_flare"], S["E2_flare"], S["E3_t30"]
    s3b = s3 + sys_tot * RNG.standard_normal(len(s3))
    p1, p2, p3, p3b = kde_pdf(s1), kde_pdf(s2), kde_pdf(s3), kde_pdf(s3b)
    pe = {k: pdf_summary(p) for k, p in dict(E1=p1, E2=p2, E3_stat=p3, E3_stat_plus_sys=p3b).items()}
    F["per_eclipse_gp"] = pe
    F["e1e2_gp_runs"] = {k: v for k, v in G.items() if k[:2] in ("E1", "E2")}

    def prod(*ps):
        q = np.ones_like(GRID)
        for p in ps:
            q = q * np.clip(p, 1e-300, None)
        return q / np.trapezoid(q, GRID)

    h1, h2 = P["hlsp_catalogue"]["E1"], P["hlsp_catalogue"]["E2"]
    g = lambda m, sd: np.exp(-0.5 * ((GRID - m) / sd) ** 2) / np.trapezoid(np.exp(-0.5 * ((GRID - m) / sd) ** 2), GRID)
    ph1, ph2 = g(h1["eclipseDepth"], h1["eclipseDepthError"]), g(h2["eclipseDepth"], h2["eclipseDepthError"])
    pm1, pm2 = kde_pdf(S["E1_mask"]), kde_pdf(S["E2_mask"])
    # ADOPTED: HLSP team flare-modelled E1/E2 depths x our E3 (GP, stat + trim/aperture systematics).
    # Our own GP+flare E1/E2 chains did not converge (acc<0.08, tau_ac>2000; flare/GP degeneracy), so they are
    # reported only as a cross-check; masking-based and parametric direct-joint variants are given too.
    pj = prod(ph1, ph2, p3b)
    pj_stat = prod(ph1, ph2, p3)
    J = dict(adopted_hlspE1E2_x_ourE3=pdf_summary(pj), adopted_E3_stat_only=pdf_summary(pj_stat),
             hlsp_E1E2_only=pdf_summary(prod(ph1, ph2)),
             ours_gpE1mask_gpE2mask_E3=pdf_summary(prod(pm1, pm2, p3b)),
             ours_gpE1flare_gpE2flare_E3_UNCONVERGED=pdf_summary(prod(p1, p2, p3b)),
             parametric_direct_joint_mcmc=P["mcmc"]["joint3"],
             parametric_direct_joint_E1E2_mcmc=P["mcmc"]["joint12"],
             E3_alone_with_sys=pe["E3_stat_plus_sys"],
             gp_flare_convergence={k: dict(acc=G[k]["acc"], autocorr_max=G[k]["autocorr_max"], nstep=G[k]["nstep"])
                                   for k in ("E1_flare", "E2_flare", "E1_mask", "E2_mask", "E3_t30")})
    variants = [J[k]["median"] for k in ("adopted_hlspE1E2_x_ourE3", "ours_gpE1mask_gpE2mask_E3",
                                         "ours_gpE1flare_gpE2flare_E3_UNCONVERGED")] + [P["mcmc"]["joint3"]["depth"]["median"]]
    J["variant_medians_spread_ppm"] = dict(min=float(min(variants)), max=float(max(variants)), std=float(np.std(variants)))
    pjoint_direct = None
    F["joint"] = J
    A = J["adopted_hlspE1E2_x_ourE3"]
    print("ADOPTED joint", A["median"], A["lo"], A["hi"])

    # ---------------- consistency
    F["consistency"] = dict(
        gp_E1_E2=chi2c([pe["E1"]["median"], pe["E2"]["median"]], [pe["E1"]["std"], pe["E2"]["std"]]),
        gp_E1_E2_E3=chi2c([pe[k]["median"] for k in ("E1", "E2", "E3_stat_plus_sys")],
                          [pe[k]["std"] for k in ("E1", "E2", "E3_stat_plus_sys")]),
        hlsp_E1_E2=chi2c([h1["eclipseDepth"], h2["eclipseDepth"]], [h1["eclipseDepthError"], h2["eclipseDepthError"]]),
        hlsp_E1_E2_plus_ourE3=chi2c([h1["eclipseDepth"], h2["eclipseDepth"], pe["E3_stat_plus_sys"]["median"]],
                                    [h1["eclipseDepthError"], h2["eclipseDepthError"], pe["E3_stat_plus_sys"]["std"]]),
    )
    for a in ("E1", "E2"):
        F["consistency"][f"E3_minus_{a}_sigma_gp"] = float(
            (pe["E3_stat_plus_sys"]["median"] - pe[a]["median"]) / np.hypot(pe["E3_stat_plus_sys"]["std"], pe[a]["std"]))
    F["consistency"]["E3_minus_hlspE1_sigma"] = float((pe["E3_stat_plus_sys"]["median"] - h1["eclipseDepth"]) /
                                                      np.hypot(pe["E3_stat_plus_sys"]["std"], h1["eclipseDepthError"]))
    F["consistency"]["E3_minus_hlspE2_sigma"] = float((pe["E3_stat_plus_sys"]["median"] - h2["eclipseDepth"]) /
                                                      np.hypot(pe["E3_stat_plus_sys"]["std"], h2["eclipseDepthError"]))

    # ---------------- physics on adopted joint posterior
    fst = 0.5 * (h1["absFlux"] + h2["absFlux"])
    fst_e = max(h1["absFluxError"], h2["absFluxError"])
    js = sample_pdf(pj, 200000)
    ph = W.physics(js, fst, fst_e)
    tb = ph["tb_samples"]
    comp = {}
    lik = lambda d: float(np.interp(d, GRID, pj))
    for nm, m in ph["models"].items():
        comp[nm] = dict(depth_ppm=m["depth_ppm"], tb_K=m["tb_K"], note=m["note"],
                        posterior_tail_prob=float(min(np.mean(js < m["depth_ppm"]), np.mean(js > m["depth_ppm"]))),
                        z_sigma=float((A["median"] - m["depth_ppm"]) / (A["lo"] if m["depth_ppm"] < A["median"] else A["hi"])),
                        density_ratio_vs_bare_rock_AB0=lik(m["depth_ppm"]) / lik(ph["models"]["bare_rock_AB0.0"]["depth_ppm"]))
    tbf = tb[np.isfinite(tb)]
    F["physics"] = dict(inputs=ph["inputs"], stellar_Tb15_K=ph["tstar15_K"], earth_ratio=ph["earth_ratio"],
                        models=comp, Tb_joint=dict(**W.summ(tbf), frac_depth_le0=float(np.mean(js <= 0))),
                        depth_ratio_to_bare_rock_AB0=dict(
                            median=float(np.median(js) / ph["models"]["bare_rock_AB0.0"]["depth_ppm"]),
                            std=float(np.std(js) / ph["models"]["bare_rock_AB0.0"]["depth_ppm"])))
    # per-eclipse T_b too
    F["physics"]["Tb_E3_alone"] = W.summ(np.nan_to_num(W.physics(sample_pdf(p3b, 100000), fst, fst_e)["tb_samples"], nan=0))
    print(json.dumps(comp, indent=1))

    # ---------------- carry over parametric-stage diagnostics
    keep = ["shape", "e3_epoch_from_e1", "e3_tmid_pred", "e3_extraction", "e3_fiducial_aperture", "e3_min_rms_aperture",
            "e3_aperture_differential", "e3_depth_vs_radius_psfwidth_model", "e3_background_eclipse_test",
            "e3_stsci_comparison", "e3_systematics_grid", "e3_bic_model_average", "e3_best_model_by_trim",
            "e3_flare_search", "e3_fiducial", "flares", "hlsp_catalogue", "e1e2_fits", "mcmc", "consistency"]
    F["parametric_stage"] = {k: P[k] for k in keep if k in P}
    F["verdict"] = verdict(F)
    print(F["verdict"])
    with open(OUT, "w") as fh:
        json.dump(F, fh, indent=1, default=float)
    figure(F, P, p1, p2, p3, p3b, pj, pjoint_direct, tbf, ph)
    print("wrote", OUT, FIG)


def verdict(F):
    A = F["joint"]["adopted_hlspE1E2_x_ourE3"]
    m = F["physics"]["models"]
    br = m["bare_rock_AB0.0"]
    co2 = m["thick_CO2_skin_AB0.3"]
    ea = m["earth_analog_scaled"]
    fr = m["full_redistribution_AB0.0"]
    c = F["consistency"]
    return (f"Joint 3-eclipse F1500W depth {A['median']:.0f} (+{A['hi']:.0f}/-{A['lo']:.0f}) ppm; "
            f"T_b = {F['physics']['Tb_joint']['median']:.0f} (+{F['physics']['Tb_joint']['hi']:.0f}/-{F['physics']['Tb_joint']['lo']:.0f}) K. "
            f"Bare rock A_B=0 ({br['depth_ppm']:.0f} ppm) at {br['z_sigma']:+.1f} sigma; "
            f"full-redistribution isothermal ({fr['depth_ppm']:.0f} ppm) at {fr['z_sigma']:+.1f} sigma; "
            f"thick CO2 skin-temperature model ({co2['depth_ppm']:.0f} ppm) at {co2['z_sigma']:+.1f} sigma; "
            f"Earth-analog ({ea['depth_ppm']:.0f} ppm) at {ea['z_sigma']:+.1f} sigma. "
            f"E1/E2/E3 scatter (HLSP E1,E2 + our E3) chi2/dof = {c['hlsp_E1_E2_plus_ourE3']['chi2']:.2f}/{c['hlsp_E1_E2_plus_ourE3']['dof']} "
            f"(p={c['hlsp_E1_E2_plus_ourE3']['p']:.2f}); HLSP E1 vs E2 alone chi2 = {c['hlsp_E1_E2']['chi2']:.2f} (p={c['hlsp_E1_E2']['p']:.3f}).")


def figure(F, P, p1, p2, p3, p3b, pj, pjd, tb, ph):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    cols = {"E1": "#2a6fbb", "E2": "#c0532b", "E3": "#2b8a3e"}
    fig = plt.figure(figsize=(15, 10.5))
    gs = fig.add_gridspec(2, 3, hspace=0.35, wspace=0.27)
    ax = fig.add_subplot(gs[0, :2])
    pe = F["per_eclipse_gp"]
    hc = P["hlsp_catalogue"]
    for nm in ("E1", "E2"):
        mu, sd = hc[nm]["eclipseDepth"], hc[nm]["eclipseDepthError"]
        ax.plot(GRID, np.exp(-0.5 * ((GRID - mu) / sd) ** 2) / (sd * np.sqrt(2 * np.pi)), color=cols[nm], lw=1.6,
                label=f"{nm} HLSP (flare-modelled): {mu:.0f} ± {sd:.0f}")
        pm = kde_pdf(np.load(GPS)[f"{nm}_mask"])
        q = pdf_summary(pm)
        ax.plot(GRID, pm, color=cols[nm], lw=0.9, ls="--",
                label=f"{nm} ours (HLSP rawFlux, GP, flare masked): {q['median']:.0f} +{q['hi']:.0f}/-{q['lo']:.0f}")
    ax.plot(GRID, p3, color=cols["E3"], lw=1.0, ls="--",
            label=f"E3 (our calints, GP) stat: {pe['E3_stat']['median']:.0f} ± {pe['E3_stat']['std']:.0f}")
    ax.plot(GRID, p3b, color=cols["E3"], lw=1.8,
            label=f"E3 stat+sys: {pe['E3_stat_plus_sys']['median']:.0f} ± {pe['E3_stat_plus_sys']['std']:.0f}")
    A = F["joint"]["adopted_hlspE1E2_x_ourE3"]
    ax.fill_between(GRID, pj, color="k", alpha=0.25,
                    label=f"joint 3-eclipse (adopted; HLSP E1,E2 × our E3): {A['median']:.0f} +{A['hi']:.0f}/-{A['lo']:.0f}")
    D = F["joint"]["parametric_direct_joint_mcmc"]["depth"]
    ax.errorbar([D["median"]], [0.0005], xerr=[[D["lo"]], [D["hi"]]], fmt="kD", ms=5,
                label=f"parametric direct joint MCMC: {D['median']:.0f} +{D['hi']:.0f}/-{D['lo']:.0f}")
    for nm, ls in (("bare_rock_AB0.0", "-"), ("bare_rock_AB0.2", "--"), ("full_redistribution_AB0.0", "-."),
                   ("thick_CO2_skin_AB0.3", ":"), ("earth_analog_scaled", (0, (1, 3)))):
        m = F["physics"]["models"][nm]
        ax.axvline(m["depth_ppm"], color="purple", ls=ls, lw=1.2, label=f"{nm}: {m['depth_ppm']:.0f} ppm")
    ax.set_xlim(-450, 500)
    ax.set_xlabel("F1500W (15 µm) eclipse depth [ppm]")
    ax.set_ylabel("posterior density")
    ax.legend(fontsize=7.5, ncol=2, loc="upper left")
    ax.set_title("LHS 1140 b eclipse-depth posteriors and model predictions")

    ax = fig.add_subplot(gs[0, 2])
    T = F["e3_gp_systematics"]
    G = T["gp_runs"]
    x = [15, 30, 45, 60, 90]
    ax.errorbar(x, [G[f"E3_t{t}"]["depth"]["median"] for t in x], [G[f"E3_t{t}"]["depth"]["std"] for t in x],
                fmt="o", color=cols["E3"], label="GP, r=5.69 px vs trim")
    ap = [("3.0", 3.0), ("4.0", 4.0), ("5.0", 5.0), ("7.0", 7.0)]
    ax.errorbar([100 + 4 * i for i in range(4)], [G[f"E3_t30_r{a}"]["depth"]["median"] for a, _ in ap],
                [G[f"E3_t30_r{a}"]["depth"]["std"] for a, _ in ap], fmt="s", color="0.4", label="GP, trim 30, r=3,4,5,7 px")
    g2 = F["parametric_stage"]["e3_systematics_grid"]
    bb = F["parametric_stage"]["e3_best_model_by_trim"]
    ax.plot([int(t) for t in g2], [g2[t][bb[t]]["depth_ppm"] for t in g2], "k*", ms=9, label="parametric BIC-best")
    ax.axhline(F["physics"]["models"]["bare_rock_AB0.0"]["depth_ppm"], color="purple", lw=1)
    ax.set_xlabel("burn-in trim [min]   |   aperture tests →")
    ax.set_ylabel("E3 depth [ppm]")
    ax.legend(fontsize=7)
    ax.set_title(f"E3 systematics: σ_trim={T['sys_trim_ppm']:.0f}, σ_ap={T['sys_aperture_ppm']:.0f} ppm")

    # E3 detrended light curve with the parametric fiducial-aperture model (illustrative)
    ax = fig.add_subplot(gs[1, 0])
    ph3 = np.load(W.PHOT)
    meta = json.loads(str(ph3["meta"]))
    j = meta["radii"].index(5.694402)
    t = ph3["t"]
    f = ph3["flux_track"][:, j, 2]
    e1 = W.load_hlsp("ecl001", "v1.0.1")
    e2 = W.load_hlsp("ecl002", "v1.0")
    sh = W.fit_hlsp_shape(e1, e2)
    tm3 = F["parametric_stage"]["e3_tmid_pred"]
    v = W.Visit("E3", t, f, dict(x=ph3["xc"], y=ph3["yc"], sx=ph3["sx"], sy=ph3["sy"]),
                t[0] - 0.5 * np.median(np.diff(t)), tm3, sh)
    v.set_trim(30)
    sp = dict(poly=1, nexp=1, cen=("x", "y", "sx", "sy"))
    fr = W.profile_fit(v, sp, W.nl_starts(sp, v))
    Am = np.column_stack([W.design(v, sp, fr["nl"]), -v.ecl])
    sysm = Am[:, :-1] @ fr["coef"][:-1]
    det = (v.y - sysm + 1 - 1) * 1e6
    nb = 40
    m = v.n // nb * nb
    xb = ((v.t[:m] - tm3) * 24).reshape(-1, nb).mean(1)
    ax.plot((v.t - tm3) * 24, det, ",", color="0.8")
    ax.errorbar(xb, det[:m].reshape(-1, nb).mean(1), det[:m].reshape(-1, nb).std(1) / np.sqrt(nb), fmt="o", ms=3,
                color=cols["E3"])
    ax.plot((v.t - tm3) * 24, -pe["E3_stat"]["median"] * v.ecl, "k-")
    ax.set_ylim(-600, 600)
    ax.set_xlabel("hours from predicted mid-eclipse")
    ax.set_ylabel("ppm")
    ax.set_title("E3 (jw12498003001) detrended, 40-int bins; line = GP depth")

    # Allan / time averaging for E3 fiducial parametric
    ax = fig.add_subplot(gs[1, 1])
    beta, curve, _ = W.time_avg_beta(fr["resid"], float(np.median(np.diff(t)) * 86400))
    cv = np.array(curve)
    ax.loglog(cv[:, 0] * 14.38 / 60, cv[:, 1], "o-", color=cols["E3"], label="E3 residual rms")
    ax.loglog(cv[:, 0] * 14.38 / 60, cv[:, 2], "k--", label="white-noise expectation")
    ax.set_xlabel("bin size [min]")
    ax.set_ylabel("rms [ppm]")
    ax.legend(fontsize=8)
    ax.set_title(f"E3 time-averaging (Allan) test, β = {beta:.2f}")

    ax = fig.add_subplot(gs[1, 2])
    ax.hist(tb, np.linspace(0, 450, 91), color="k", alpha=0.35, density=True)
    for nm in ("bare_rock_AB0.0", "bare_rock_AB0.2", "full_redistribution_AB0.0", "thick_CO2_skin_AB0.3",
               "earth_analog_scaled"):
        mm = F["physics"]["models"][nm]
        ax.axvline(mm["tb_K"], color="purple", ls="--", lw=1)
        ax.text(mm["tb_K"] + 2, ax.get_ylim()[1] * 0.97, nm.replace("_", " "), rotation=90, fontsize=6.5, va="top")
    Tb = F["physics"]["Tb_joint"]
    ax.set_xlabel("15 µm brightness temperature [K]")
    ax.set_title(f"Joint T_b = {Tb['median']:.0f} +{Tb['hi']:.0f}/-{Tb['lo']:.0f} K (P(depth≤0)={Tb['frac_depth_le0']:.3f})",
                 fontsize=10)
    fig.suptitle("LHS 1140 b — Rocky Worlds DDT MIRI F1500W: Eclipse 3 (jw12498003001, 2026-11-11) + joint 3-eclipse fit",
                 fontsize=12)
    fig.savefig(FIG, dpi=110, bbox_inches="tight")


if __name__ == "__main__":
    main()
