#!/usr/bin/env python
"""Wave-2 W2-5 adversarial red-team vetting of board candidates #13 (GJ 357 b), #14 (K2-18 b 9.9 um)
and #15 (TOI-771 b).

Sub-commands (each writes its own section of results/wave2_redteam_vetting.json):
  k218b    free per-instrument offset + MIRI slope/curvature marginalisation of the 9.9 um bump,
           wavelength / instrument / reduction jackknifes, pipeline-covariance and look-elsewhere tests
  mast     live MAST check of jw02372-o006 and the full K2-18 JWST visit list
  gj357b   independent eclipse fit of the public MAST stage-3 photometry (jw03730-o027) + own aperture
           photometry from calints, then Tb with blackbody vs BT-Settl (PHOENIX) stellar 15 um flux, and
           R = Tb / Tb_max Monte Carlo over all NEA parameter sets
  toi771b  independent refit of the 4 Rocky Worlds DDT MIRI F1500W light curves (HLSP lc.h5)
  figure   figures/wave2_k218b_9p9_audit.png
  all      everything
"""
import os, sys, json, math, glob, re, time, warnings
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy import stats

warnings.filterwarnings('ignore')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
RES = os.path.join(ROOT, 'results', 'wave2_redteam_vetting.json')
W2 = os.path.join(ROOT, 'data', 'wave2_redteam')
RNG = np.random.default_rng(20261209)

H, C, KB = 6.62607015e-34, 2.99792458e8, 1.380649e-23


