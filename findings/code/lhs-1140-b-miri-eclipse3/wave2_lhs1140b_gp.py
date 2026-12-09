#!/usr/bin/env python3
"""Wave-2 W2-1, stage 3: Gaussian-process systematics fits (celerite2 Matern-3/2 + white jitter)
for LHS 1140 b E1, E2 (HLSP rawFlux, flare modelled or masked) and E3 (our calints photometry,
several burn-in trims), plus a direct joint 3-eclipse GP fit with a common depth.

Mean model per visit: linear-in-time + one exponential ramp (+ two-timescale flare for E1/E2)
- depth x eclipse shape.  Linear coefficients (offset, slope, ramp amplitude, flare amplitudes)
are marginalised analytically under flat priors (GLS with the GP covariance); emcee samples depth,
ramp tau, flare shape, GP amplitude/timescale and jitter.
Writes results/wave2_lhs1140b_eclipse3_gp.json and results/wave2_lhs1140b_eclipse3_gp_samples.npz
"""
from __future__ import annotations

import json
import os
import zlib
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import celerite2
import emcee
import numpy as np
from celerite2 import terms

sys.path.insert(0, str(Path(__file__).parent))
import wave2_lhs1140b_eclipse3 as W  # noqa: E402

ROOT = W.ROOT
OUTJ = ROOT / "results/wave2_lhs1140b_eclipse3_gp.json"
OUTS = ROOT / "results/wave2_lhs1140b_eclipse3_gp_samples.npz"
MIN = W.MIN
NSTEP, BURN = int(os.environ.get("W2_NSTEP", 12000)), int(os.environ.get("W2_BURN", 4000))


FID_R, FID_ANN, FID_KIND = 5.694402, [20.0, 35.0], "flux_track"  # STScI tso3 radius (a priori), far annulus


def build_visits(e3_radius=FID_R):
    e1 = W.load_hlsp("ecl001", "v1.0.1")
    e2 = W.load_hlsp("ecl002", "v1.0")
    shape = W.fit_hlsp_shape(e1, e2)
    tm1 = shape["tmid_e1"]
    ph = np.load(W.PHOT)
    t3 = ph["t"]
    dt = float(np.median(np.diff(t3)))
    tm3 = tm1 + round((t3.mean() - tm1) / W.P_ORB) * W.P_ORB
    # aperture: a-priori STScI tso3 radius with the far (20-35 px) sky annulus.  The minimum-rms
    # r=4 px aperture is rejected: its depth differs from all other radii at 2.7-4.8 sigma (see report).
    meta = json.loads(str(ph["meta"]))
    j = meta["radii"].index(e3_radius)
    k = [list(a) for a in meta["annuli"]].index(FID_ANN)
    f3 = ph[FID_KIND][:, j, k]
    cen3 = dict(x=ph["xc"], y=ph["yc"], sx=ph["sx"], sy=ph["sy"])
    v3 = W.Visit("E3", t3, f3, cen3, t3[0] - 0.5 * dt, tm3, shape)

    def hv(name, e, tm):
        fm = e["astroModel"] - e["eclipseModel"]
        tp = e["time"][np.nanargmax(fm)]
        v = W.Visit(name, e["time"], e["rawFlux"], dict(x=e["centroid_x"], y=e["centroid_y"], sx=e["centroid_sx"], sy=e["centroid_sy"]),
                    e["time"][0] - 0.5 * dt, tm, shape, flare_peak=tp)
        return v, fm

    v1, fm1 = hv("E1", e1, tm1)
    v2, fm2 = hv("E2", e2, tm1 + shape["e2_epoch_offset"] * W.P_ORB)
    return dict(E1=(v1, fm1), E2=(v2, fm2), E3=(v3, None)), shape


def flare_mask(v, fm, thr_ppm):
    mk = np.zeros(len(v.t_all), bool)
    above = np.where(np.nan_to_num(fm) > thr_ppm * 1e-6)[0]
    mk[max(above.min() - 5, 0):above.max() + 1] = True
    return mk


