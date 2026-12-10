"""Replay both seismic observables from nine TESS sectors of detrended photometry."""
import argparse
from pathlib import Path

import numpy as np
from astropy.timeseries import LombScargle
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares
from scipy.stats import binned_statistic

HERE = Path(__file__).resolve().parent
SEASONS = [(8,), (34, 35), (61, 62), (88, 89), (109, 110)]
DF = 0.025  # microhertz
FREQ = np.arange(24, 182.001, DF)
ENVELOPE_GRID = np.arange(14, 246.01, 0.05)
EDGES = np.arange(14, 247, 2)
CENTERS = (EDGES[1:] + EDGES[:-1]) / 2
ORDERS = np.arange(-2, 3)
# Geometry selected from the first three seasons, then frozen for the last two.
RIDGE = 102.6363 + 8.65 * (0.350 + ORDERS)


def season_power(rows):
    periodogram = LombScargle(rows['btjd'], rows['flux_ppm'])
    power = periodogram.power(FREQ * 0.0864, method='fast', normalization='psd')
    normalized = power / gaussian_filter1d(power, 8 / DF)
    full = periodogram.power(ENVELOPE_GRID * 0.0864, method='fast', normalization='psd')
    binned = binned_statistic(ENVELOPE_GRID, full, bins=EDGES, statistic='mean').statistic
    return normalized, binned / binned[(CENTERS > 175) & (CENTERS < 230)].mean()


def fit_spacing(power):
    contrast = gaussian_filter1d(power, 0.22 / DF) / gaussian_filter1d(power, 1.5 / DF)
    peaks = []
    for center in RIDGE:
        window = np.flatnonzero(np.abs(FREQ - center) < 0.62)
        peaks.append(FREQ[window[np.argmax(contrast[window])]])
    return np.polyfit(ORDERS, peaks, 1)[0], np.array(peaks)


def model(x, parameters):
    white, height, center, width, a1, b1, a2, b2 = parameters
    background = a1 / (1 + (x / b1)**4) + a2 / (1 + (x / b2)**4)
    envelope = height * np.exp(-0.5 * ((x - center) / width)**2)
    response = np.sinc(0.0018 * x)**2
    return white + response * (envelope + background), white + response * background


def fit_envelope(power):
    use = (CENTERS >= 19) & (CENTERS <= 239)

    def residual(parameters):
        prediction, _ = model(CENTERS[use], parameters)
        ratio = np.maximum(power[use] / prediction, 1e-12)
        return np.sign(ratio - 1) * np.sqrt(np.maximum(2 * (ratio - np.log(ratio) - 1), 0))

    solutions = []
    for center in (65, 105):
        fit = least_squares(
            residual, [0.65, 4, center, 13, 4, 35, 1.5, 105], x_scale='jac',
            bounds=([0.005, 0.0001, 48, 5, 0.0001, 7, 0.0001, 60],
                    [4, 100, 144, 28, 150, 80, 50, 180]),
            max_nfev=1500, ftol=2e-7, gtol=2e-7, xtol=1e-7,
        )
        if fit.success:
            solutions.append(fit)
    if not solutions:
        raise RuntimeError('Envelope optimizer failed at both initial centers')
    return min(solutions, key=lambda fit: fit.cost).x


def make_figure(path, spectra, envelope, fit, peaks):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    fig, (upper, lower) = plt.subplots(2, 1, figsize=(9, 5.9), layout='constrained')
    fig.suptitle('TIC 185167010  |  Nine TESS sectors resolve the oscillation spectrum',
                 fontsize=15, fontweight='bold')
    curve, background = model(CENTERS, fit)
    upper.step(CENTERS, envelope, where='mid', lw=1, color='#6b7680', label='2 µHz power bins')
    upper.plot(CENTERS, curve, color='#00736d', lw=2, label='Envelope + granulation + noise')
    upper.plot(CENTERS, background, color='#805d40', ls='--', lw=1, label='Granulation + noise')
    upper.axvline(65.2, color='#a84a24', ls=':', label='Hon et al.  65.2 µHz')
    upper.axvline(fit[2], color='#00736d', ls='--', label=f'This fit  {fit[2]:.1f} µHz')
    upper.set(xlim=(20, 231), ylim=(0, np.max(envelope[CENTERS >= 21]) * 1.1),
              ylabel='Relative power density', xlabel='Frequency (µHz)')
    upper.legend(frameon=False, fontsize=8, loc='upper right', ncol=2)
    groups = [(spectra[:3], '#216684', 'Earlier five sectors'),
              (spectra[3:], '#a84a24', 'Later four sectors')]
    for offset, (group, color, label) in enumerate(groups):
        lower.plot(FREQ, gaussian_filter1d(group.mean(axis=0), 0.22 / DF) + offset * 3.4,
                   color=color, lw=1.1, label=label)
    for peak in peaks:
        lower.axvline(peak, color='#00736d', lw=1, ls='--', alpha=0.7)
        lower.text(peak, 0.98, f'{peak:.1f}', va='top', ha='center',
                   transform=lower.get_xaxis_transform(), fontsize=8, color='#13665f')
    lower.set(xlim=(84, 129), ylim=(0, 8.0), yticks=[], ylabel='Scaled power (offset)',
              xlabel='Frequency (µHz)')
    spacing = np.polyfit(ORDERS, peaks, 1)[0]
    lower.set_title(f'Five peaks repeat with a mean spacing of {spacing:.3f} µHz', loc='left', fontsize=11)
    lower.legend(frameon=False, fontsize=8, loc='upper left', bbox_to_anchor=(0, 0.92))
    for ax in (upper, lower):
        ax.spines[['top', 'right']].set_visible(False)
    fig.savefig(path, dpi=144)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--figure', type=Path, help='Write the two-panel figure to this path')
    args = parser.parse_args()
    data = np.genfromtxt(HERE / 'light-curves.csv', delimiter=',', names=True)
    if not np.array_equal(np.unique(data['sector']), np.concatenate(SEASONS)):
        raise ValueError('Incomplete or unexpected sector list')
    products = [season_power(data[np.isin(data['sector'], group)]) for group in SEASONS]
    spectra, envelopes = map(np.array, zip(*products))
    print(f'{len(data)} flux samples in {len(SEASONS)} seasons')
    for label, group in [('early', slice(0, 3)), ('later', slice(3, 5)), ('all', slice(None))]:
        spacing, peaks = fit_spacing(spectra[group].mean(axis=0))
        fit = fit_envelope(envelopes[group].mean(axis=0))
        print(f'{label}: Δν {spacing:.3f} µHz, νmax {fit[2]:.2f} µHz; '
              f'peaks {np.round(peaks, 3)} µHz')
    if args.figure:
        make_figure(args.figure, spectra, envelopes.mean(axis=0), fit, peaks)


if __name__ == '__main__':
    main()