def save(section, obj):
    d = json.load(open(RES)) if os.path.exists(RES) else {}
    d[section] = obj
    d['_updated'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    json.dump(d, open(RES, 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))


def r3(x, n=3):
    return None if x is None or not np.isfinite(x) else round(float(x), n)


# =================================================================================================
# 1. K2-18 b 9.9 um audit
# =================================================================================================
BUMP_C, BUMP_R = 9.92, 10.0          # lane-3 matched-filter definition (centre 9.92 um, FWHM = c/R)


def gauss(wl, c=BUMP_C, R=BUMP_R):
    return np.exp(-0.5 * ((wl - c) / (c / R / 2.355)) ** 2)


class Ext:
    """lane-3 abiotic baseline (free per-segment offsets) + MIRI polynomial (deg) + optional 9.9 um bump."""

    def __init__(self, base, miri, deg=0, bump=True, center=BUMP_C):
        self.b, self.sp, self.miri, self.deg, self.bump = base, base.sp, miri, deg, bump
        names, lo, hi = list(base.names), list(base.lo), list(base.hi)
        self.x = self.sp.wl - 8.5
        for d in range(1, deg + 1):
            names.append(f'miri_c{d}'); lo.append(-3000.0 / 2 ** (d - 1)); hi.append(3000.0 / 2 ** (d - 1))
        if bump:
            names.append('bump'); lo.append(-3000.0); hi.append(3000.0)
        self.g = gauss(self.sp.wl, center)
        self.names, self.lo, self.hi = names, np.array(lo), np.array(hi)
        self.k = len(names); self.ix = {n: i for i, n in enumerate(names)}

    def __call__(self, p):
        nb = self.b.k
        m = self.b(p[:nb]).copy(); j = nb
        for d in range(1, self.deg + 1):
            m[self.miri] += p[j] * self.x[self.miri] ** d; j += 1
        if self.bump:
            m = m + p[j] * self.g
        return m


def lsq(M, y, e, starts, mask=None):
    w = np.ones(len(y), bool) if mask is None else mask
    best = None
    for x0 in starts:
        x0 = np.clip(x0, M.lo + 1e-9, M.hi - 1e-9)
        try:
            r = least_squares(lambda p: (M(p)[w] - y[w]) / e[w], x0, bounds=(M.lo, M.hi), method='trf',
                              x_scale='jac', max_nfev=4000)
        except Exception:
            continue
        c = float(np.sum(r.fun ** 2))
        if best is None or c < best[0]:
            best = (c, r)
    return best


def param_err(r, i):
    J = r.jac
    try:
        cov = np.linalg.pinv(J.T @ J)
        return float(np.sqrt(max(cov[i, i], 0)))
    except Exception:
        return np.nan


def _starts_for(Mx, Mb, pb, rng, nrand=3):
    """Warm starts: the baseline optimum (extra params 0) + jittered copies + lane-3 style random starts."""
    out = []
    q = np.zeros(Mx.k); q[:Mb.k] = pb; out.append(q)
    for _ in range(nrand):
        q2 = q.copy(); q2[:Mb.k] += rng.normal(0, 0.3, Mb.k) * (Mb.hi - Mb.lo) * 0.05
        out.append(q2)
    return out


def fit_dataset(job):
    """Run every offset/slope/bump variant for one dataset. job = (name, segs, kind)."""
    import lane3_jwst_bvoc as L
    name, segs, kind, wl, T, pp, base_params, jack = job
    rng = np.random.default_rng(abs(hash(name)) % 2**32)
    sp = L.Spec(name, 'K2-18 b', [(s['wl'], s['depth'], s['err']) for s in segs], wl, T, pp)
    assert sp.nseg == len(segs)
    is_miri = np.array(['MIRI' in s['instrument'] or 'Mid-Infrared' in s['instrument'] for s in segs])
    miri = is_miri[sp.seg]
    Mb = L.Model(sp, L.BASE_SPECIES)
    starts = L.structured_starts(Mb, sp.y)[:6]
    if base_params:
        starts.insert(0, np.array([base_params.get(n, 0.0) for n in Mb.names]))
    bb = lsq(Mb, sp.y, sp.e, starts)
    out = dict(name=name, kind=kind, n=int(sp.n), n_miri=int(miri.sum()), nseg=int(sp.nseg),
               segments=[s['id'] for s in segs], baseline_chi2=r3(bb[0]),
               baseline_chi2_lane3_reproduced=None, variants={})
    pb = bb[1].x
    for deg in (0, 1, 2):
        M0 = Ext(Mb, miri, deg, bump=False); M1 = Ext(Mb, miri, deg, bump=True)
        f0 = lsq(M0, sp.y, sp.e, _starts_for(M0, Mb, pb, rng))
        s1 = _starts_for(M1, Mb, pb, rng)
        q = np.zeros(M1.k); q[:M0.k] = f0[1].x; s1.insert(0, q)
        for a in (-200., 200.):
            q2 = q.copy(); q2[-1] = a; s1.append(q2)
        f1 = lsq(M1, sp.y, sp.e, s1)
        # re-polish the no-bump model from the bump optimum (escape local minima)
        f0b = lsq(M0, sp.y, sp.e, [f1[1].x[:M0.k]])
        if f0b[0] < f0[0]: f0 = f0b
        dof = max(sp.n - M0.k, 1)
        infl = math.sqrt(max(1.0, f0[0] / dof))
        amp = float(f1[1].x[-1]); err = param_err(f1[1], M1.k - 1)
        dchi = max(f0[0] - f1[0], 0.0)
        z = math.copysign(math.sqrt(dchi), amp)
        miri_res = (sp.y - M0(f0[1].x))[miri]
        out['variants'][f'miri_poly_deg{deg}'] = dict(
            amp_ppm=r3(amp, 1), amp_err_ppm=r3(err, 1), dchi2=r3(dchi), z=r3(z, 2), z_inflated=r3(z / infl, 2),
            chi2_red_nobump=r3(f0[0] / dof), k=M1.k,
            miri_params={n: r3(v, 2) for n, v in zip(M0.names, f0[1].x) if n.startswith('miri') or n.startswith('off')},
            miri_wl=[r3(v, 4) for v in sp.wl[miri]], miri_resid_nobump=[r3(v, 1) for v in miri_res],
            miri_err=[r3(v, 1) for v in sp.e[miri]],
            miri_model_nobump=[r3(v, 1) for v in M0(f0[1].x)[miri]], miri_model_bump=[r3(v, 1) for v in M1(f1[1].x)[miri]],
            miri_y=[r3(v, 1) for v in sp.y[miri]])
        if deg == 1:
            pbest0, pbest1, M0d1, M1d1, infl1 = f0[1].x, f1[1].x, M0, M1, infl
    if not jack:
        return out
    # -- wavelength jackknife (deg-1 MIRI slope model): drop each MIRI bin within 9.3-10.6 um
    jk = []
    for i in np.where(miri & (sp.wl > 9.3) & (sp.wl < 10.6))[0]:
        m = np.ones(sp.n, bool); m[i] = False
        g0 = lsq(M0d1, sp.y, sp.e, [pbest0], mask=m); g1 = lsq(M1d1, sp.y, sp.e, [pbest1, np.r_[g0[1].x, 0.0]], mask=m)
        g0b = lsq(M0d1, sp.y, sp.e, [g1[1].x[:M0d1.k]], mask=m)
        if g0b[0] < g0[0]: g0 = g0b
        a = float(g1[1].x[-1]); dz = max(g0[0] - g1[0], 0)
        jk.append(dict(dropped_wl=r3(sp.wl[i], 3), amp_ppm=r3(a, 1), z=r3(math.copysign(math.sqrt(dz), a), 2)))
    out['wavelength_jackknife_deg1'] = jk
    # -- bump-centre scan (look-elsewhere) on deg-1 model: refit bump amplitude at each centre (linear in amp
    #    given the no-bump optimum -> matched filter on residuals, errors inflated)
    res0 = sp.y - M0d1(pbest0); wgt = 1 / sp.e ** 2
    scan = []
    for c in np.arange(5.6, 11.71, 0.05):
        g = gauss(sp.wl, c)
        if np.sum(g[miri] > 0.3) < 2: continue
        den = np.sum(wgt * g * g); num = np.sum(wgt * res0 * g)
        scan.append((r3(c, 3), r3(num / den, 1), r3(num / math.sqrt(den) / infl1, 2)))
    out['centre_scan_deg1'] = scan
    return out


def instrument_drop_job(job):
    """Instrument jackknife: drop one NIR segment at a time from a joint dataset; deg-1 MIRI slope model."""
    import lane3_jwst_bvoc as L
    name, segs, drop, wl, T, pp = job
    keep = [s for s in segs if s['id'] != drop]
    r = fit_dataset((name + f' [drop {drop}]', keep, 'instrument-jackknife', wl, T, pp, None, False))
    v = r['variants']['miri_poly_deg1']
    return dict(dataset=name, dropped=drop, amp_ppm=v['amp_ppm'], z=v['z'], z_inflated=v['z_inflated'])


def miri_poly_tests(sp_list):
    """Model-agnostic MIRI-only test: polynomial continuum (free offset + slope [+curv, +cubic]) + bump; exact
    linear LSQ, leave-one-bin-out jackknife and Monte-Carlo look-elsewhere over 5.6-11.7 um."""
    out = {}
    for sid, wl, y, e in sp_list:
        m = (wl > 5.0) & (wl < 12.9)
        wl, y, e = wl[m], y[m], e[m]
        x = wl - 8.5
        rec = {}
        for deg in (1, 2, 3):
            X0 = np.vstack([x ** d for d in range(deg + 1)]).T
            X1 = np.column_stack([X0, gauss(wl)])
            W = 1 / e
            b0, *_ = np.linalg.lstsq(X0 * W[:, None], y * W, rcond=None)
            b1, *_ = np.linalg.lstsq(X1 * W[:, None], y * W, rcond=None)
            c0 = np.sum(((y - X0 @ b0) * W) ** 2); c1 = np.sum(((y - X1 @ b1) * W) ** 2)
            cov = np.linalg.inv((X1 * W[:, None]).T @ (X1 * W[:, None]))
            dof = len(y) - X0.shape[1]
            infl = math.sqrt(max(1, c0 / dof))
            z = math.copysign(math.sqrt(max(c0 - c1, 0)), b1[-1])
            # leave-one-out
            jk = []
            for i in np.where((wl > 9.3) & (wl < 10.6))[0]:
                k = np.ones(len(y), bool); k[i] = False
                a0, *_ = np.linalg.lstsq((X0 * W[:, None])[k], (y * W)[k], rcond=None)
                a1, *_ = np.linalg.lstsq((X1 * W[:, None])[k], (y * W)[k], rcond=None)
                d0 = np.sum((((y - X0 @ a0) * W)[k]) ** 2); d1 = np.sum((((y - X1 @ a1) * W)[k]) ** 2)
                jk.append(dict(dropped_wl=r3(wl[i], 3), amp_ppm=r3(a1[-1], 1), z=r3(math.copysign(math.sqrt(max(d0 - d1, 0)), a1[-1]), 2)))
            rec[f'poly_deg{deg}'] = dict(amp_ppm=r3(b1[-1], 1), amp_err_ppm=r3(math.sqrt(cov[-1, -1]), 1), z=r3(z, 2),
                                         z_inflated=r3(z / infl, 2), chi2_red_nobump=r3(c0 / dof), jackknife=jk)
        # look-elsewhere on deg-2 continuum: best positive bump over 5.6-11.7 um (R=10) in data vs 20k
        # noise realisations (whitened, errors as quoted, inflated to chi2_red=1)
        X0 = np.vstack([x ** d for d in range(3)]).T; W = 1 / e
        cents = np.arange(5.6, 11.71, 0.05)
        G = np.array([gauss(wl, c) for c in cents])
        P0 = X0 * W[:, None]; Q, _ = np.linalg.qr(P0)

        def zmax(yv):
            r = yv * W; r = r - Q @ (Q.T @ r)                      # whitened residual after continuum
            Gw = G * W[None, :]; Gw = Gw - (Gw @ Q) @ Q.T           # project continuum out of templates
            zz = (Gw @ r) / np.sqrt(np.sum(Gw ** 2, 1))
            return zz
        zd = zmax(y)
        i99 = int(np.argmin(abs(cents - BUMP_C)))
        sims = RNG.standard_normal((20000, len(y))) * e[None, :]
        zs = np.array([zmax(s).max() for s in sims])
        rec['look_elsewhere_deg2'] = dict(z_local_at_9p92=r3(zd[i99], 2), z_max=r3(zd.max(), 2),
                                          c_at_max=r3(cents[int(np.argmax(zd))], 2),
                                          p_global_9p92=r3(float(np.mean(zs >= zd[i99])), 4),
                                          z_global_9p92=r3(float(stats.norm.isf(max(np.mean(zs >= zd[i99]), 1e-6))), 2))
        out[sid] = rec
    return out


def k218b():
    import lane3_jwst_bvoc as L
    from joblib import Parallel, delayed
    wl, T = L.load_templates(); pp = L.planet_params(); specs = L.gather_spectra()
    ds = L.build_datasets(specs, wl, T, pp)
    k2 = [d for d in ds if d[2] == 'K2-18 b' and any('MIRI' in s['instrument'] or 'Mid-Infrared' in s['instrument'] for s in d[3])]
    raw = json.load(open(os.path.join(ROOT, 'data', 'lane3_jwst_bvoc', 'analysis_raw.json')))
    bp = {r['name']: r['baseline']['params'] for r in raw if r['planet'] == 'K2-18 b'}
    # unique MIRI reductions (hash the MIRI arrays)
    miri_specs = [s for s in specs if s['planet'] == 'K2-18 b' and ('MIRI' in s['instrument'] or 'Mid-Infrared' in s['instrument'])]
    uniq = {}
    for s in miri_specs:
        key = hash(np.round(s['depth'], 3).tobytes())
        uniq.setdefault(key, []).append(s['id'])
    ds_map = []
    for kind, name, planet, segs in k2:
        mid = [s['id'] for s in segs if 'MIRI' in s['instrument'] or 'Mid-Infrared' in s['instrument']][0]
        key = [k for k, v in uniq.items() if mid in v][0]
        ds_map.append(dict(dataset=name, kind=kind, miri_segment=mid, unique_miri_group=uniq[key][0],
                           nir_segments=[s['id'] for s in segs if s['id'] != mid]))
    print(f'{len(k2)} MIRI-containing K2-18 b datasets -> {len(uniq)} unique MIRI spectra')
    jobs = [(name, segs, kind, wl, T, pp, bp.get(name), True) for kind, name, planet, segs in k2]
    res = Parallel(n_jobs=min(24, len(jobs)), verbose=0)(delayed(fit_dataset)(j) for j in jobs)
    # instrument jackknife on the 4 joint datasets
    ijobs = []
    for kind, name, planet, segs in k2:
        if len(segs) < 3: continue
        for s in segs:
            if 'MIRI' in s['instrument'] or 'Mid-Infrared' in s['instrument']: continue
            ijobs.append((name, segs, s['id'], wl, T, pp))
    ijk = Parallel(n_jobs=min(24, len(ijobs)), verbose=0)(delayed(instrument_drop_job)(j) for j in ijobs)
    # MIRI-pipeline swap: Luque exoTEDRF NIR (NIRISS+NRS1+NRS2) joined to each unique MIRI reduction
    nir = [s for s in specs if s['id'] in ('ZEN:15685551:L25-exoTEDRF:NIRISS_SOSS', 'ZEN:15685551:L25-exoTEDRF:NIRSpec_G395H_NRS1',
                                            'ZEN:15685551:L25-exoTEDRF:NIRSpec_G395H_NRS2')]
    uniq_first = [next(s for s in miri_specs if s['id'] == v[0]) for v in uniq.values()]
    sjobs = [(f'SWAP L25-exoTEDRF NIR + {m["id"]}', nir + [m], 'miri-swap', wl, T, pp, None, False) for m in uniq_first]
    swap = Parallel(n_jobs=len(sjobs), verbose=0)(delayed(fit_dataset)(j) for j in sjobs)
    # model-agnostic MIRI-only polynomial tests on unique reductions
    poly = miri_poly_tests([(s['id'], s['wl'], s['depth'], s['err']) for s in uniq_first])
    # pipeline covariance: correlation of MIRI residuals (deg-2 polynomial continuum, no bump) on a common grid
    grid = np.arange(6.0, 11.6, 0.25)
    resid = {}
    for s in uniq_first:
        m = (s['wl'] > 5.0)
        x = s['wl'][m] - 8.5; X = np.vstack([x ** d for d in range(3)]).T; W = 1 / s['err'][m]
        b, *_ = np.linalg.lstsq(X * W[:, None], s['depth'][m] * W, rcond=None)
        rr = (s['depth'][m] - X @ b) / s['err'][m]
        resid[s['id']] = np.interp(grid, s['wl'][m], rr)
    ids = list(resid)
    corr = np.corrcoef(np.array([resid[i] for i in ids]))
    off = corr[np.triu_indices(len(ids), 1)]
    # combine: 5 reductions of ONE transit -> fully-correlated combination + inter-pipeline systematic
    amps = np.array([poly[i]['poly_deg2']['amp_ppm'] for i in ids]); errs = np.array([poly[i]['poly_deg2']['amp_err_ppm'] for i in ids])
    a_med = float(np.median(amps)); e_stat = float(np.median(errs)); e_sys = float(np.std(amps, ddof=1))
    comb = dict(method='median amplitude; stat error NOT divided by sqrt(N) because all reductions share one MIRI transit; '
                       'inter-pipeline scatter added in quadrature',
                amp_ppm=r3(a_med, 1), stat_err_ppm=r3(e_stat, 1), pipeline_sys_ppm=r3(e_sys, 1),
                z=r3(a_med / math.hypot(e_stat, e_sys), 2),
                naive_independent_z=r3(float(np.sum(amps / errs ** 2) / math.sqrt(np.sum(1 / errs ** 2))), 2))
    out = dict(datasets=ds_map, unique_miri_groups=list(uniq.values()),
               n_datasets=len(k2), n_unique_miri=len(uniq),
               fits=res, instrument_jackknife=ijk, miri_swap=swap, miri_only_poly=poly,
               pipeline_residual_corr=dict(ids=ids, grid_um=[6.0, 11.5, 0.25], corr=np.round(corr, 3).tolist(),
                                           mean_offdiag=r3(float(off.mean())), min_offdiag=r3(float(off.min()))),
               combined_unique_miri=comb)
    save('k218b', out)
    # console summary
    for r in res:
        v = r['variants']
        print(f"{r['name'][:70]:70s} " + '  '.join(f"d{d}: {v[f'miri_poly_deg{d}']['amp_ppm']:6.0f}±{v[f'miri_poly_deg{d}']['amp_err_ppm']:4.0f} z={v[f'miri_poly_deg{d}']['z']:5.2f}/{v[f'miri_poly_deg{d}']['z_inflated']:5.2f}" for d in (0, 1, 2)))
    for r in swap:
        v = r['variants']['miri_poly_deg1']; print('SWAP', r['name'][-45:], v['amp_ppm'], v['z'], v['z_inflated'])
    for r in ijk: print('IJK', r['dataset'][:40], r['dropped'][-30:], r['amp_ppm'], r['z'], r['z_inflated'])
    for k, v in poly.items(): print('POLY', k[:45], {d: (v[d]['amp_ppm'], v[d]['z'], v[d]['z_inflated']) for d in ('poly_deg1', 'poly_deg2', 'poly_deg3')}, v['look_elsewhere_deg2'])
    print('corr', out['pipeline_residual_corr']['mean_offdiag'], 'combined', comb)


# =================================================================================================
# 2. MAST live check
# =================================================================================================
def mast():
    from astroquery.mast import Observations
    import astropy.time as at
    t = Observations.query_region('172.56014 7.58783', radius='0.02 deg')
    t = t[(t['obs_collection'] == 'JWST') & (t['calib_level'] >= 3)]
    rows = []
    for r in sorted(t, key=lambda r: r['obs_id']):
        rows.append(dict(obs_id=str(r['obs_id']), proposal=str(r['proposal_id']), instrument=str(r['instrument_name']),
                         filters=str(r['filters']), t_min_utc=at.Time(r['t_min'], format='mjd').iso,
                         t_obs_release_utc=at.Time(r['t_obs_release'], format='mjd').isot,
                         data_rights=str(r['dataRights'])))
    o6 = [r for r in rows if r['obs_id'].startswith('jw02372-o006')]
    out = dict(queried_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), jw02372_o006=o6, k218_jwst_level3=rows,
               note='o006 is NIRSpec G395H (F290LP, ~2.9-5.2 um): it cannot measure 9.9 um directly; it only adds one more '
                    'NIR epoch that constrains the NIR side of a NIR-MIRI offset. Only two MIRI LRS observations exist '
                    '(GO 2722 o002/o004, 2024-04-25/26).')
    save('mast', out)
    print(json.dumps(o6, indent=1))


