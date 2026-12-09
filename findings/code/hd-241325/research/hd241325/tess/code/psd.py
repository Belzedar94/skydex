"""Power density spectra and helpers."""
import numpy as np
from astropy.timeseries import LombScargle

DAY = 86400.0

def split_orbits(t, gap=1.0):
    """Indices splitting a sector into segments at gaps > `gap` days."""
    br = np.where(np.diff(t) > gap)[0] + 1
    return np.split(np.arange(len(t)), br)

def detrend_poly(t, f, order=1, gap=1.0):
    """Subtract a low-order polynomial per segment (TESS orbit). Order 1 removes only
    offsets/slopes over ~13 d, which leaves 2-6 d periods (2-5 uHz) essentially intact."""
    f = f.copy()
    for idx in split_orbits(t, gap):
        if len(idx) < 10: continue
        if order < 0: continue
        c = np.polyfit(t[idx] - t[idx].mean(), f[idx], order)
        f[idx] -= np.polyval(c, t[idx] - t[idx].mean())
    return f

def psd(t, f, fmax_uhz=60.0, ofac=1.0, fmin_uhz=None):
    """Power density (ppm^2/uHz), single-sided, calibrated with Parseval so that
    the integral over 0..Nyquist equals the variance of f (ppm^2).
    Returns frequency [uHz], PSD."""
    T = (t.max() - t.min()) * DAY
    df = 1.0 / T * 1e6 / ofac  # uHz
    if fmin_uhz is None: fmin_uhz = df
    nu = np.arange(fmin_uhz, fmax_uhz, df)
    ls = LombScargle(t * DAY, f, center_data=True, fit_mean=False, normalization="psd")
    p = ls.power(nu * 1e-6)
    # 'psd' normalisation: p = |sum f e^{...}|^2 / N-ish ; convert to amplitude^2: A^2 = 4 p / N
    N = len(f)
    amp2 = 4.0 * p / N  # ppm^2 (squared semi-amplitude of a sinusoid)
    # Power density: amp2 / (2 * effective resolution); calibrate effective bandwidth
    # with Parseval on a white-noise realisation sampled the same way.
    return nu, amp2

def calib_density(t, fmax_nyq=None):
    """Effective bandwidth (uHz) that converts squared semi-amplitude spectrum to
    single-sided PSD, from white noise sampled at times t (Parseval)."""
    rng = np.random.default_rng(1)
    w = rng.normal(0, 1000.0, len(t))
    dt = np.median(np.diff(t)) * DAY
    nyq = 0.5 / dt * 1e6
    nu, a2 = psd(t, w, fmax_uhz=nyq)
    # For white noise var = sigma^2 = PSD * nyq  ->  PSD = sigma^2/nyq ; mean(a2)/2 per bin
    return np.mean(a2) / (np.var(w) / nyq)

def power_density(t, f, fmax_uhz=60.0, ofac=1.0):
    nu, a2 = psd(t, f, fmax_uhz, ofac)
    bw = calib_density(t)
    return nu, a2 / bw

def harvey(nu, a, b, nyq):
    eta = np.sinc(0.5 * nu / nyq) ** 2
    return eta * (2 * np.sqrt(2) / np.pi) * a ** 2 / b / (1 + (nu / b) ** 4)

def model(theta, nu, nyq, with_env=True):
    """theta = [W, a1, b1, a2, b2, (H, numax, sigma)].  a in ppm (rms), b in uHz.
    Harvey form of Kallinger et al. (2014) with exponent 4."""
    W, a1, b1, a2, b2 = theta[:5]
    m = W + harvey(nu, a1, b1, nyq) + harvey(nu, a2, b2, nyq)
    if with_env and len(theta) > 5:
        H, numax, sig = theta[5:8]
        eta = np.sinc(0.5 * nu / nyq) ** 2
        m = m + eta * H * np.exp(-0.5 * (nu - numax) ** 2 / sig ** 2)
    return m