class GPModel:
    """One visit: theta = [lnTau, (tp, lnRise, lnTf1, lnTf2)?, lnSigGP, lnRho, lnJit]."""

    def __init__(self, v, flare):
        self.v = v
        self.spec = dict(poly=1, nexp=1, cen=("x", "y", "sx", "sy"), flare=flare)
        self.nnl = 1 + (4 if flare else 0) + 3

    def lnlike(self, th, depth):
        v = self.v
        nl = th[: self.nnl - 3]
        lsg, lrho, ljit = th[self.nnl - 3:]
        if not W.in_prior(v, self.spec, nl):
            return -np.inf
        if not (np.log(1e-6) < lsg < np.log(5e-3) and np.log(2 * MIN) < lrho < np.log(2.0)
                and np.log(1e-4) < ljit < np.log(3e-3)):
            return -np.inf
        gp = celerite2.GaussianProcess(terms.Matern32Term(sigma=np.exp(lsg), rho=np.exp(lrho)), mean=0.0)
        try:
            gp.compute(v.t, diag=np.full(v.n, np.exp(2 * ljit)), quiet=False)
        except Exception:
            return -np.inf
        y = v.y + depth * v.ecl
        A = W.design(v, self.spec, nl)
        Kiy = gp.apply_inverse(y)
        KiA = gp.apply_inverse(A)
        M = A.T @ KiA
        b = A.T @ Kiy
        try:
            L = np.linalg.cholesky(M)
        except np.linalg.LinAlgError:
            return -np.inf
        z = np.linalg.solve(L, b)
        # log|K| from celerite: log_likelihood(0) = -0.5 log|K| - n/2 log(2 pi)
        lndetK = -2 * gp.log_likelihood(np.zeros(v.n)) - v.n * np.log(2 * np.pi)
        return -0.5 * (y @ Kiy - z @ z) - 0.5 * lndetK - np.sum(np.log(np.diag(L)))

    def start(self, nl_lsq, sigma):
        return list(nl_lsq) + [np.log(0.3 * sigma), np.log(30 * MIN), np.log(0.95 * sigma)]


def sample(models, common, depth0, th0, seed, nstep=NSTEP, burn=BURN, nwalk=None):
    rng = np.random.default_rng(seed)
    nd = 1 if common else len(models)
    sizes = [m.nnl for m in models]

    def lnp(th):
        ds = [th[0]] * len(models) if common else th[:nd]
        if np.any(np.abs(ds) > 1e-3):
            return -np.inf
        lp, i = 0.0, nd
        for m, s, d in zip(models, sizes, ds):
            l = m.lnlike(th[i:i + s], d)
            if not np.isfinite(l):
                return -np.inf
            lp += l
            i += s
        return lp

    p = np.array(([depth0] if common else list(depth0)) + [x for t in th0 for x in t], float)
    ndim = len(p)
    nwalk = nwalk or max(48, 2 * ndim + 2)
    scale = np.full(ndim, 0.05)
    scale[:nd] = 2e-5
    i = nd
    for m in models:
        if m.spec["flare"]:
            scale[i + 1] = 0.3 * MIN
        i += m.nnl
    p0 = p + scale * rng.standard_normal((nwalk, ndim))
    for w in range(nwalk):
        n = 0
        while not np.isfinite(lnp(p0[w])) and n < 500:
            p0[w] = p + 0.3 * scale * rng.standard_normal(ndim)
            n += 1
    # default affine-invariant stretch move (DE moves mixed poorly for the flare+GP posteriors: acc ~0.03)
    s = emcee.EnsembleSampler(nwalk, ndim, lnp)
    s.run_mcmc(p0, nstep, progress=False)
    ch = s.get_chain(discard=burn, flat=True)
    try:
        tau = s.get_autocorr_time(discard=burn, quiet=True)
    except Exception:
        tau = np.full(ndim, np.nan)
    lp = s.get_log_prob(discard=burn, flat=True)
    return dict(depth=ch[:, :nd] * 1e6, chain=ch, lnp=lp, tau=tau.tolist(), acc=float(np.mean(s.acceptance_fraction)),
                nwalk=nwalk, nstep=nstep, burn=burn, ndim=ndim)