# =================================================================================================
# Shared eclipse / thermal machinery (GJ 357 b, TOI-771 b)
# =================================================================================================
def svo_filter():
    import xml.etree.ElementTree as ET
    txt = open(os.path.join(W2, 'svo', 'JWST_MIRI.F1500W.xml')).read()
    rows = re.findall(r'<TR>\s*<TD>([^<]+)</TD>\s*<TD>([^<]+)</TD>\s*</TR>', txt)
    a = np.array([[float(x), float(y)] for x, y in rows])
    return a[:, 0] / 1e4, a[:, 1]            # Angstrom -> um, transmission


FW, FT = None, None
SM = {}


def _init_thermal():
    global FW, FT
    if FW is None:
        FW, FT = svo_filter()
        for f in sorted(glob.glob(os.path.join(ROOT, 'data', 'lane4_albedo_rededge', 'stellar_models', '*.npz'))):
            z = np.load(f); SM[int(z['teff'])] = (z['wl_um'], z['flux_erg_cm2_s_um'])


def planck_um(wl_um, T):
    l = wl_um * 1e-6
    return 2 * H * C ** 2 / l ** 5 / np.expm1(np.clip(H * C / (l * KB * T), 1e-9, 700))   # W m^-2 m^-1 sr^-1


def band(f_wl):
    """photon-weighted F1500W band average of a function of wavelength (um)."""
    _init_thermal()
    w = FW; t = FT
    return np.trapezoid(f_wl(w) * t * w, w) / np.trapezoid(t * w, w)


