"""Forward-model calibration of the numax estimators (synthetic stars on the real QLP sampling)
and injection-recovery into the real light curves.
Usage: python -I 04_simulate.py DATADIR OUTDIR [nreal]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
import lcio, psd as P, segments, simstar, estimators as E

D, OUT = sys.argv[1], sys.argv[2]
NREAL = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 30
SEC = [19, 43, 44, 59, 71, 73, 86]
qlp = lcio.load_qlp(D, "SAP_FLUX")
own = lcio.load_tesscut(os.path.join(D, "cut"), decor=True)

# binned real QLP time stamps and the real (detrended) QLP light curves
real = {s: segments.prep(*qlp[s][:2]) for s in SEC}
# systematics realisation: (own TESScut - QLP SAP)/sqrt(2), on the QLP binned times
sysr = {}
for s in SEC:
    to, fo = segments.prep(*own[s][:2])
    tq, fq = real[s]
    sysr[s] = (np.interp(tq, to, fo) - fq) / np.sqrt(2)

# observed: white level and total excess power 1-8 uHz in the mean PSD
obs_est = E.all_estimators([real[s] for s in SEC])
grid = np.arange(0.3, 135, 0.01)
acc, Wl = [], []
for s in SEC:
    nu, pw = P.power_density(*real[s], fmax_uhz=135, ofac=10)
    acc.append(np.interp(grid, nu, pw)); Wl.append(np.median(pw[(nu > 60) & (nu < 130)]))
mpsd = np.mean(acc, 0); W = float(np.mean(Wl))
band = (grid > 1.0) & (grid < 8.0)
Pobs = float(np.trapezoid(mpsd[band] - W, grid[band]))
nyq = 0.5 / 3600 * 1e6
white_sigma = np.sqrt(W * nyq)
print("observed estimators:", obs_est, "W", W, "white sigma/1h", white_sigma, "P(1-8uHz)", Pobs, flush=True)

def band_power(numax, a, A):
    """Power 1-8 uHz of the limit spectrum after sector-length detrending (approx: use the limit spectrum)."""
    nu = np.arange(1.0, 8.0, 0.002)
    return np.trapezoid(simstar.limit_spectrum(nu, numax, a, A, with_gran=True), nu)

def params(numax, hbr):
    dnu = simstar.dnu_from_numax(numax)
    B = simstar.limit_spectrum(np.array([numax]), numax, 1.0, 0.0)[0]  # per a^2=1
    # A^2 = hbr * B * a^2 * dnu / 3.1  ; take a=1 then scale to observed band power
    A1 = np.sqrt(hbr * B * dnu / 3.1)
    s = np.sqrt(Pobs / band_power(numax, 1.0, A1))
    return s * 1.0, s * A1

def one(args):
    numax, seed, with_sys, mode = args
    rng = np.random.default_rng(seed)
    hbr = float(np.exp(rng.uniform(np.log(1.0), np.log(8.0))))
    a, A = params(numax, hbr)
    segs = []
    perm = rng.permutation(SEC)
    for s, sp in zip(SEC, perm):
        t, f = real[s]
        if mode == "synthetic":
            y = simstar.synth(t, numax, a, A, white=white_sigma, rng=rng, dt_h=0.5)
            if with_sys:
                ts, fs = real[sp][0], sysr[sp]
                y = y + rng.choice([-1, 1]) * np.interp(t - t[0] + ts[0], ts, fs)
        else:  # injection of modes only into the real light curve, expected amplitude passed as hbr
            y = f + simstar.synth(t, numax, 0.0, A, rng=rng, dt_h=0.5, with_gran=False)
        y = P.detrend_poly(t, y, 1)
        segs.append((t, y))
    out = E.all_estimators(segs, do_h2g=(mode != "synthetic" or seed % 2 == 0))
    out.update(numax_true=numax, hbr=hbr, a=float(a), A=float(A), seed=seed, sys=with_sys, mode=mode)
    return out

def onei(a):
    nt, seed, A = a
    rng = np.random.default_rng(seed)
    segs = []
    for s in SEC:
        t, f = real[s]
        y = f + simstar.synth(t, nt, 0.0, A, rng=rng, dt_h=0.5, with_gran=False)
        segs.append((t, P.detrend_poly(t, y, 1)))
    o = E.all_estimators(segs, do_h2g=True)
    o.update(numax_true=nt, A=float(A), seed=seed, mode="inject_real")
    return o

if __name__ == "__main__" and "--test" in sys.argv:
    import time
    for nt in (2.1, 3.0, 4.6):
        t0 = time.time(); print(one((nt, 1, True, "synthetic")), round(time.time() - t0, 1), flush=True)
    sys.exit()

if __name__ == "__main__":
    grid_true = [1.6, 1.9, 2.2, 2.5, 2.8, 3.1, 3.4, 3.8, 4.2, 4.6, 5.2, 6.0]
    jobs = [(nt, 1000 * i + k, True, "synthetic") for i, nt in enumerate(grid_true) for k in range(NREAL)]
    jobs += [(nt, 50000 + 1000 * i + k, False, "synthetic") for i, nt in enumerate([2.1, 3.1, 4.6]) for k in range(NREAL // 2)]
    with Pool(4) as p:
        sims = p.map(one, jobs, chunksize=2)
    # injection into the real light curves with expected amplitudes:
    # A_max(TESS) = 0.85 * 2.5 ppm * L^0.838 / M^1.32  (Huber et al. 2011 scaling, L=900 Lsun)
    inj = []
    def Aexp(M): return 0.85 * 2.5 * 900 ** 0.838 / M ** 1.32
    injjobs = []
    for nt, M in ((2.1, 1.5), (3.0, 2.1), (4.6, 3.3)):
        for k in range(NREAL // 2):
            injjobs.append((nt, 90000 + int(nt * 100) * 100 + k, Aexp(M)))
    with Pool(4) as p:
        inj = p.map(onei, injjobs)
    json.dump({"observed": obs_est, "W": W, "Pobs_1_8": Pobs, "sims": sims, "inject": inj},
              open(os.path.join(OUT, "sims.json"), "w"), indent=0)
    print("done", len(sims), len(inj))
