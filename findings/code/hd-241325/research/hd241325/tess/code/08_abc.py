"""ABC rejection: numax_true of the synthetic stars (flat prior on the simulation grid) whose
estimators lie closest to those of HD 241325. Robust alternative to the kernel likelihood in
07_calibrate.py (which is noisy with 30 realisations per grid point).
Usage: python -I 08_abc.py OUTDIR"""
import sys, os, json
import numpy as np
OUT = sys.argv[1]
S = json.load(open(os.path.join(OUT, "sims.json")))
obs = S["observed"]
sims = [s for s in S["sims"] if s["sys"]]
res = {}
rng = np.random.default_rng(11)
for keys, frac in ((("h1g", "peaknuP"), 0.12), (("h1g", "peaknuP", "h2g"), 0.15), (("h2g",), 0.15), (("peaknuP",), 0.15), (("h1g",), 0.15)):
    ss = [s for s in sims if all(k in s for k in keys)]
    X = np.array([[np.log(s[k]) for k in keys] for s in ss])
    o = np.array([np.log(obs[k]) for k in keys])
    sd = 1.4826 * np.median(np.abs(X - np.median(X, 0)), 0)
    d = np.sqrt((((X - o) / sd) ** 2).sum(1))
    n = max(10, int(frac * len(ss)))
    idx = np.argsort(d)[:n]
    nt = np.array([ss[i]["numax_true"] for i in idx])
    # bootstrap the accepted set for the uncertainty of the percentiles
    boots = [np.percentile(rng.choice(nt, len(nt)), 50) for _ in range(2000)]
    res["+".join(keys)] = {"n_sims": len(ss), "n_accept": n,
                           "pct_2.3_16_50_84_97.7": [float(v) for v in np.percentile(nt, [2.275, 16, 50, 84, 97.725])],
                           "mean": float(nt.mean()), "std": float(nt.std()),
                           "frac_below_2.26": float(np.mean(nt < 2.26)), "frac_below_2.5": float(np.mean(nt < 2.5)),
                           "median_bootstrap_sd": float(np.std(boots)),
                           "accepted_counts": {str(g): int((nt == g).sum()) for g in sorted(set(nt))}}
json.dump(res, open(os.path.join(OUT, "abc.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
