"""Build per-sector PSD 'specs' for the joint fit from a light-curve set."""
import numpy as np
import lcio, psd as P

def prep(t, f, binh=1.0, order=1, clip=True):
    tb, fb = lcio.bin_to(t, f, binh / 24.0)
    if clip:
        k = lcio.sigma_clip(tb, fb, 5.0, 0.5); tb, fb = tb[k], fb[k]
    fb = P.detrend_poly(tb, fb, order)
    return tb, fb

def make_specs(lcset, sectors, numin=0.7, numax=30.0, order=1, join=None):
    """join: list of tuples of sectors to concatenate into one segment (e.g. [(43,44)])."""
    join = join or []
    groups, used = [], set()
    for g in join:
        if all(s in lcset for s in g) and all(s in sectors for s in g):
            groups.append(g); used |= set(g)
    groups += [(s,) for s in sectors if s in lcset and s not in used]
    specs, lcs = [], []
    for g in groups:
        ts, fs = [], []
        for s in g:
            t, f, _ = lcset[s]
            tb, fb = prep(t, f, order=order)
            ts.append(tb); fs.append(fb)
        t = np.concatenate(ts); f = np.concatenate(fs)
        nu, pw = P.power_density(t, f, fmax_uhz=numax, ofac=1.0)
        nyq = 0.5 / (np.median(np.diff(t)) * P.DAY) * 1e6
        m = nu >= numin
        specs.append((nu[m], pw[m], nyq)); lcs.append((g, t, f))
    return specs, lcs