def star_band_surface_flux(teff, model):
    """F1500W band-averaged stellar surface flux in W m^-2 m^-1 (pi*B for a blackbody; BT-Settl CIFIST otherwise)."""
    _init_thermal()
    if model == 'blackbody':
        return band(lambda w: math.pi * planck_um(w, teff))
    Ts = np.array(sorted(SM))
    def fl(t):
        wl, f = SM[t]
        return band(lambda w: np.interp(w, wl, f)) * 1e3   # erg/cm2/s/um -> W/m2/m
    # erg cm^-2 s^-1 um^-1 = 1e-7 J / 1e-4 m^2 / 1e-6 m = 1e3 W m^-2 m^-1  (net factor 1e3)
    i = np.searchsorted(Ts, teff)
    i = min(max(i, 1), len(Ts) - 1)
    t0, t1 = Ts[i - 1], Ts[i]; w = (teff - t0) / (t1 - t0)
    return math.exp((1 - w) * math.log(fl(t0)) + w * math.log(fl(t1)))


def star_brightness_temp(teff, model):
    """F1500W brightness temperature of the stellar surface flux."""
    F = star_band_surface_flux(teff, model)
    lo, hi = 300.0, 10000.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        (lo, hi) = (mid, hi) if band(lambda w: math.pi * planck_um(w, mid)) < F else (lo, mid)
    return 0.5 * (lo + hi)


_BTAB = {}


def _btab():
    if not _BTAB:
        Tg = np.linspace(50, 4000, 800)
        _BTAB['T'] = Tg; _BTAB['B'] = np.array([band(lambda w: planck_um(w, t)) for t in Tg])
    return _BTAB['T'], _BTAB['B']


def bandB(T):
    Tg, Bg = _btab(); return np.interp(T, Tg, Bg)


def invB(Bv):
    Tg, Bg = _btab(); return np.interp(Bv, Bg, Tg, left=np.nan, right=np.nan)


def bare_rock_band(T0):
    """Disk-integrated (full phase) F1500W intensity of a zero-albedo, zero-redistribution airless planet with
    substellar temperature T0: T(mu) = T0 mu^(1/4); returns (band intensity, in-band brightness temp)."""
    mu = np.linspace(1e-4, 1, 400)
    I = np.trapezoid(bandB(T0 * mu ** 0.25) * 2 * mu, mu)
    return I, float(invB(I))


def tb_from_depth(depth_ppm, rprs, Fstar_band):
    """depth = rprs^2 * pi*B_band(Tp) / F*_band."""
    Bp = depth_ppm * 1e-6 / rprs ** 2 * Fstar_band / math.pi
    return invB(Bp)


def occult_frac(z, p):
    """Fraction of the planet disk (radius p, stellar units) hidden behind the star at separation z."""
    z = np.atleast_1d(np.abs(z)).astype(float)
    f = np.zeros_like(z)
    full = z <= 1 - p
    f[full] = 1.0
    part = (z > 1 - p) & (z < 1 + p)
    zz = z[part]
    k0 = np.arccos(np.clip((p ** 2 + zz ** 2 - 1) / (2 * p * zz), -1, 1))
    k1 = np.arccos(np.clip((1 - p ** 2 + zz ** 2) / (2 * zz), -1, 1))
    area = p ** 2 * k0 + k1 - 0.5 * np.sqrt(np.clip(4 * zz ** 2 - (1 + zz ** 2 - p ** 2) ** 2, 0, None))
    f[part] = area / (math.pi * p ** 2)
    return f


def eclipse_shape(t, tsec, per, ars, inc_deg, p):
    ph = 2 * math.pi * (t - tsec) / per
    z = ars * np.sqrt(np.sin(ph) ** 2 + (math.cos(math.radians(inc_deg)) * np.cos(ph)) ** 2)
    return 1 - occult_frac(z, p)     # 1 out of eclipse, 0 at totality (planet-flux visible fraction)


