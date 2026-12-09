"""Synthetic solar-like oscillator + granulation light curves sampled at real TESS times.
Frequency-domain synthesis (each Fourier coefficient complex Gaussian with variance set by the
limit spectrum), so mode stochasticity and finite lifetimes are reproduced."""
import numpy as np
DAY = 86400.0

def dnu_from_numax(numax):
    return 0.263 * numax ** 0.772  # Stello et al. 2009

def limit_spectrum(nu, numax, a_gran, A_max, gamma=0.05, eps=None, with_gran=True):
    """Single-sided limit spectrum (ppm^2/uHz).
    a_gran: rms (ppm) of each of the two Harvey components (Kallinger et al. 2014 frequencies).
    A_max: rms amplitude (ppm) of a radial mode at numax.  Modes: l=0,1,2 with visibilities 1,1.5,0.6."""
    S = np.zeros_like(nu)
    if with_gran:
        for b in (0.317 * numax ** 0.970, 0.948 * numax ** 0.992):
            S += (2 * np.sqrt(2) / np.pi) * a_gran ** 2 / b / (1 + (nu / b) ** 4)
    if A_max > 0:
        dnu = dnu_from_numax(numax)
        if eps is None: eps = 0.634 + 0.63 * np.log10(dnu)  # Corsaro+2012-like; ~0.5 for dnu~0.6
        sig = 0.66 * numax ** 0.88 / 2.355
        nmin, nmax = int(max(1, (numax - 5 * sig) / dnu)), int((numax + 5 * sig) / dnu) + 1
        for n in range(nmin, nmax + 1):
            for l, vis, off in ((0, 1.0, 0.0), (1, 1.5, 0.5), (2, 0.6, -0.12)):
                f0 = dnu * (n + eps + off)
                if f0 <= 0: continue
                A2 = vis * A_max ** 2 * np.exp(-0.5 * (f0 - numax) ** 2 / sig ** 2)
                S += A2 * 2 / (np.pi * gamma) / (1 + (2 * (nu - f0) / gamma) ** 2)
    return S

def synth(times_d, numax, a_gran, A_max, white=0.0, rng=None, dt_h=1.0 / 6, gamma=0.05, with_gran=True):
    """Return flux (ppm) at times_d (days). Synthesises on a regular grid of step dt_h hours
    spanning all times (padded x1.3) and interpolates."""
    rng = rng or np.random.default_rng()
    t0 = times_d.min()
    span = (times_d.max() - t0) * 1.3 + 10
    dt = dt_h / 24.0
    n = int(2 ** np.ceil(np.log2(span / dt)))
    T = n * dt * DAY
    freqs = np.fft.rfftfreq(n, dt * DAY) * 1e6  # uHz
    S = limit_spectrum(freqs, numax, a_gran, A_max, gamma, with_gran=with_gran)
    df = freqs[1] - freqs[0]
    var = S * df  # power per bin (ppm^2), single-sided
    coef = (rng.normal(size=len(freqs)) + 1j * rng.normal(size=len(freqs))) * np.sqrt(var / 2)
    coef[0] = 0
    x = np.fft.irfft(coef, n) * n / np.sqrt(2)  # so that var(x) = sum(var)
    tg = t0 + np.arange(n) * dt
    off = rng.uniform(0, 0.1 * span)
    y = np.interp(times_d, tg + 0 * off, x)
    if white > 0: y = y + rng.normal(0, white, len(times_d))
    return y
