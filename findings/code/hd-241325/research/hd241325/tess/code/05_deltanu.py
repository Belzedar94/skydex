"""Search for the large separation (Delta nu) with the autocorrelation of the
sector-averaged, envelope-flattened power spectrum; significance from simulations.
Usage: python -I 05_deltanu.py DATADIR OUTDIR [nsim]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
import lcio, psd as P, segments, simstar
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

D, OUT = sys.argv[1], sys.argv[2]
NSIM = int(sys.argv[3]) if len(sys.argv) > 3 else 100
SEC = [19, 43, 44, 59, 71, 73, 86]
G = np.arange(0.5, 8.0, 0.01)
LO, HI = 1.7, 4.8
LAGS = np.arange(0, 1.6, 0.01)

def flat_mean(segs):
    acc = []
    for t, f in segs:
        nu, pw = P.power_density(t, f, fmax_uhz=10, ofac=10)
        acc.append(np.interp(G, nu, pw))
    m = np.mean(acc, 0)
    s = 1.2 / 2.355 / 0.01
    k = np.exp(-0.5 * (np.arange(-int(4 * s), int(4 * s) + 1) / s) ** 2); k /= k.sum()
    sm = np.convolve(m, k, mode="same")
    return m / sm

def acf(x):
    i = (G >= LO) & (G <= HI)
    y = x[i] - x[i].mean()
    n = len(y)
    out = []
    for L in LAGS:
        k = int(round(L / 0.01))
        out.append(np.sum(y[: n - k] * y[k:]) / np.sum(y * y) if k < n else 0)
    return np.array(out)

def peak(a, lo=0.40, hi=1.0):
    i = (LAGS >= lo) & (LAGS <= hi)
    j = np.argmax(a[i]); return float(LAGS[i][j]), float(a[i][j])

qlp = lcio.load_qlp(D, "SAP_FLUX")
real = {s: segments.prep(*qlp[s][:2]) for s in SEC}

def simone(args):
    seed, numax, gamma = args
    rng = np.random.default_rng(seed)
    segs = []
    for s in SEC:
        t, _ = real[s]
        y = simstar.synth(t, numax, 700.0, 210.0, white=185.0, rng=rng, dt_h=0.5, gamma=gamma)
        segs.append((t, P.detrend_poly(t, y, 1)))
    return peak(acf(flat_mean(segs)))

if __name__ == "__main__":
    res = {}
    sets = {"QLP SAP": qlp, "SPOC PDCSAP": lcio.load_spoc(D, "PDCSAP_FLUX"),
            "own TESScut": lcio.load_tesscut(os.path.join(D, "cut"), decor=True)}
    acfs = {}
    for name, ls in sets.items():
        segs = [segments.prep(*ls[s][:2]) for s in SEC if s in ls]
        a = acf(flat_mean(segs)); acfs[name] = a
        res[name] = peak(a)
    # 43+44 joined (50 d, resolution 0.23 uHz)
    t = np.concatenate([real[43][0], real[44][0]]); f = np.concatenate([real[43][1], real[44][1]])
    a4344 = acf(flat_mean([(t, f)])); res["QLP 43+44 joined"] = peak(a4344)
    with Pool(4) as p:
        null = p.map(simone, [(s, 2.8, 3.0) for s in range(NSIM)])      # smooth hump, no comb
        comb = p.map(simone, [(10000 + s, 2.8, 0.05) for s in range(NSIM)])  # comb with dnu(2.8)=0.584
    res["null_peak_heights_pct"] = [float(np.percentile([x[1] for x in null], q)) for q in (50, 90, 95, 99)]
    res["comb_recovered_lag"] = [float(np.percentile([x[0] for x in comb], q)) for q in (16, 50, 84)]
    res["comb_peak_heights_pct"] = [float(np.percentile([x[1] for x in comb], q)) for q in (16, 50, 84)]
    res["comb_frac_within_0.05_of_true"] = float(np.mean([abs(x[0] - simstar.dnu_from_numax(2.8)) < 0.05 for x in comb]))
    res["null_frac_ge_obs_QLP"] = float(np.mean([x[1] >= res["QLP SAP"][1] for x in null]))
    res["dnu_true_comb"] = simstar.dnu_from_numax(2.8)
    json.dump(res, open(os.path.join(OUT, "deltanu.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
    fig, ax = plt.subplots(figsize=(7, 4))
    cols = {"QLP SAP": "#257de0", "SPOC PDCSAP": "#f47230", "own TESScut": "#00b894"}
    for name, a in acfs.items():
        ax.plot(LAGS, a, color=cols[name], label=name)
    ax.plot(LAGS, a4344, color="0.4", ls="--", label="QLP S43+44 joined")
    ax.axhline(res["null_peak_heights_pct"][2], color="k", ls=":", lw=1, label="95% of null max (no comb)")
    ax.axvspan(0.46, 0.68, color="0.85", alpha=0.6, label="Δν expected for M1 1.5–3.3")
    ax.set_xlim(0, 1.5); ax.set_ylim(-0.6, 1.0); ax.set_xlabel("Lag (µHz)"); ax.set_ylabel("ACF of flattened PSD, 1.7–4.8 µHz")
    ax.legend(fontsize=7, frameon=False); ax.grid(alpha=0.2)
    ax.set_title("Large-separation search", fontsize=10)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig_deltanu_acf.png"), dpi=110)