def fit_eclipse_lc(t, f, e, geom, sysmodel='lin', cx=None, cy=None, tsec0=None, tsec_free=True, tsec_sig=None,
                   trim_min=0.0, clip=5.0, mask=None):
    """Normalised flux model: (1 + D*(vis-1)) * S(t) ; D = eclipse depth (ppm), vis = visible planet fraction.
    sysmodel: 'lin' (c0 + c1 t), 'quad', 'exp' (c0+c1 t + a exp(-dt/tau)), 'exp_cen' (+ centroid x,y terms)."""
    per, ars, inc, p = geom
    t0 = t[0]
    m = np.isfinite(f) & np.isfinite(e) & ((t - t0) * 1440 >= trim_min)
    if cx is not None: m &= np.isfinite(cx) & np.isfinite(cy)
    if mask is not None: m &= mask
    tt, ff, ee = t[m], f[m] / np.nanmedian(f[m]), e[m] / np.nanmedian(f[m])
    xx = None if cx is None else (cx[m] - np.nanmedian(cx[m])); yy = None if cy is None else (cy[m] - np.nanmedian(cy[m]))
    dt = tt - tt[0]
    names = ['depth', 'c0', 'c1']; p0 = [300.0, 1.0, 0.0]; lo = [-3000, 0.9, -0.1]; hi = [5000, 1.1, 0.1]
    if sysmodel in ('quad',):
        names += ['c2']; p0 += [0.0]; lo += [-1]; hi += [1]
    if sysmodel.startswith('exp'):
        names += ['ramp_a', 'ramp_tau']; p0 += [-1e-3, 0.02]; lo += [-0.05, 0.001]; hi += [0.05, 0.1]
    if sysmodel.endswith('cen'):
        names += ['cx', 'cy']; p0 += [0.0, 0.0]; lo += [-0.2, -0.2]; hi += [0.2, 0.2]
    if tsec_free:
        names += ['tsec']; p0 += [tsec0]; lo += [tsec0 - 0.04]; hi += [tsec0 + 0.04]
    ix = {n: i for i, n in enumerate(names)}

    def model(q):
        ts = q[ix['tsec']] if tsec_free else tsec0
        vis = eclipse_shape(tt, ts, per, ars, inc, p)
        astro = 1 + q[0] * 1e-6 * (vis - 1)
        s = q[1] + q[2] * dt
        if 'c2' in ix: s = s + q[ix['c2']] * dt ** 2
        if 'ramp_a' in ix: s = s + q[ix['ramp_a']] * np.exp(-dt / q[ix['ramp_tau']])
        if 'cx' in ix: s = s + q[ix['cx']] * xx + q[ix['cy']] * yy
        return astro * s

    def resid(q):
        r = (ff - model(q)) / ee
        if tsec_free and tsec_sig:
            r = np.r_[r, (q[ix['tsec']] - tsec0) / tsec_sig]
        return r

    keep = np.ones(len(tt), bool)
    for it in range(3):
        sel = keep

        def rr(q):
            r = resid(q); return np.r_[r[:len(tt)][sel], r[len(tt):]]
        best = None
        for d0 in (100.0, 400.0, 800.0):
            q0 = np.array(p0, float); q0[0] = d0
            r = least_squares(rr, np.clip(q0, np.array(lo) + 1e-12, np.array(hi) - 1e-12), bounds=(lo, hi), x_scale='jac', max_nfev=5000)
            if best is None or r.cost < best.cost: best = r
        res = (ff - model(best.x)) / ee
        if clip is None: break
        sd = 1.4826 * np.median(np.abs(res[keep] - np.median(res[keep])))
        newkeep = np.abs(res) < clip * sd
        if np.array_equal(newkeep, keep): break
        keep = newkeep
    q = best.x
    n = int(keep.sum()); k = len(q)
    chi2 = float(np.sum(res[keep] ** 2)); rescale = math.sqrt(max(chi2 / (n - k), 1e-9))
    J = best.jac
    cov = np.linalg.pinv(J.T @ J) * rescale ** 2
    # time-averaging (beta) red-noise factor on residuals
    rr_ = (ff - model(q))[keep]
    sig1 = np.std(rr_)
    betas = []
    for nb in (5, 10, 20, 40):
        nbin = len(rr_) // nb
        if nbin < 8: continue
        b = rr_[:nbin * nb].reshape(nbin, nb).mean(1)
        exp_ = sig1 / math.sqrt(nb) * math.sqrt(nbin / (nbin - 1))
        betas.append(np.std(b) / exp_)
    beta = max(1.0, float(np.median(betas))) if betas else 1.0
    derr = math.sqrt(cov[0, 0]) * beta
    out = dict(sysmodel=sysmodel, trim_min=trim_min, depth_ppm=r3(q[0], 1), depth_err_ppm=r3(derr, 1),
               depth_err_white_ppm=r3(math.sqrt(cov[0, 0]), 1), beta=r3(beta, 2), n_used=n, n_clipped=int((~keep).sum()),
               rms_ppm=r3(sig1 * 1e6, 0), chi2_red=r3(chi2 / (n - k), 3), BIC=r3(chi2 + k * math.log(n), 2),
               tsec=r3(q[ix['tsec']] if tsec_free else tsec0, 5),
               tsec_offset_min=r3(((q[ix['tsec']] if tsec_free else tsec0) - tsec0) * 1440, 2))
    out['_arrays'] = dict(t=tt, f=ff, model=model(q), keep=keep,
                          sys=model(q) / (1 + q[0] * 1e-6 * (eclipse_shape(tt, q[ix['tsec']] if tsec_free else tsec0, per, ars, inc, p) - 1)))
    return out


def strip(d):
    return {k: v for k, v in d.items() if not k.startswith('_')}


def thermal_mc(depth, derr, param_sets, n=20000, label=''):
    """Monte-Carlo Tb, Tb_max (bare rock, in-band), R = Tb/Tb_max and depth / bare-rock-depth for each
    stellar-flux model x NEA parameter set."""
    out = []
    for ps in param_sets:
        teff = RNG.normal(ps['teff'], ps['teff_err'], n)
        rprs = RNG.normal(ps['rprs'], ps['rprs_err'], n)
        ars = RNG.normal(ps['ars'], ps['ars_err'], n)
        d = RNG.normal(depth, derr, n)
        for model in ('blackbody', 'BT-Settl'):
            tg = np.linspace(teff.min() - 1, teff.max() + 1, 25)
            Fg = np.array([star_band_surface_flux(t, model) for t in tg])
            Fs = np.interp(teff, tg, Fg)
            T0 = teff / np.sqrt(ars)
            T0g = np.linspace(T0.min() * 0.99, T0.max() * 1.01, 40)
            Ig = np.array([bare_rock_band(t)[0] for t in T0g])
            Imax = np.interp(T0, T0g, Ig)
            Tbmax = invB(Imax)
            dmax = rprs ** 2 * math.pi * Imax / Fs * 1e6
            Tb = invB(np.clip(d, 1e-3, None) * 1e-6 / rprs ** 2 * Fs / math.pi)
            Tb = np.where(d > 0, Tb, np.nan)
            R = Tb / Tbmax
            ratio = d / dmax
            q = lambda a: [r3(np.nanpercentile(a, 16), 3), r3(np.nanpercentile(a, 50), 3), r3(np.nanpercentile(a, 84), 3)]
            Tstar_b = star_brightness_temp(ps['teff'], model)
            Tmax_bol = ps['teff'] / math.sqrt(ps['ars']) * (2 / 3) ** 0.25
            rec = dict(param_set=ps['ref'], star_model=model, teff=ps['teff'], rprs=ps['rprs'], ars=ps['ars'],
                       Tstar_15um_brightness_K=r3(Tstar_b, 0), Tstar_b_over_Teff=r3(Tstar_b / ps['teff'], 3),
                       Tmax_bolometric_K=r3(Tmax_bol, 1), Tb_max_inband_K=q(Tbmax), Tb_K=q(Tb), R=q(R),
                       P_R_gt_1=r3(float(np.nanmean(R > 1)), 4),
                       z_R_above_1=r3(float((np.nanmedian(R) - 1) / (0.5 * (np.nanpercentile(R, 84) - np.nanpercentile(R, 16)))), 2),
                       bare_rock_depth_ppm=q(dmax), depth_over_bare_rock=q(ratio))
            out.append(rec)
            print(f"{label:9s} {ps['ref'][:24]:24s} {model:9s} T*b={Tstar_b:6.0f} Tb={rec['Tb_K'][1]:6.0f} Tbmax={rec['Tb_max_inband_K'][1]:6.0f} "
                  f"R={rec['R'][1]:.3f} (+{rec['R'][2]-rec['R'][1]:.3f}/-{rec['R'][1]-rec['R'][0]:.3f}) z(R>1)={rec['z_R_above_1']} "
                  f"dmax={rec['bare_rock_depth_ppm'][1]:.0f} ratio={rec['depth_over_bare_rock'][1]:.2f}")
    return out