def job(name):
    cfgs = parse(name)
    rad = float(name.split("_r")[-1]) if "_r" in name else FID_R
    V, shape = build_visits(rad)
    models, th0, d0 = [], [], []
    for vis, trim, mode in cfgs:
        v, fm = V[vis]
        mask = flare_mask(v, fm, 100) if mode == "mask" else None
        v.set_trim(trim, extra_mask=mask)
        flare = mode == "flare"
        m = GPModel(v, flare)
        sp = dict(m.spec)
        fr = W.profile_fit(v, sp, W.nl_starts(sp, v))
        models.append(m)
        th0.append(m.start(fr["nl"], fr["sigma"]))
        d0.append(fr["depth_ppm"] * 1e-6)
    common = True  # one depth shared by all visits in the job (single-visit jobs: trivially)
    joint = len(models) > 1
    seed = zlib.crc32(name.encode())
    flare = any(m.spec["flare"] for m in models)
    nstep, burn = (int(NSTEP * 2.5), int(BURN * 2.5)) if flare else (NSTEP, BURN)
    out = sample(models, common, float(np.mean(d0)), th0, seed, nstep=nstep, burn=burn,
                 nwalk=64 if flare else None)
    # posterior summaries of GP hyper-parameters for the last visit (diagnostic)
    hyp = {}
    i = 1
    for (vis, trim, mode), m in zip(cfgs, models):
        c = out["chain"][:, i:i + m.nnl]
        hyp[vis] = dict(sigma_gp_ppm=W.summ(np.exp(c[:, -3]) * 1e6), rho_min=W.summ(np.exp(c[:, -2]) / MIN),
                        jitter_ppm=W.summ(np.exp(c[:, -1]) * 1e6), ramp_tau_min=W.summ(np.exp(c[:, 0]) / MIN),
                        n=m.v.n, trim=trim, mode=mode)
        i += m.nnl
    return name, dict(depth=W.summ(out["depth"][:, 0]), autocorr=out["tau"], autocorr_max=float(np.nanmax(out["tau"])),
                      n_eff_depth=float(out["chain"].shape[0] / max(out["tau"][0], 1) / 1.0) if np.isfinite(out["tau"][0]) else None,
                      acc=out["acc"], nwalk=out["nwalk"], nstep=out["nstep"], burn=out["burn"], ndim=out["ndim"],
                      hyper=hyp), out["depth"][:, 0]


def parse(name):
    # e.g. "E3_t30", "E1_flare", "E1_mask", "joint_E1flare_E2flare_E3t30"
    if name.startswith("joint"):
        return [("E1", 0, "flare"), ("E2", 0, "flare"), ("E3", int(name.split("t")[-1]), "none")]
    vis, rest = name.split("_")[:2]
    if vis == "E3":
        return [("E3", int(rest[1:]), "none")]
    return [(vis, 0, rest)]


# The joint posterior is the product of these independent per-visit posteriors (flat depth prior, visit-specific
# nuisance parameters) and is formed in wave2_lhs1140b_final.py.
JOBS = ["E1_flare", "E2_flare", "E3_t15", "E3_t30", "E3_t45", "E3_t60", "E3_t90", "E3_t30_r4.0", "E3_t30_r5.0",
        "E3_t30_r7.0", "E3_t30_r3.0", "E1_mask", "E2_mask"]
PARTS = ROOT / "results/wave2_lhs1140b_gp_parts"


def run_and_save(name):
    name, r, s = job(name)
    PARTS.mkdir(exist_ok=True)
    np.save(PARTS / f"{name}.npy", s)
    json.dump(r, open(PARTS / f"{name}.json", "w"), indent=1)
    return name, r, s


def main():
    res, samp = {}, {}
    with ProcessPoolExecutor(max_workers=len(JOBS)) as ex:
        for name, r, s in ex.map(run_and_save, JOBS):
            res[name] = r
            samp[name] = s
            print(name, r["depth"]["median"], r["depth"]["std"], "acc", round(r["acc"], 3), "tau_max",
                  round(r["autocorr_max"], 1), flush=True)
    json.dump(res, open(OUTJ, "w"), indent=1)
    np.savez_compressed(OUTS, **samp)
    print("wrote", OUTJ, OUTS)


if __name__ == "__main__":
    main()
