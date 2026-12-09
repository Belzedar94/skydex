"""Turn the forward-model simulations into a numax posterior (approximate Bayesian
computation with a kernel likelihood), and summarise injection-recovery.
Usage: python -I 07_calibrate.py OUTDIR   (reads OUTDIR/sims.json; writes numax_posterior.json,
numax_samples.npy, fig_injection.png)"""
import sys, os, json
import numpy as np
from scipy.stats import gaussian_kde
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

OUT = sys.argv[1]
S = json.load(open(os.path.join(OUT, "sims.json")))
obs = S["observed"]
sims = [s for s in S["sims"] if s["sys"]]
grid = sorted(set(s["numax_true"] for s in sims))
res = {"observed": obs, "per_grid": {}}

def summary(vals):
    return [float(v) for v in np.percentile(vals, [16, 50, 84])]

for est in ("h1g", "peaknuP", "h2g", "peakP"):
    res["per_grid"][est] = {str(g): summary([s[est] for s in sims if s["numax_true"] == g and est in s]) for g in grid}
res["per_grid_white_only"] = {}
for g in sorted(set(s["numax_true"] for s in S["sims"] if not s["sys"])):
    w = [s for s in S["sims"] if not s["sys"] and s["numax_true"] == g]
    res["per_grid_white_only"][str(g)] = {e: summary([s[e] for s in w if e in s]) for e in ("h1g", "peaknuP", "h2g")}

# kernel likelihood on (h1g, peaknuP), all synthetic+systematics sims
like = []
for g in grid:
    X = np.array([[s["h1g"], s["peaknuP"]] for s in sims if s["numax_true"] == g]).T
    k = gaussian_kde(X, bw_method=0.5)
    like.append(float(k([[obs["h1g"]], [obs["peaknuP"]]])[0]))
like = np.array(like)
fine = np.linspace(min(grid), max(grid), 2000)
lf = np.clip(np.interp(fine, grid, like), 0, None)
post = lf / np.trapezoid(lf, fine)
cdf = np.cumsum(post) * (fine[1] - fine[0]); cdf /= cdf[-1]
q = lambda p: float(np.interp(p, cdf, fine))
res["likelihood_grid"] = dict(zip(map(str, grid), like.tolist()))
res["numax_posterior"] = {"2.275": q(0.02275), "16": q(0.16), "50": q(0.5), "84": q(0.84), "97.725": q(0.97725),
                          "mode": float(fine[np.argmax(post)])}
res["P(numax<2.26)"] = float(np.interp(2.26, fine, cdf))
rng = np.random.default_rng(7)
samples = np.interp(rng.uniform(size=200000), cdf, fine)
np.save(os.path.join(OUT, "numax_samples.npy"), samples)

# single-estimator inversions (median relation) for transparency
for est in ("h1g", "peaknuP"):
    med = np.array([res["per_grid"][est][str(g)][1] for g in grid])
    o = np.argsort(med)
    res[f"inverted_{est}"] = float(np.interp(obs[est], med[o], np.array(grid)[o]))

# injection into the real light curves
inj = {}
for nt in sorted(set(s["numax_true"] for s in S["inject"])):
    w = [s for s in S["inject"] if s["numax_true"] == nt]
    inj[str(nt)] = {"A_inj_ppm": w[0]["A"], **{e: summary([s[e] for s in w]) for e in ("h1g", "h2g", "peaknuP")}}
res["inject_real"] = inj
json.dump(res, open(os.path.join(OUT, "numax_posterior.json"), "w"), indent=1)
print(json.dumps(res, indent=1))

# figure: estimator vs true numax, with observed values
fig, ax = plt.subplots(1, 2, figsize=(11, 4.3))
cols = {"h1g": "#257de0", "peaknuP": "#f47230", "h2g": "#00b894"}
lab = {"h1g": "envelope fit (1 Harvey + Gaussian)", "peaknuP": "peak of smoothed ν·P", "h2g": "envelope fit (2 Harvey + Gaussian)"}
for i, est in enumerate(("h1g", "peaknuP", "h2g")):
    lo, me, hi = np.array([res["per_grid"][est][str(g)] for g in grid]).T
    off = (i - 1) * 0.04
    ax[0].errorbar(np.array(grid) + off, me, yerr=[me - lo, hi - me], fmt="o", ms=4, color=cols[est], label=lab[est])
    ax[0].axhline(obs[est], color=cols[est], ls="--", lw=1)
ax[0].plot([1.4, 6.2], [1.4, 6.2], color="0.6", lw=0.8)
ax[0].set_xlabel("True ν_max of synthetic star (µHz)"); ax[0].set_ylabel("Recovered (µHz); dashed: HD 241325")
ax[0].legend(fontsize=7, frameon=False); ax[0].grid(alpha=0.2)
ax[0].set_title("Synthetic stars on real sampling + real systematics", fontsize=10)
# right panel: ABC rejection (08_abc.py logic, 3 estimators) and the adopted Gaussian
ss = [x for x in sims if "h2g" in x]
keys = ("h1g", "peaknuP", "h2g")
X = np.log([[x[k] for k in keys] for x in ss]); o = np.log([obs[k] for k in keys])
sd = 1.4826 * np.median(np.abs(X - np.median(X, 0)), 0)
d = np.sqrt((((X - o) / sd) ** 2).sum(1)); acc = np.array([ss[i]["numax_true"] for i in np.argsort(d)[: int(0.15 * len(ss))]])
ux = np.array(grid); cnt = np.array([(acc == g).sum() for g in grid])
ax[1].bar(ux, cnt / cnt.sum(), width=0.22, color="#257de0", alpha=0.8, label=f"ABC: true ν_max of {len(acc)} closest synthetic stars")
xx = np.linspace(1.4, 6.2, 400); ga = np.exp(-0.5 * ((xx - 3.25) / 0.6) ** 2); ga *= (cnt / cnt.sum()).max() / ga.max()
ax[1].plot(xx, ga, color="0.2", lw=1.2, label="adopted 3.25 ± 0.6 µHz")
top = (cnt / cnt.sum()).max() * 1.12
for x, l in ((2.1, "1.5 M☉"), (2.85, "2.05"), (4.6, "3.3 M☉")):
    ax[1].axvline(x, color="0.5", ls=":"); ax[1].text(x, top, l, ha="center", fontsize=8, color="0.35")
ax[1].set_ylim(0, top * 1.08)
ax[1].set_xlabel("ν_max (µHz)"); ax[1].set_ylabel("Fraction of accepted simulations")
ax[1].set_title(f"ABC calibration: ν_max mean {acc.mean():.2f}, sd {acc.std():.2f} µHz", fontsize=10)
ax[1].legend(fontsize=7, frameon=False, loc="center right")
ax[1].grid(alpha=0.2)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig_numax_calibration.png"), dpi=110)