def nea_sets(fname, defaults):
    d = pd.read_csv(os.path.join(W2, 'nea', fname))
    d['ref'] = d.pl_refname.str.extract(r'>([^<]+)<')
    sets = []
    for _, r in d.iterrows():
        if not (np.isfinite(r.pl_ratror) and np.isfinite(r.pl_ratdor)): continue
        teff = r.st_teff if np.isfinite(r.st_teff) else defaults['teff']
        sets.append(dict(ref=r.ref + (' (default)' if r.default_flag == 1 else ''), teff=float(teff),
                         teff_err=float(r.st_tefferr1) if np.isfinite(r.st_tefferr1) else defaults['teff_err'],
                         rprs=float(r.pl_ratror), rprs_err=float(np.nanmax([abs(r.pl_ratrorerr1), abs(r.pl_ratrorerr2)])) if np.isfinite(r.pl_ratrorerr1) else 0.001,
                         ars=float(r.pl_ratdor), ars_err=float(np.nanmax([abs(r.pl_ratdorerr1), abs(r.pl_ratdorerr2)])),
                         inc=float(r.pl_orbincl) if np.isfinite(r.pl_orbincl) else 89.0))
    return sets


# =================================================================================================
# 3. GJ 357 b
# =================================================================================================
def aperture_photometry(files, radii=(3.0, 4.0, 5.0, 5.7, 7.0), ann=(9.0, 12.0)):
    from astropy.io import fits
    T, FL, CX, CY = [], {r: [] for r in radii}, [], []
    for f in files:
        with fits.open(f, memmap=False) as h:
            sci = h['SCI'].data.astype(np.float32)
            dq = h['DQ'].data
            it = h['INT_TIMES'].data
            T.append(np.asarray(it['int_mid_BJD_TDB'], float) + (2400000.5 if it['int_mid_BJD_TDB'][0] < 2.4e6 else 0.0))
            sci = np.where((dq & 1) == 0, sci, np.nan)
            ny, nx = sci.shape[1:]
            med = np.nanmedian(sci[::50], 0)
            yy0, xx0 = np.unravel_index(np.nanargmax(np.nan_to_num(med, nan=-1e9)), med.shape)
            # flux-weighted centroid in a 7x7 box per integration
            ys, xs = np.mgrid[0:ny, 0:nx]
            box = (abs(ys - yy0) <= 3) & (abs(xs - xx0) <= 3)
            bk = np.nanmedian(np.where(((ys - yy0) ** 2 + (xs - xx0) ** 2 > ann[0] ** 2) & ((ys - yy0) ** 2 + (xs - xx0) ** 2 < ann[1] ** 2), sci, np.nan).reshape(len(sci), -1), 1)
            s = np.nan_to_num(sci - bk[:, None, None]) * box
            cx = (s * xs).sum((1, 2)) / s.sum((1, 2)); cy = (s * ys).sum((1, 2)) / s.sum((1, 2))
            CX.append(cx); CY.append(cy)
            xc, yc = float(np.median(cx)), float(np.median(cy))
            # sub-pixel (5x5 oversampled) aperture masks at the median centroid
            os_ = 5
            sub = (np.arange(os_) + 0.5) / os_ - 0.5
            Y = (ys[..., None, None] + sub[None, None, :, None]); X = (xs[..., None, None] + sub[None, None, None, :])
            rr = np.sqrt((X - xc) ** 2 + (Y - yc) ** 2)
            ra = np.sqrt((xs - xc) ** 2 + (ys - yc) ** 2)
            annm = (ra > ann[0]) & (ra < ann[1])
            bkg = np.nanmedian(sci[:, annm], 1)
            for r in radii:
                w = (rr < r).mean((2, 3))
                FL[r].append(np.nansum((sci - bkg[:, None, None]) * w[None], (1, 2)))
    t = np.concatenate(T)
    return t, {r: np.concatenate(v) for r, v in FL.items()}, np.concatenate(CX), np.concatenate(CY)


