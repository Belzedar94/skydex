"""Lane 5 / Experiment 1 driver: flare catalogs + orbital-phase biofluorescence tests."""
from __future__ import annotations

import copy
import json
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import lane5_common as C
import lane5_flares as F

N_RANDOM_PERIODS = 5000
N_SCRAMBLES = 5000
SEED = 20261208

# dataset name -> (data dir, kind, flux column, detrend window [d], gap override?, peak_sig)
DATASETS = {
    "Proxima/TESS-120s": ("Proxima", "120", "PDCSAP_FLUX", 0.25, None, 3.5),
    "Proxima/TESS-20s": ("Proxima", "20", "PDCSAP_FLUX", 0.25, None, 4.0),
    "TRAPPIST-1/TESS-120s": ("TRAPPIST-1", "120", "PDCSAP_FLUX", 0.25, None, 3.5),
    "TRAPPIST-1/K2-SC-SAP": ("TRAPPIST-1_K2", "k2_sc", "SAP_FLUX", 0.08, "thruster", 4.0),
    "LP890-9/TESS-120s": ("LP890-9", "120", "PDCSAP_FLUX", 0.25, None, 3.5),
    "L98-59/TESS-120s": ("L98-59", "120", "PDCSAP_FLUX", 0.25, None, 3.5),
    "TOI-700/TESS-120s": ("TOI-700", "120", "PDCSAP_FLUX", 0.25, None, 3.5),
    "LHS1140/TESS-120s": ("LHS1140", "120", "PDCSAP_FLUX", 0.25, None, 3.5),
    "Wolf1069/TESS-120s": ("Wolf1069", "120", "PDCSAP_FLUX", 0.25, None, 3.5),
    "GJ12/TESS-120s": ("GJ12", "120", "PDCSAP_FLUX", 0.25, None, 3.5),
    "Teegarden/TESS-120s": ("Teegarden", "120", "PDCSAP_FLUX", 0.25, None, 3.5),
    "GJ1061/TESS-120s": ("GJ1061", "120", "PDCSAP_FLUX", 0.25, None, 3.5),
    "Ross128/TESS-120s": ("Ross128", "120", "PDCSAP_FLUX", 0.25, None, 3.5),
}
PRIMARY_DATASETS = [k for k in DATASETS if k != "Proxima/TESS-20s"]  # 20s = robustness copy

MAX_PHASE_SIGMA = 0.10
MIN_FLARES = 8


_EPH = None


def transit_mask(t, host):
    """True outside known transits (so inverted-flux false-alarm test ignores real dips)."""
    global _EPH
    _EPH = _EPH or C.get_ephemerides()
    m = np.ones(len(t), bool)
    for pn in C.HOST_PLANETS.get(host.replace("_K2", ""), []):
        e = _EPH.get(pn, {})
        if e.get("transiting") and e.get("T14_h"):
            ph = ((t - e["T0"]) / e["P"] + 0.5) % 1 - 0.5
            m &= np.abs(ph * e["P"]) > e["T14_h"] / 24
    return m


