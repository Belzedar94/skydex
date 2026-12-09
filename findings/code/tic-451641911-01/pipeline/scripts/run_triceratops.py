import sys, json, numpy as np, warnings
import os
PROJECT = os.environ.get("PLANET_HUNT_PROJECT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(os.environ.get("PLANET_HUNT_ROOT", os.path.join(os.path.expanduser("~"), "planet-hunt")), "work")
warnings.filterwarnings("ignore")
import triceratops.triceratops as tr
tic, sectors = int(sys.argv[1]), [int(s) for s in sys.argv[2].split(",")]
cc = sys.argv[3] if len(sys.argv) > 3 else None
fit = json.load(open(PROJECT + f"/results/deep/TIC{tic}_s1_fit.json"))
P, T0, T14 = fit["P"]["median"], fit["t0_btjd"]["median"], fit["T14_h"]["median"] / 24
d = np.load(WORK + f"/stars/{tic}.npz")
ph = (d["t"] - T0 + 0.5 * P) % P - 0.5 * P
m = np.abs(ph) < 3 * T14
x, f, e = ph[m], d["f"][m].astype(float), d["dy"][m].astype(float)
# bin to 10-min in phase to keep the likelihood calculation manageable
edges = np.arange(x.min(), x.max() + 1 / 144, 1 / 144); idx = np.digitize(x, edges)
xb, fb, eb = [], [], []
for i in np.unique(idx):
    s = idx == i; w = 1 / e[s] ** 2
    xb.append(np.mean(x[s])); fb.append(np.sum(w * f[s]) / np.sum(w)); eb.append(1 / np.sqrt(np.sum(w)))
xb, fb, eb = map(np.array, (xb, fb, eb))
depth = 1 - np.median(fb[np.abs(xb) < T14 / 4])
print(f"TIC {tic}: {m.sum()} points -> {len(xb)} phase bins; depth {depth*1e6:.0f} ppm; sectors {sectors}", flush=True)
target = tr.target(ID=tic, sectors=np.array(sectors))
target.calc_depths(tdepth=depth)
print(target.stars[["ID", "Tmag", "sep (arcsec)", "fluxratio", "tdepth"]].head(8).to_string(), flush=True)
results = []
for run in range(3):   # TRICERATOPS is Monte Carlo: repeat and report the spread
    target.calc_probs(time=xb, flux_0=fb, flux_err_0=np.mean(eb), P_orb=P, contrast_curve_file=cc, parallel=True, verbose=0)
    results.append((target.FPP, target.NFPP)); print(f"run {run+1}: FPP = {target.FPP:.4f}, NFPP = {target.NFPP:.5f}", flush=True)
print(target.probs[["ID", "scenario", "prob"]].sort_values("prob", ascending=False).head(8).to_string(), flush=True)
fpp = np.array(results)
print(f"RESULT TIC {tic}: FPP = {fpp[:,0].mean():.4f} ± {fpp[:,0].std():.4f}, NFPP = {fpp[:,1].mean():.5f}", flush=True)
json.dump({"tic": tic, "FPP_runs": fpp[:, 0].tolist(), "NFPP_runs": fpp[:, 1].tolist(), "contrast_curve": cc},
          open(PROJECT + f"/results/deep/TIC{tic}_triceratops.json", "w"), indent=1)