def gj357b():
    from astropy.table import Table
    _init_thermal()
    sets = nea_sets('GJ_357_b.csv', dict(teff=3505.0, teff_err=51.0))
    # geometry: Oddo+2023 (NEA default) period, Adams Redai+2025 precise Tc
    # NOTE: the NEA Adams Redai+2025 Tc (2460282.3413) is inconsistent with every other ephemeris (0.13 P off); use
    # the NEA-default Oddo+2023 ephemeris (Luque+2019 and Kokori+2023 agree to < 15 min at this epoch).
    P = 3.9306; Tc = 2459272.6757
    ph = Table.read(os.path.join(W2, 'gj357b_mast', 'jw03730-o027_t002_miri_f1500w-sub64_phot.ecsv'), format='ascii.ecsv')
    t = np.asarray(ph['BJD_TDB'], float); t = t + 2400000.5 if t[0] < 2.4e6 else t   # column is BMJD_TDB
    f = np.asarray(ph['net_aperture_sum'].value, float)
    e = np.asarray(ph['net_aperture_sum_err'].value, float)
    cx = np.asarray(ph['centroid_x'], float); cy = np.asarray(ph['centroid_y'], float)
    nep = round((np.median(t) - Tc - P / 2) / P)
    tsec0 = Tc + P / 2 + nep * P
    print(f'GJ 357 b: {len(t)} ints, {t[0]:.4f}-{t[-1]:.4f}, predicted eclipse {tsec0:.5f} (epoch {nep}+0.5)')
    # bin to ~30 s for speed (8125 x 1.96 s)
    def binlc(t, f, e, cx, cy, nb=15):
        m = np.isfinite(f) & np.isfinite(t)
        t, f, e, cx, cy = t[m], f[m], e[m], cx[m], cy[m]
        k = len(t) // nb
        sl = lambda a: a[:k * nb].reshape(k, nb)
        F = sl(f); med = np.median(F, 1, keepdims=True); mad = 1.4826 * np.median(np.abs(F - med), 1, keepdims=True)
        F = np.where(np.abs(F - med) < 5 * mad, F, np.nan)            # clip cosmic-ray hits, then MEAN (median is 25% noisier)
        return sl(t).mean(1), np.nanmean(F, 1), np.sqrt((sl(e) ** 2).sum(1)) / nb, sl(cx).mean(1), sl(cy).mean(1)
    tb, fb, eb, cxb, cyb = binlc(t, f, e, cx, cy)
    results = {}
    geoms = {s['ref']: (P, s['ars'], s['inc'], s['rprs']) for s in sets}
    g0 = geoms[[k for k in geoms if 'default' in k][0]]
    pipe = []
    for sysm in ('lin', 'quad', 'exp', 'exp_cen'):
        for trim in (0.0, 15.0, 30.0, 45.0):
            for tfree in (False, True):
                r = fit_eclipse_lc(tb, fb, eb, g0, sysm, cxb, cyb, tsec0=tsec0, tsec_free=tfree, tsec_sig=None, trim_min=trim)
                rec = strip(r); rec['tsec_free'] = tfree
                pipe.append(rec)
                if sysm == 'exp' and trim == 0.0 and not tfree: arrays_ref = r['_arrays']
    results['mast_stage3_phot_fits'] = pipe
    # own photometry from calints
    files = sorted(glob.glob(os.path.join(W2, 'gj357b_mast', '*calints.fits')))
    tt, FL, CX, CY = aperture_photometry(files)
    own = []
    for rad, fl in FL.items():
        ee = np.full_like(fl, np.nanstd(np.diff(fl)) / math.sqrt(2))
        tb2, fb2, eb2, cx2, cy2 = binlc(tt, fl, ee, CX, CY)
        for sysm in ('lin', 'exp', 'exp_cen'):
            for trim in (0.0, 30.0):
                for tfree in (False, True):
                    r = fit_eclipse_lc(tb2, fb2, eb2, g0, sysm, cx2, cy2, tsec0=tsec0, tsec_free=tfree, trim_min=trim)
                    rec = strip(r); rec['aperture_px'] = rad; rec['tsec_free'] = tfree; own.append(rec)
    results['own_aperture_photometry_fits'] = own
    # geometry sensitivity (depth depends weakly on a/Rs, inc, Rp/Rs through eclipse shape)
    gs = []
    for ref, g in geoms.items():
        r = fit_eclipse_lc(tb, fb, eb, g, 'exp', cxb, cyb, tsec0=tsec0, tsec_free=False)
        gs.append(dict(geometry=ref, depth_ppm=r['depth_ppm'], depth_err_ppm=r['depth_err_ppm']))
    results['geometry_sensitivity'] = gs
    # adopted depth: eclipse time FREE (literature ephemerides disagree by up to ~80 min at this epoch), first
    # 30 min trimmed (MIRI ramp), BIC-weighted average over systematics models of the MAST stage-3 photometry.
    def bma(fs):
        b = np.array([x['BIC'] for x in fs]); w = np.exp(-0.5 * (b - b.min())); w /= w.sum()
        dd = np.array([x['depth_ppm'] for x in fs]); ee = np.array([x['depth_err_ppm'] for x in fs])
        mu = float(np.sum(w * dd)); return mu, math.sqrt(float(np.sum(w * (ee ** 2 + (dd - mu) ** 2)))), w
    by_trim = {}
    for trim in (0.0, 15.0, 30.0, 45.0):
        fs = [x for x in pipe if x['tsec_free'] and x['trim_min'] == trim]
        mu, sd, w = bma(fs)
        by_trim[str(trim)] = dict(depth_ppm=r3(mu, 1), err_ppm=r3(sd, 1), weights={x['sysmodel']: r3(float(wi), 3) for x, wi in zip(fs, w)},
                                  tsec_offsets_min=[x['tsec_offset_min'] for x in fs])
    adopted, aerr = by_trim['30.0']['depth_ppm'], by_trim['30.0']['err_ppm']
    own_free = [x for x in own if x['tsec_free']]
    own_d = np.array([x['depth_ppm'] for x in own_free])
    all_d = np.array([x['depth_ppm'] for x in pipe])
    # white-noise floor for a perfectly known systematics model and eclipse time
    rms30 = float(np.median([x['rms_ppm'] for x in pipe if x['trim_min'] == 30.0]))
    t14_h = 1.29; span_h = (tb[-1] - tb[0]) * 24 - 0.5; nin = t14_h * 3600 / 29.4; nout = (span_h - t14_h) * 3600 / 29.4
    floor = rms30 * math.sqrt(1 / nin + 1 / nout)
    results['adopted_depth'] = dict(depth_ppm=r3(adopted, 1), err_ppm=r3(aerr, 1), method='MAST stage-3 phot, tsec free, 30-min trim, BIC-weighted over lin/quad/exp/exp_cen',
                                    bma_by_trim=by_trim, all_fixed_and_free_range_ppm=[r3(all_d.min(), 1), r3(all_d.max(), 1)],
                                    own_phot_tsec_free_range_ppm=[r3(own_d.min(), 1), r3(own_d.max(), 1)],
                                    white_noise_floor_ppm=r3(floor, 1), rms_30s_ppm=r3(rms30, 0),
                                    zgraggen2026_ppm=[200.5, 12.7])
    print('GJ 357 b adopted depth', results['adopted_depth'])
    # thermal: (a) Zgraggen depth (b) our depth, each with every NEA set x {BB, BT-Settl}
    results['thermal_zgraggen_depth'] = thermal_mc(200.5, 12.7, sets, label='Zg-depth')
    results['thermal_our_depth'] = thermal_mc(adopted, aerr, sets, label='our-depth')
    # validation: reproduce Zgraggen's Tb=923 K from 200.5 ppm
    val = []
    for s in sets:
        for model in ('blackbody', 'BT-Settl'):
            Fs = star_band_surface_flux(s['teff'], model)
            val.append(dict(param_set=s['ref'], star_model=model, Tb_K=r3(float(tb_from_depth(200.5, s['rprs'], Fs)), 1)))
    results['validation_Tb_from_200p5ppm'] = val
    # lane-4 bookkeeping check: 923 K / 653 K
    results['lane4_R_bookkeeping'] = dict(lane4_Tday_K=923, lane4_Tb_max_K=653.0, lane4_ador=22.89,
                                          zgraggen_Tmax_bolometric_K=686, ratio_to_bolometric=r3(923 / 686, 3))
    save('gj357b', results)
    np.savez(os.path.join(W2, 'gj357b_lc_ref.npz'), **{k: v for k, v in arrays_ref.items()})