def build_catalog(ds: str):
    d, kind, col, win, gap, psig = DATASETS[ds]
    lcs = C.load_target(d, kind, flux_col=col)
    flares, T, R, A, TL, AN = [], [], [], [], [], []
    live_s = 0.0
    sectors = []
    for lc in lcs:
        g = 1.5 * lc.cadence_s / 86400.0 if gap == "thruster" else None
        fl, res, sig, act, tail = F.detect_flares(lc, window_days=win, gap_days=g, peak_sig=psig)
        inv = copy.copy(lc)
        mtr = transit_mask(lc.t, d)
        inv.t, inv.f, inv.e = lc.t[mtr], 2.0 - lc.f[mtr], lc.e[mtr]
        n_inverted = len(F.detect_flares(inv, window_days=win, gap_days=g, peak_sig=psig)[0])
        ok = np.isfinite(res)
        ampn = np.zeros(len(res))
        for x in fl:
            a, b, c = x.pop("_gidx")
            ampn[a:c] = res[a:c] / x["amp"]
        flares += fl
        T.append(lc.t[ok]); R.append(res[ok]); A.append(act[ok]); TL.append(tail[ok]); AN.append(ampn[ok])
        live_s += ok.sum() * lc.cadence_s
        sectors.append(dict(sector=lc.sector, cadence_s=lc.cadence_s, n_cad=int(ok.sum()),
                            t0=float(lc.t[0]), t1=float(lc.t[-1]),
                            sigma_frac_median=float(np.nanmedian(sig)) if np.isfinite(sig).any() else None,
                            n_flares=len(fl), n_inverted_false_alarms=n_inverted))
    cad = dict(t=np.concatenate(T) if T else np.array([]), resid=np.concatenate(R) if R else np.array([]),
               active=np.concatenate(A) if A else np.array([], bool),
               tail=np.concatenate(TL) if TL else np.array([], bool),
               ampnorm=np.concatenate(AN) if AN else np.array([]))
    return dict(dataset=ds, host=d, flares=flares, sectors=sectors, live_days=live_s / 86400.0), cad


