"""Limb-darkened transit model + MCMC fit (numpy only).

The model integrates a quadratic-limb-darkened stellar disk in thin annuli and
measures how much of each annulus the planet's disk covers. Each data point is
averaged over its exposure (10- or 30-minute bins), which matters for 1-2 h
transits. The fit returns Rp/R*, impact parameter, a/R* and the stellar density
implied by the transit shape (the key cross-check against the catalogue star).
"""
import numpy as np

G_CGS = 6.674e-8
def occulted_fraction(z, k, u1=0.25, u2=0.35, m=100):
    """Fraction of stellar flux blocked by a planet of radius k at projected separation z.

    Integrates over thin annuli of the star restricted to the radii the planet can
    touch (|z-k| .. min(1, z+k)), so small planets are resolved finely. For an
    annulus of radius r the planet covers an arc of half-angle alpha."""
    z = np.atleast_1d(z).astype(float)
    lo = np.clip(z - k, 0.0, 1.0)
    hi = np.clip(z + k, 0.0, 1.0)
    frac = (np.arange(m) + 0.5) / m
    r = lo[:, None] + (hi - lo)[:, None] * frac[None, :]
    dr = (hi - lo) / m
    zz = z[:, None]
    c = (r ** 2 + zz ** 2 - k ** 2) / (2 * r * np.maximum(zz, 1e-12))
    alpha = np.arccos(np.clip(c, -1.0, 1.0))
    alpha = np.where(r + zz <= k, np.pi, alpha)
    mu = np.sqrt(np.clip(1 - r ** 2, 0, 1))
    I = 1 - u1 * (1 - mu) - u2 * (1 - mu) ** 2
    blocked = np.sum(alpha * 2 * r * I, axis=1) * dr
    return blocked / (np.pi * (1 - u1 / 3 - u2 / 6))


def model(t, P, t0, k, aR, b, exp_d, u1=0.25, u2=0.35, nsub=7):
    """Relative flux at times t (days) for exposures of length exp_d (days, per point)."""
    off = (np.arange(nsub) + 0.5) / nsub - 0.5
    tt = (t[:, None] + off[None, :] * exp_d[:, None]).ravel()
    ph = 2 * np.pi * (((tt - t0) / P + 0.5) % 1.0 - 0.5)
    inc_cos = b / aR
    x = aR * np.sin(ph)
    y = aR * np.cos(ph) * inc_cos
    z = np.sqrt(x ** 2 + y ** 2)
    front = np.cos(ph) > 0
    f = np.ones(tt.size)
    m = front & (z < 1 + k)
    if m.any():
        f[m] = 1 - occulted_fraction(z[m], k, u1, u2)
    return f.reshape(-1, nsub).mean(axis=1)


def density_from_aR(aR, P_days):
    """Stellar density (g/cm^3) implied by a/R* and the period (circular orbit)."""
    P = P_days * 86400.0
    return 3 * np.pi * aR ** 3 / (G_CGS * P ** 2)


def log_prob(theta, t, f, dy, exp_d, P0, t00, rho_prior=None):
    P, t0, k, log_aR, b, lnjit = theta
    aR = np.exp(log_aR)
    if not (0.002 < k < 0.3 and 1.5 < aR < 300 and 0 <= b < 1 + k and abs(P / P0 - 1) < 0.001
            and abs(t0 - t00) < 0.1 and -15 < lnjit < -5):
        return -np.inf
    mod = model(t, P, t0, k, aR, b, exp_d)
    var = dy ** 2 + np.exp(2 * lnjit)
    lp = -0.5 * np.sum((f - mod) ** 2 / var + np.log(var))
    if rho_prior is not None:   # optional: catalogue density as a prior
        rho = density_from_aR(aR, P)
        lp += -0.5 * ((rho - rho_prior[0]) / rho_prior[1]) ** 2
    return lp


def ensemble_mcmc(logp, p0, args, nwalkers=32, nsteps=3000, seed=1, a=2.0):
    """Affine-invariant ensemble sampler (Goodman & Weare 2010 stretch move)."""
    rng = np.random.default_rng(seed)
    ndim = len(p0)
    scale = np.array([1e-6, 1e-4, 1e-3, 0.02, 0.05, 0.1])
    walkers = p0 + scale * rng.standard_normal((nwalkers, ndim))
    walkers[:, 4] = np.abs(walkers[:, 4])
    lps = np.array([logp(w, *args) for w in walkers])
    for i in range(nwalkers):
        while not np.isfinite(lps[i]):
            walkers[i] = p0 + scale * rng.standard_normal(ndim)
            walkers[i, 4] = abs(walkers[i, 4])
            lps[i] = logp(walkers[i], *args)
    chain = np.empty((nsteps, nwalkers, ndim))
    half = nwalkers // 2
    for s in range(nsteps):
        for first in (0, 1):
            idx = np.arange(first * half, (first + 1) * half)
            other = np.setdiff1d(np.arange(nwalkers), idx)
            z = ((a - 1) * rng.random(half) + 1) ** 2 / a
            partners = walkers[rng.choice(other, half)]
            prop = partners + z[:, None] * (walkers[idx] - partners)
            lp_new = np.array([logp(p, *args) for p in prop])
            accept = np.log(rng.random(half)) < (ndim - 1) * np.log(z) + lp_new - lps[idx]
            walkers[idx[accept]] = prop[accept]
            lps[idx[accept]] = lp_new[accept]
        chain[s] = walkers
    return chain