# =================================================================================================
# 4. TOI-771 b
# =================================================================================================
def toi771b():
    import h5py
    _init_thermal()
    sets = nea_sets('TOI-771_b.csv', dict(teff=3201.0, teff_err=100.0))
    # Lacedelli+2025 (NEA default) geometry; e=0.055 -> secondary-eclipse timing offset unknown (omega not given)
    dflt = [s for s in sets if 'default' in s['ref']][0]
    P = 2.3260155; Tc = 2458572.4191
    rows, arrays = [], {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'data', 'lane10_frontier2026', 'rocky_worlds_ddt', 'hlsp', 'JWST', 'TOI771b', '*', '*_lc.h5'))):
        visit = f.split('/')[-2]
        cat = f.replace('_lc.h5', '_eclipse-cat.h5')
        with h5py.File(f) as h:
            t = h['time'][:]; fl = h['rawFlux'][0]; er = h['rawFluxErr'][0]; cx = h['centroid_x'][0]; cy = h['centroid_y'][0]
        with h5py.File(cat) as h:
            hd, hde, hte = float(h['eclipseDepth'][0]), float(h['eclipseDepthError'][0]), float(h['eclipseTime'][0])
        nep = round((np.median(t) - Tc - P / 2) / P); tsec0 = Tc + P / 2 + nep * P
        with h5py.File(f) as h:
            hmask = np.isfinite(h['astroModel'][0])
        recs = []
        trims = [(0.0, None, 'none'), (30.0, None, '30min'), (60.0, None, '60min'), (0.0, hmask, 'hlsp-mask')]
        for geomref, s in [(dflt['ref'], dflt)] + [(x['ref'], x) for x in sets if 'default' not in x['ref']]:
            g = (P, s['ars'], s['inc'], s['rprs'])
            for sysm in ('lin', 'quad', 'exp', 'exp_cen'):
                for trim, msk, tlab in trims:
                    for tfree in (False, True):
                        main = geomref == dflt['ref']
                        if not main and (sysm != 'exp' or tlab != 'hlsp-mask' or tfree): continue
                        for clip in (5.0, 3.0, None):
                            if clip != 5.0 and (sysm != 'exp' or tlab != 'hlsp-mask' or tfree or not main): continue
                            r = fit_eclipse_lc(t, fl, er, g, sysm, cx, cy, tsec0=tsec0, tsec_free=tfree, trim_min=trim, clip=clip, mask=msk)
                            rec = strip(r); rec.update(geometry=geomref, tsec_free=tfree, clip_sigma=clip, trim=tlab); recs.append(rec)
                            if main and sysm == 'exp' and tlab == 'hlsp-mask' and not tfree and clip == 5.0:
                                arrays[visit] = {k: v for k, v in r['_arrays'].items()}
        # flare search: residual excursions > 4 sigma lasting >= 2 consecutive points
        a = arrays[visit]; res = (a['f'] - a['model']); sd = 1.4826 * np.median(np.abs(res - np.median(res)))
        hi = res > 4 * sd; flare = bool(np.any(hi[1:] & hi[:-1]))
        rows.append(dict(visit=visit, n=int(len(t)), hours=r3((t[-1] - t[0]) * 24, 2), hlsp_depth_ppm=hd, hlsp_err_ppm=hde,
                         hlsp_eclipse_time_bjd=hte, predicted_tsec_circular=r3(tsec0, 5), flare_like_excursions=flare,
                         n_gt4sigma_points=int(hi.sum()), fits=recs))
    # per-visit adopted (exp ramp, no trim, fixed tsec, 5-sigma clip) + systematics spread
    summ = []
    for r in rows:
        base = [x for x in r['fits'] if x['geometry'] == dflt['ref'] and not x['tsec_free'] and x['clip_sigma'] == 5.0]
        bma = {}
        for tl in ('none', '30min', '60min', 'hlsp-mask'):
            fs = [x for x in base if x['trim'] == tl]
            b = np.array([x['BIC'] for x in fs]); w = np.exp(-0.5 * (b - b.min())); w /= w.sum()
            dd = np.array([x['depth_ppm'] for x in fs]); ee = np.array([x['depth_err_ppm'] for x in fs])
            mu = float(np.sum(w * dd)); var = float(np.sum(w * (ee ** 2 + (dd - mu) ** 2)))
            bma[tl] = dict(depth_ppm=r3(mu, 1), err_ppm=r3(math.sqrt(var), 1),
                           weights={x['sysmodel']: r3(float(wi), 3) for x, wi in zip(fs, w)})
        tfree = [x for x in r['fits'] if x['geometry'] == dflt['ref'] and x['sysmodel'] == 'exp' and x['trim'] == 'hlsp-mask' and x['tsec_free'] and x['clip_sigma'] == 5.0][0]
        trim_spread = float(np.std([bma[k]['depth_ppm'] for k in bma]))
        summ.append(dict(visit=r['visit'], depth_ppm=bma['hlsp-mask']['depth_ppm'], err_ppm=bma['hlsp-mask']['err_ppm'],
                         bma_by_trim=bma, sys_grid_std=r3(trim_spread, 1),
                         tsec_free_offset_min=tfree['tsec_offset_min'], tsec_free_depth_ppm=tfree['depth_ppm'],
                         hlsp_depth_ppm=r['hlsp_depth_ppm'], hlsp_err_ppm=r['hlsp_err_ppm']))
    d = np.array([s['depth_ppm'] for s in summ]); e = np.array([s['err_ppm'] for s in summ])
    sy = np.array([s['sys_grid_std'] for s in summ]); et = np.hypot(e, sy)
    w = 1 / et ** 2; mean = float(np.sum(w * d) / w.sum()); merr = float(1 / math.sqrt(w.sum()))
    chi2 = float(np.sum((d - mean) ** 2 / et ** 2))
    hd = np.array([s['hlsp_depth_ppm'] for s in summ]); he = np.array([s['hlsp_err_ppm'] for s in summ])
    hw = 1 / he ** 2; hmean = float(np.sum(hw * hd) / hw.sum()); hmerr = float(1 / math.sqrt(hw.sum()))
    jk = []
    for i in range(len(d)):
        k = np.arange(len(d)) != i
        jk.append(dict(dropped=summ[i]['visit'], mean_ppm=r3(float(np.sum(w[k] * d[k]) / w[k].sum()), 1),
                       err_ppm=r3(float(1 / math.sqrt(w[k].sum())), 1)))
    comb = dict(mean_ppm=r3(mean, 1), err_ppm=r3(merr, 1), chi2=r3(chi2, 2), dof=len(d) - 1,
                p_consistent=r3(float(stats.chi2.sf(chi2, len(d) - 1)), 3), hlsp_mean_ppm=r3(hmean, 1), hlsp_err_ppm=r3(hmerr, 1),
                hlsp_chi2=r3(float(np.sum((hd - hmean) ** 2 / he ** 2)), 2), visit_jackknife=jk)
    print('TOI-771 b per visit', json.dumps([(s['visit'], s['bma_by_trim'], s['sys_grid_std']) for s in summ], indent=0))
    print('TOI-771 b combined', comb)
    th = thermal_mc(mean, merr, sets, label='TOI-771b')
    th_h = thermal_mc(hmean, hmerr, sets, label='TOI771-HL')
    # validation on LTT 1445 A b (published 157 ppm -> Tb 528 K; params as used by lane 10)
    val = dict(published_depth_ppm=157, published_Tb_K=528,
               Tb_BT_Settl=r3(float(tb_from_depth(157, 0.045, star_band_surface_flux(3340, 'BT-Settl'))), 1),
               Tb_blackbody=r3(float(tb_from_depth(157, 0.045, star_band_surface_flux(3340, 'blackbody'))), 1))
    print('LTT 1445 A b validation', val)
    save('toi771b', dict(visits=rows, per_visit=summ, combined=comb, thermal=th, thermal_hlsp_depth=th_h, validation_ltt1445Ab=val))
    np.savez(os.path.join(W2, 'toi771b_lcs.npz'), **{f'{v}_{k}': a for v, dd in arrays.items() for k, a in dd.items()})


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd in ('k218b', 'all'): k218b()
    if cmd in ('mast', 'all'): mast()
    if cmd in ('gj357b', 'all'): gj357b()
    if cmd in ('toi771b', 'all'): toi771b()
    if cmd in ('figure', 'all'):
        from wave2_redteam_figure import make_figure
        make_figure()