def test_planet(args):
    ds, host, pname, e, flares, cad, seed = args
    rng = np.random.default_rng(seed)
    out = dict(dataset=ds, planet=pname, n_flares=len(flares))
    t_mid = float(np.median(cad["t"])) if len(cad["t"]) else np.nan
    sphi = C.phase_sigma(e, t_mid)
    out.update(P=e.get("P"), T0=e.get("T0"), epoch_source=e.get("epoch_source"),
               rv_phase_reference=e.get("rv_phase_reference"), phase_sigma_at_data=sphi,
               geom_Rp_over_a_sq=C.geom_factor(e))
    if e.get("a_AU"):
        out["echo_delay_range_s"] = [0.0, float(2 * e["a_AU"] * C.AU_KM / C.C_KMS)]
    if not np.isfinite(sphi) or sphi > MAX_PHASE_SIGMA:
        out["status"] = "not_phaseable (no epoch or phase uncertainty > %.2f)" % MAX_PHASE_SIGMA
        return out
    if len(flares) < MIN_FLARES:
        out["status"] = f"too_few_flares (<{MIN_FLARES})"
        return out
    out["status"] = "tested"
    P, T0, inc = e["P"], e["T0"], e.get("incl")
    tpk = np.array([x["t_peak"] for x in flares])
    ed = np.array([x["ed_s"] for x in flares])
    logED = np.log10(np.clip(ed, 1e-3, None))
    tailfrac = np.clip(np.array([x["tail_ed_s"] for x in flares]) / np.clip(ed, 1e-3, None), -5, 5)
    logdec = np.log10(np.clip([x["t_decay_e_s"] for x in flares], 1.0, None))
    ampn = np.array([x["amp"] for x in flares])
    phi = ((tpk - T0) / P) % 1.0
    Phi = C.lambert_phase_function(phi, inc)
    obs = F.flare_stats(phi, Phi, logED, tailfrac, logdec, ampn)

    # cadence-level arrays (subsample quiescent cadences for speed; keep all flare/tail cadences)
    ep = cad["active"] | cad["tail"]
    stride = max(1, int(np.ceil((~ep).sum() / 150000)))
    keep = ep.copy()
    qi = np.where(~ep)[0][::stride]
    keep[qi] = True
    tc, rc, ac, tlc, anc = (cad[k][keep] for k in ("t", "resid", "active", "tail", "ampnorm"))
    live_per_cad = np.where(ep[keep], 1.0, float(stride))  # weight for exposure
    cad_s = 1.0  # relative units; rate ratio uses exposure-weighted counts

    def epi_stats(phc, phf):
        Phc = C.lambert_phase_function(phc, inc)
        full_c = (phc > 0.25) & (phc < 0.75)
        T_full = np.sum(live_per_cad[full_c]) * cad_s
        T_new = np.sum(live_per_cad[~full_c]) * cad_s
        full_f = (phf > 0.25) & (phf < 0.75)
        lnrate = np.log((full_f.sum() + 0.5) / T_full) - np.log(((~full_f).sum() + 0.5) / T_new)
        epm = ac | tlc

        def slope(m, y):
            x = Phc[m]
            return F._ols_slope(x, y[m]) if m.sum() > 10 and x.std() > 0 else np.nan

        A_f = slope(epm, rc)
        A_q = slope(~epm, rc)
        return dict(ln_rate_ratio_full_new=lnrate, A_flare_episode=A_f,
                    A_flare_episode_ampnorm=slope(epm, anc), A_quiescent=A_q,
                    A_tail_only=slope(tlc, rc), dA_episode_minus_quiet=A_f - A_q)

    obs.update(epi_stats(((tc - T0) / P) % 1.0, phi))
    # light-travel-time echo: a delayed copy (delay tau(phi), weight eps*Phi) shifts the
    # flux-weighted centroid by ~ eps*Phi*tau  => regress centroid offset on Phi*tau.
    cent = np.array([x["t_centroid_minus_peak_s"] for x in flares])
    a_AU = e.get("a_AU") or 0.0

    def xdel(ph):
        return C.lambert_phase_function(ph, inc) * C.echo_delay_s(ph, a_AU, inc)

    obs["eps_echo_centroid_slope"] = float(F._ols_slope(xdel(phi), cent)) if a_AU else np.nan

    # ---- null 1: random periods (+ random T0) -- preserves flare clustering & rotation
    others = [x for x in (e.get("_other_periods") or [])]
    Ps = F.random_periods(P, N_RANDOM_PERIODS, rng, avoid=others)
    T0s = T0 + rng.uniform(0, 1, len(Ps)) * Ps
    nullF = F.vector_null_flare(tpk, logED, tailfrac, logdec, P, T0s, Ps, inc)
    nullF["spearman_ED_Phi"] = np.array([
        np.corrcoef(np.argsort(np.argsort(C.lambert_phase_function(((tpk - a) / b) % 1, inc))),
                    np.argsort(np.argsort(logED)))[0, 1] for a, b in zip(T0s, Ps)])
    nullF["eps_echo_centroid_slope"] = np.array([F._ols_slope(xdel(((tpk - a) / b) % 1), cent)
                                                 for a, b in zip(T0s, Ps)]) if a_AU else np.full(len(Ps), np.nan)
    nullE = {k: np.empty(len(Ps)) for k in ("ln_rate_ratio_full_new", "A_flare_episode",
                                           "A_flare_episode_ampnorm", "A_quiescent", "A_tail_only",
                                           "dA_episode_minus_quiet")}
    for k in range(len(Ps)):
        s = epi_stats(((tc - T0s[k]) / Ps[k]) % 1.0, ((tpk - T0s[k]) / Ps[k]) % 1.0)
        for kk in nullE:
            nullE[kk][k] = s[kk]
    null = {**nullF, **nullE}

    # ---- null 2: phase scramble (shuffle flare properties among flares)
    scr = {k: np.empty(N_SCRAMBLES) for k in ("beta_lnED_vs_Phi", "dmed_logED", "dmean_tailfrac",
                                             "beta_tailfrac_vs_Phi")}
    full = (phi > 0.25) & (phi < 0.75)
    for k in range(N_SCRAMBLES):
        p = rng.permutation(len(phi))
        le, tf = logED[p], tailfrac[p]
        scr["beta_lnED_vs_Phi"][k] = F._ols_slope(Phi, np.log(10) * le)
        scr["beta_tailfrac_vs_Phi"][k] = F._ols_slope(Phi, tf)
        if full.sum() >= 2 and (~full).sum() >= 2:
            scr["dmed_logED"][k] = np.median(le[full]) - np.median(le[~full])
            scr["dmean_tailfrac"][k] = tf[full].mean() - tf[~full].mean()
        else:
            scr["dmed_logED"][k] = scr["dmean_tailfrac"][k] = np.nan

    tests = {}
    for k, v in obs.items():
        if k in ("n_full", "n_new"):
            continue
        rec = dict(observed=v)
        if k in null:
            nv = null[k][np.isfinite(null[k])]
            rec.update(p_random_period=F.pvalue_two_sided(v, nv), null_median=float(np.median(nv)),
                       null_std=float(np.std(nv)), null_p2p5_p97p5=np.percentile(nv, [2.5, 97.5]).tolist())
        if k in scr:
            rec["p_phase_scramble"] = F.pvalue_two_sided(v, scr[k])
        tests[k] = rec
    out["n_full_phase_flares"] = obs["n_full"]
    out["n_new_phase_flares"] = obs["n_new"]
    out["tests"] = tests

    # ---- biofluorescence upper limit: ED_obs = ED_*(1 + eps*Phi), eps = A_F (Rp/a)^2
    b = tests["beta_lnED_vs_Phi"]
    sig = b["null_std"]
    beta_ul = max(b["observed"] - b["null_median"], 0.0) + 1.645 * sig
    eps_ul = float(np.expm1(beta_ul))
    # injection check on the real catalogue: smallest eps flagged at two-sided p<0.05
    grid = np.logspace(-4, 1.5, 300)
    eps_det = np.nan
    nb = null["beta_lnED_vs_Phi"]
    for eps in grid:
        bi = F._ols_slope(Phi, np.log(10) * logED + np.log1p(eps * Phi))
        if F.pvalue_two_sided(bi, nb) < 0.05 and bi > np.median(nb):
            eps_det = float(eps)
            break
    g = C.geom_factor(e)
    out["upper_limits"] = dict(
        beta_null_std=sig, eps_fractional_echo_UL95=eps_ul, eps_injection_detect_threshold=eps_det,
        fluorescent_albedo_A_F_UL95=eps_ul / g if g else None,
        reflected_contrast_full_phase_Ag0p3=0.3 * g if g else None,
        shortfall_factor_vs_A_F_1=(eps_ul / g) if g else None,
    )
    # stacked-phase profile (10 bins) of flare-episode residuals for figures
    bins = np.linspace(0, 1, 11)
    phc = ((tc - T0) / P) % 1.0
    epm = ac | tlc
    prof = []
    for i in range(10):
        m = epm & (phc >= bins[i]) & (phc < bins[i + 1])
        prof.append(float(np.mean(rc[m])) if m.sum() else None)
    out["episode_phase_profile_10bins"] = prof
    out["flare_phases"] = phi.tolist()
    out["_null_beta"] = nb  # removed before serialisation
    return out


