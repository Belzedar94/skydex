"""Main asteroseismic analysis of HD 241325 (TIC 367308226).
Usage: python -I 03_analysis.py DATADIR OUTDIR
DATADIR holds the MAST downloads (mastDownload/...) and TESScut cubes (cut/).
Writes fig_lightcurves.png, fig_psd.png and results_fit.json to OUTDIR."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import lcio, psd as P, segments, fit
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

D, OUT = sys.argv[1], sys.argv[2]
SEC = [19, 43, 44, 59, 71, 73, 86]
C = {"QLP SAP": "#257de0", "SPOC PDCSAP": "#f47230", "own TESScut": "#00b894"}
sets = {"QLP SAP": lcio.load_qlp(D, "SAP_FLUX"),
        "SPOC PDCSAP": lcio.load_spoc(D, "PDCSAP_FLUX"),
        "own TESScut": lcio.load_tesscut(os.path.join(D, "cut"), decor=True)}
res = {"sectors": SEC, "note": "S1751 (6 d of data) excluded; QLP KSPSAP/DET_FLUX excluded (spline-detrended, suppresses <~5 uHz)"}

# ---------- light-curve figure ----------
fig, axs = plt.subplots(len(SEC), 1, figsize=(10, 2.0 * len(SEC)), sharey=True)
for ax, s in zip(axs, SEC):
    for name, ls in sets.items():
        if s not in ls: continue
        t, f, lab = ls[s]
        tb, fb = segments.prep(t, f)
        ax.plot(tb, fb / 1e3, ".", ms=1.5, color=C[name], label=name)
    ax.text(0.01, 0.85, f"Sector {s}", transform=ax.transAxes, fontsize=9)
    ax.grid(alpha=0.2)
    ax.set_ylabel("ppt")
from matplotlib.lines import Line2D
axs[0].legend(handles=[Line2D([], [], ls="", marker="o", ms=4, color=c, label=n) for n, c in C.items()],
              loc="upper right", fontsize=8, ncol=3, frameon=False)
axs[-1].set_xlabel("BTJD (d)")
fig.suptitle("HD 241325 TESS light curves: 1-h bins, per-orbit linear trend removed", fontsize=11)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig_lightcurves.png"), dpi=110); plt.close(fig)

# ---------- fits ----------
def summarize(chain, kind):
    th = np.array([fit.unpack(x, kind) for x in chain[:: max(1, len(chain) // 4000)]])
    q = lambda a: [float(v) for v in np.percentile(a, [16, 50, 84])]
    out = {"W": q(th[:, 0]), "a1": q(th[:, 1]), "b1": q(th[:, 2]), "a2": q(th[:, 3]), "b2": q(th[:, 4])}
    if th.shape[1] > 5:
        out.update({"H": q(th[:, 5]), "numax": q(th[:, 6]), "sigma": q(th[:, 7])})
    return out, th

fits_ = {}
for name, ls in sets.items():
    specs, _ = segments.make_specs(ls, SEC, numax=135.0)
    n = sum(len(s[0]) for s in specs)
    entry = {"n_bins": int(n), "segments": len(specs)}
    for kind in ["h1", "h2", "h1g", "h2g"]:
        r = fit.mle(kind, specs)
        entry[kind] = {"mlnL": float(r.fun), "BIC": float(2 * r.fun + fit.nparams(kind) * np.log(n)),
                       "theta": [float(v) for v in fit.unpack(r.x, kind)], "x": [float(v) for v in r.x]}
    for kind in ["h2g", "h1g"]:
        chain = fit.mcmc(kind, specs, np.array(entry[kind]["x"]), nstep=3000)
        entry[kind]["posterior"], th = summarize(chain, kind)
        if name == "QLP SAP" and kind == "h2g":
            np.save(os.path.join(OUT, "chain_qlp_h2g.npy"), th)
    entry["dlnL_env_h2"] = entry["h2"]["mlnL"] - entry["h2g"]["mlnL"]
    entry["dlnL_env_h1"] = entry["h1"]["mlnL"] - entry["h1g"]["mlnL"]
    fits_[name] = (entry, specs)
    res[name] = entry
    print(name, "numax h2g", entry["h2g"]["posterior"]["numax"], "h1g", entry["h1g"]["posterior"]["numax"],
          "dlnL", entry["dlnL_env_h2"], entry["dlnL_env_h1"], flush=True)

# ---------- per-sector numax (h1g, QLP SAP and own) ----------
res["per_sector"] = {}
for name in ["QLP SAP", "own TESScut", "SPOC PDCSAP"]:
    ls = sets[name]; d = {}
    for s in SEC:
        if s not in ls: continue
        specs, _ = segments.make_specs(ls, [s], numax=135.0)
        r = fit.mle("h1g", specs)
        d[s] = float(r.x[4])
    res["per_sector"][name] = d
    print(name, "per-sector numax (h1g MLE):", d, flush=True)

# ---------- mean PSD figure ----------
grid = np.arange(0.3, 135, 0.02)
fig, ax = plt.subplots(1, 2, figsize=(12, 4.6))
for name, ls in sets.items():
    acc = []
    for s in SEC:
        if s not in ls: continue
        t, f, _ = ls[s]
        tb, fb = segments.prep(t, f)
        nu, pw = P.power_density(tb, fb, 135, ofac=10)
        acc.append(np.interp(grid, nu, pw))
    m = np.mean(acc, 0)
    ax[0].loglog(grid, m, color=C[name], lw=0.9, alpha=0.8, label=f"{name} (mean of {len(acc)} sectors)")
    ax[1].plot(grid, m, color=C[name], lw=1.0, alpha=0.8)
e = res["QLP SAP"]["h2g"]
th = e["theta"]
nyq = 0.5 / (1 / 24 * P.DAY) * 1e6
ax[0].loglog(grid, P.model(th, grid, nyq), "k", lw=1.6, label="QLP fit: background + envelope")
ax[0].loglog(grid, P.model(th, grid, nyq, with_env=False), "k--", lw=1.0, label="background only")
ax[1].plot(grid, P.model(th, grid, nyq), "k", lw=1.6)
ax[1].plot(grid, P.model(th, grid, nyq, with_env=False), "k--", lw=1.0)
for a in ax:
    for x, l in ((2.1, "M=1.5"), (2.85, "2.05"), (4.6, "3.3")):
        a.axvline(x, color="0.5", ls=":", lw=0.9)
ax[1].set_xlim(0, 8); ax[1].set_ylim(0, None)
for x, l in ((2.1, "1.5 M☉"), (2.85, "2.05"), (4.6, "3.3 M☉")):
    ax[1].text(x, ax[1].get_ylim()[1] * 0.97, l, fontsize=8, ha="center", va="top", color="0.35")
ax[0].set_xlim(0.3, 135); ax[0].set_ylim(10, 2e6)
ax[0].set_xlabel("Frequency (µHz)"); ax[1].set_xlabel("Frequency (µHz)")
ax[0].set_ylabel("Power density (ppm²/µHz)")
ax[0].legend(fontsize=7, frameon=False, loc="lower left")
pn = e["posterior"]["numax"]
ax[1].set_title(f"QLP SAP 2-Harvey+Gaussian fit (uncalibrated): ν_max = {pn[1]:.2f} (+{pn[2]-pn[1]:.2f}/−{pn[1]-pn[0]:.2f}) µHz", fontsize=10)
ax[0].set_title("Mean power density, 7 sectors (dotted: predicted ν_max for M1)", fontsize=10)
for a in ax: a.grid(alpha=0.2)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig_psd.png"), dpi=110); plt.close(fig)
json.dump(res, open(os.path.join(OUT, "results_fit.json"), "w"), indent=1)
