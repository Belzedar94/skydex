"""Joint maximum-likelihood / MCMC fit of granulation background + Gaussian envelope to
several independent power density spectra (chi^2 with 2 d.o.f. likelihood, shared model)."""
import numpy as np
from scipy.optimize import minimize
import psd as P

NUMAX_RANGE = (0.8, 10.0)

def unpack(x, kind):
    """x in log space; kind: 'h1', 'h2', 'h1g', 'h2g', or tied models 'kb' / 'kg'
    (granulation frequencies tied to numax with Kallinger et al. 2014:
    b1 = 0.317 numax^0.970, b2 = 0.948 numax^0.992; equal amplitudes a1 = a2)."""
    W = np.exp(x[0])
    if kind in ("kb", "kg"):
        a, numax = np.exp(x[1]), x[2]
        th = [W, a, 0.317 * numax ** 0.970, a, 0.948 * numax ** 0.992]
        if kind == "kg":
            th += [np.exp(x[3]), numax, np.exp(x[4])]
        return th
    if kind.startswith("h1"):
        a1, b1 = np.exp(x[1]), np.exp(x[2]); a2, b2 = 0.0, 1.0; i = 3
    else:
        a1, b1, a2, b2 = np.exp(x[1]), np.exp(x[2]), np.exp(x[3]), np.exp(x[4]); i = 5
    th = [W, a1, b1, a2, b2]
    if kind.endswith("g"):
        H, numax, sig = np.exp(x[i]), x[i + 1], np.exp(x[i + 2])
        th += [H, numax, sig]
    return th

def lnprior(x, kind):
    th = unpack(x, kind)
    W, a1, b1, a2, b2 = th[:5]
    if kind in ("kb", "kg"):
        numax = x[2]
        if not (NUMAX_RANGE[0] < numax < NUMAX_RANGE[1]): return -np.inf
        if not (1 < a1 < 1e5): return -np.inf
        if kind == "kb": return 0.0
    if not (0.05 < b1 < 40): return -np.inf
    if kind.startswith("h2") and not (b1 < b2 < 60): return -np.inf
    if not (1 < a1 < 1e5): return -np.inf
    if kind.startswith("h2") and not (1 < a2 < 1e5): return -np.inf
    if kind.endswith("g"):
        H, numax, sig = th[5:]
        if not (NUMAX_RANGE[0] < numax < NUMAX_RANGE[1]): return -np.inf
        # envelope width: FWHM ~ 0.66 numax^0.88 (Mosser+2012) -> sigma ~ 0.28 numax^0.88; allow x0.4..x2.5
        s0 = 0.66 * numax ** 0.88 / 2.355
        if not (0.4 * s0 < sig < 2.5 * s0): return -np.inf
        if not (1 < H < 1e8): return -np.inf
    return 0.0

def lnlike(x, kind, specs):
    th = unpack(x, kind)
    ll = 0.0
    for nu, pw, nyq in specs:
        m = P.model(th, nu, nyq)
        ll -= np.sum(np.log(m) + pw / m)
    return ll

def lnpost(x, kind, specs):
    lp = lnprior(x, kind)
    if not np.isfinite(lp): return -np.inf
    return lp + lnlike(x, kind, specs)

def guesses(kind, numax0=3.0, W0=50.0):
    base = [np.log(W0)]
    if kind == "kb": return np.array(base + [np.log(700), numax0])
    if kind == "kg": return np.array(base + [np.log(700), numax0, np.log(1e5), np.log(0.28 * numax0 ** 0.88)])
    if kind.startswith("h1"):
        base += [np.log(800), np.log(1.5)]
    else:
        base += [np.log(600), np.log(0.8), np.log(600), np.log(3.0)]
    if kind.endswith("g"):
        base += [np.log(3e5), numax0, np.log(0.28 * numax0 ** 0.88)]
    return np.array(base)

def mle(kind, specs, starts=None):
    best = None
    if starts is None:
        starts = [guesses(kind, n0) for n0 in (1.5, 2.1, 3.0, 4.0, 5.5)] if (kind.endswith("g") or kind == "kb") else [guesses(kind)]
    for x0 in starts:
        for b2 in ([None] if not kind.startswith("h2") else [0.6, 1.5, 3.0, 6.0]):
            x = x0.copy()
            if b2 is not None: x[4] = np.log(b2); x[2] = np.log(b2 / 3)
            if not np.isfinite(lnprior(x, kind)): continue
            r = minimize(lambda y: -lnpost(y, kind, specs), x, method="Nelder-Mead",
                         options=dict(maxiter=40000, maxfev=40000, xatol=1e-6, fatol=1e-6))
            r = minimize(lambda y: -lnpost(y, kind, specs), r.x, method="Nelder-Mead",
                         options=dict(maxiter=40000, maxfev=40000, xatol=1e-7, fatol=1e-7))
            if best is None or r.fun < best.fun: best = r
    return best

def mcmc(kind, specs, x0, nwalk=32, nstep=3000, seed=2):
    import emcee
    rng = np.random.default_rng(seed)
    nd = len(x0)
    p0 = x0 + 1e-3 * rng.normal(size=(nwalk, nd))
    for i in range(nwalk):
        while not np.isfinite(lnpost(p0[i], kind, specs)):
            p0[i] = x0 + 1e-3 * rng.normal(size=nd)
    s = emcee.EnsembleSampler(nwalk, nd, lnpost, args=(kind, specs))
    s.run_mcmc(p0, nstep, progress=False)
    return s.get_chain(discard=nstep // 3, flat=True, thin=5)

def nparams(kind):
    return {"h1": 3, "h2": 5, "h1g": 6, "h2g": 8, "kb": 3, "kg": 5}[kind]