def run():
    eph = C.get_ephemerides()
    cats, cads = {}, {}
    with ProcessPoolExecutor(8) as ex:
        for ds, (cat, cad) in zip(DATASETS, ex.map(build_catalog, DATASETS)):
            cats[ds], cads[ds] = cat, cad
            print(f"{ds}: {len(cat['flares'])} flares in {cat['live_days']:.1f} d", flush=True)
    jobs = []
    for i, ds in enumerate(DATASETS):
        host = DATASETS[ds][0]
        planets = C.HOST_PLANETS[host]
        for j, pn in enumerate(planets):
            e = dict(eph.get(pn, {}))
            e["_other_periods"] = [eph[q]["P"] for q in planets if q != pn and eph.get(q, {}).get("P")]
            jobs.append((ds, host, pn, e, cats[ds]["flares"], cads[ds], SEED + 1000 * i + j))
    with ProcessPoolExecutor(16) as ex:
        res = list(ex.map(test_planet, jobs))

    # ---- multiple-testing correction over primary tests (random-period p-values)
    plist = []
    for r in res:
        if r.get("status") != "tested" or r["dataset"] not in PRIMARY_DATASETS:
            continue
        for k, v in r["tests"].items():
            if "p_random_period" in v and np.isfinite(v["p_random_period"]):
                plist.append((r["dataset"], r["planet"], k, v["p_random_period"]))
    q = F.bh_qvalues([p[3] for p in plist]) if plist else []
    for (ds, pn, k, p), qq in zip(plist, q):
        for r in res:
            if r["dataset"] == ds and r["planet"] == pn:
                r["tests"][k]["q_BH_all_primary"] = float(qq)

    # ---- stacked HZ test (one designated HZ planet per system, primary datasets)
    stack_rows = []
    for r in res:
        host = DATASETS[r["dataset"]][0]
        if r["dataset"] in PRIMARY_DATASETS and C.HZ_PLANETS.get(host) == r["planet"] and r.get("status") == "tested":
            stack_rows.append(r)
    stacked = None
    if stack_rows:
        w_eps, w_AF = [], []
        for r in stack_rows:
            b = r["tests"]["beta_lnED_vs_Phi"]
            g = r["geom_Rp_over_a_sq"]
            w_eps.append((b["observed"] - b["null_median"], b["null_std"], r["_null_beta"] - b["null_median"]))
            w_AF.append(((b["observed"] - b["null_median"]) / g, b["null_std"] / g, (r["_null_beta"] - b["null_median"]) / g))

        def combine(rows):
            wts = np.array([1 / s ** 2 for _, s, _ in rows])
            est = float(np.sum(wts * np.array([x for x, _, _ in rows])) / wts.sum())
            err = float(1 / np.sqrt(wts.sum()))
            n = min(len(nl) for _, _, nl in rows)
            nullc = np.sum([w * nl[:n] for w, (_, _, nl) in zip(wts, rows)], axis=0) / wts.sum()
            p = F.pvalue_two_sided(est, nullc)
            return dict(estimate=est, sigma=err, p_random_period=p,
                        UL95=max(est, 0) + 1.645 * float(np.std(nullc)))

        stacked = dict(planets=[f"{r['planet']} ({r['dataset']})" for r in stack_rows],
                       eps_fractional_echo=combine(w_eps), fluorescent_albedo_A_F=combine(w_AF))
    for r in res:
        r.pop("_null_beta", None)

    catalogs = {ds: dict(host=c["host"], live_days=c["live_days"], n_flares=len(c["flares"]),
                         n_inverted_false_alarms=int(sum(x["n_inverted_false_alarms"] for x in c["sectors"])),
                         flare_rate_per_day=len(c["flares"]) / c["live_days"] if c["live_days"] else None,
                         ED_s_percentiles_5_50_95=(np.percentile([x["ed_s"] for x in c["flares"]], [5, 50, 95]).tolist()
                                                   if c["flares"] else None),
                         sectors=c["sectors"], flares=c["flares"]) for ds, c in cats.items()}
    return dict(catalogs=catalogs, planet_tests=res, stacked_hz=stacked,
                settings=dict(n_random_periods=N_RANDOM_PERIODS, n_scrambles=N_SCRAMBLES,
                              max_phase_sigma=MAX_PHASE_SIGMA, min_flares=MIN_FLARES, seed=SEED))


if __name__ == "__main__":
    out = run()
    (C.RESULTS / "lane5_exp1_raw.json").write_text(json.dumps(C.jsonable(out), indent=1))
    for r in out["planet_tests"]:
        t = r.get("tests", {})
        b = t.get("beta_lnED_vs_Phi", {})
        print(r["dataset"], r["planet"], r["status"], r["n_flares"],
              "beta=%.3f p=%.3f" % (b.get("observed", np.nan), b.get("p_random_period", np.nan)) if b else "",
              "A_F_UL=%.3g" % r["upper_limits"]["fluorescent_albedo_A_F_UL95"] if "upper_limits" in r else "")
    print(json.dumps(C.jsonable(out["stacked_hz"]), indent=1))
