#!/usr/bin/env python
"""Lane 3 - JWST + HST exoplanet spectra mega-miner for plant BVOCs and photosynthetic
chemical disequilibrium.

Pipeline (run in order; each stage is idempotent):
  scripts/lane3_harvest_nea.py      -> NASA Exoplanet Archive `spectra` table harvest
  scripts/lane3_harvest_zenodo.py   -> independent JWST reductions on Zenodo
  scripts/lane3_opacity_psg.py      -> HITRAN-based weak-limit cross sections via NASA PSG
  scripts/lane3_jwst_bvoc.py templates   -> merge PSG + PNNL(DMS/DMDS via PICASO DB) + NIST (isoprene/terpenes)
  scripts/lane3_jwst_bvoc.py inventory   -> results/lane3_spectra_inventory.csv
  scripts/lane3_jwst_bvoc.py analyze     -> results/lane3_bvoc_candidates.json (+ per-dataset tables)

Forward model (analytic isothermal transmission, e.g. de Wit & Seager 2013; Heng & Kitzmann 2017):
  depth(l) = D0 + A * ln( 10^xc + 10^xh (l/1um)^g + 10^xcia k_cia(l) + sum_i 10^x_i sigma_i(l)/1e-22 ) [+ segment offsets]
  optional TLS proxy: depth *= 1/(1 - f (1 - r(l))),  r = B(T*+dT)/B(T*) * exp(-cw * s_H2O(l))
A = 2 H Rp / Rs^2 is the scale-height amplitude; x_i - x_j = log10 of mixing-ratio ratios.
"""
import os, sys, re, io, json, glob, math, warnings, sqlite3, time
import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy import stats

warnings.filterwarnings('ignore')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data', 'lane3_jwst_bvoc')
OPA = os.path.join(D, 'opacity')
RES = os.path.join(ROOT, 'results')
FIG = os.path.join(ROOT, 'figures')
for d in (RES, FIG): os.makedirs(d, exist_ok=True)

# ----------------------------------------------------------------------------------------------
# Spectral windows of interest (um) from the mission brief
WINDOWS = {
    'C5H8 (isoprene)': [(3.22, 3.32), (6.1, 6.3), (9.9, 10.1), (10.9, 11.15)],
    'DMS/DMDS': [(3.35, 3.48), (6.8, 7.05), (9.7, 10.3)],
    'CH3Cl/CH3Br': [(3.25, 3.35), (6.9, 7.1), (9.7, 9.9), (13.5, 13.9)],
    'O3': [(4.6, 4.8), (9.4, 9.8)],
    'N2O': [(4.45, 4.55), (7.7, 7.9), (8.5, 8.7)],
    'CH3OH/terpenes/OCS': [(3.3, 3.5), (4.8, 4.9), (9.6, 9.8)],
}
BASE_SPECIES = ['H2O', 'CO2', 'CH4', 'CO', 'SO2', 'NH3', 'H2S']
BIO_TESTS = ['C5H8', 'DMS', 'DMDS', 'CH3Cl', 'CH3Br', 'O3', 'N2O', 'CH3OH', 'OCS', 'aPinene', 'bPinene', 'Limonene']
ABIO_ALTS = ['C2H6', 'HCN', 'C2H2', 'H2CO']
TESTS = BIO_TESTS + ABIO_ALTS
WMIN, WMAX = 0.6, 12.9

# ----------------------------------------------------------------------------------------------
# Templates
def jcamp_read(path):
    hdr, xs, ys = {}, [], []
    lines = open(path, errors='ignore').read().splitlines()
    data = False
    for l in lines:
        if l.startswith('##'):
            k, _, v = l[2:].partition('=')
            hdr[k.strip().upper()] = v.strip()
            data = k.strip().upper() == 'XYDATA'
            if k.strip().upper() == 'END': break
            continue
        if data and l.strip():
            toks = re.findall(r'[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?', l)
            if len(toks) < 2: continue
            x0 = float(toks[0]); vals = [float(t) for t in toks[1:]]
            dx = float(hdr.get('DELTAX', 0) or 0)
            for i, v in enumerate(vals): xs.append(x0 + i * dx); ys.append(v)
    x = np.array(xs) * float(hdr.get('XFACTOR', 1)); y = np.array(ys) * float(hdr.get('YFACTOR', 1))
    if hdr.get('YUNITS', '').upper().startswith('TRANS'):
        y = -np.log10(np.clip(y / (100.0 if y.max() > 2 else 1.0), 1e-4, 1))
    if hdr.get('XUNITS', '').upper() in ('1/CM', 'CM-1', 'CM^-1'):
        wl = 1e4 / x
    else:
        wl = x
    o = np.argsort(wl)
    return wl[o], np.clip(y[o], 0, None), hdr


def picaso_xsec(db, mol, T=300.0, P=1.0):
    """Extract a molecular cross-section (cm2/molecule) from a PICASO sqlite opacity DB."""
    con = sqlite3.connect(db); cur = con.cursor()
    import io as _io
    def adapt(t):
        out = _io.BytesIO(t); out.seek(0); return np.load(out)
    sqlite3.register_converter('array', adapt)
    con.close(); con = sqlite3.connect(db, detect_types=sqlite3.PARSE_DECLTYPES); cur = con.cursor()
    cur.execute('SELECT wavenumber_grid FROM header'); wno = cur.fetchone()[0]
    cur.execute('SELECT ptid, pressure, temperature FROM molecular WHERE molecule=?', (mol,))
    rows = cur.fetchall()
    if not rows: return None, None
    arr = np.array([(r[0], r[1], r[2]) for r in rows])
    j = np.argmin(np.abs(np.log10(arr[:, 1] / P)) + np.abs(arr[:, 2] - T) / 100.0)
    cur.execute('SELECT opacity FROM molecular WHERE molecule=? AND ptid=?', (mol, int(arr[j, 0])))
    op = cur.fetchone()[0]
    con.close()
    # PICASO stores cm2/g? -> stored as cross-section per molecule (cm2/molecule) in resampled DBs
    return 1e4 / np.asarray(wno), np.asarray(op), dict(P=arr[j, 1], T=arr[j, 2])


def picaso_cia(db, T=300.0):
    def adapt(t): return np.load(io.BytesIO(t))
    sqlite3.register_converter('array', adapt)
    con = sqlite3.connect(db, detect_types=sqlite3.PARSE_DECLTYPES); cur = con.cursor()
    cur.execute('SELECT wavenumber_grid FROM header'); wno = cur.fetchone()[0]
    cur.execute("SELECT temperature, opacity FROM continuum WHERE molecule='H2H2'"); rows = cur.fetchall()
    con.close()
    j = int(np.argmin([abs(r[0] - T) for r in rows]))
    return 1e4 / np.asarray(wno), np.asarray(rows[j][1]), float(rows[j][0])


def build_templates():
    z = np.load(os.path.join(OPA, 'xsec_templates_psg_300K_10mbar_R600.npz'))
    wl = z['wl']; T = {k: z[k] for k in z.files if k != 'wl'}
    prov = {k: 'NASA-GSFC PSG (HITRAN line list, PUMAS), 300 K, 10 mbar, R=600, weak-limit' for k in T}
    db = glob.glob(os.path.join(OPA, 'picaso_dms', '*.db'))
    if db:
        db = db[0]
        con = sqlite3.connect(db); cur = con.cursor()
        cur.execute("SELECT DISTINCT molecule FROM molecular"); mols = [r[0] for r in cur.fetchall()]; con.close()
        print('PICASO DB molecules:', mols)
        for name in ('DMS', 'DMDS'):
            key = [m for m in mols if m.upper() in ({'DMS': ('DMS', 'C2H6S'), 'DMDS': ('DMDS', 'C2H6S2')}[name])]
            if not key: continue
            w2, s2, pt = picaso_xsec(db, key[0], T=300.0, P=0.01)
            o = np.argsort(w2); w2, s2 = w2[o], s2[o]
            T[name] = smooth_to_grid(w2, s2, wl)
            prov[name] = f'PNNL (Sharpe+2004) via PICASO DB zenodo:15299348 ({key[0]}, P={pt["P"]} bar, T={pt["T"]} K), smoothed to R=600'
        try:
            w3, c3, tt = picaso_cia(db, 300.0)
            o = np.argsort(w3)
            T['CIA_H2H2'] = smooth_to_grid(w3[o], c3[o], wl)
            prov['CIA_H2H2'] = f'H2-H2 CIA from PICASO DB (CIA_DS_aug_2015), T={tt} K'
        except Exception as e:
            print('CIA fail', e)
    # NIST gas-phase BVOC spectra (relative absorbance): scale by C-H bond additivity vs PSG C2H6
    nist = {'C5H8': ('C78795_0.jdx', 8), 'aPinene': ('C80568_0.jdx', 16), 'bPinene': ('C127913_0.jdx', 16),
            'Limonene': ('C138863_0.jdx', 16)}
    if 'DMDS' not in T: nist['DMDS'] = ('C624920_0.jdx', 6)
    ch = (wl > 3.2) & (wl < 3.6)
    ref = np.trapezoid(T['C2H6'][ch], 1e4 / wl[ch] * -1) / 6.0  # per C-H bond, integrated over wavenumber
    for name, (fn, nCH) in nist.items():
        p = os.path.join(OPA, 'nist', fn)
        if not os.path.exists(p): continue
        w, a, hdr = jcamp_read(p)
        s = smooth_to_grid(w, a, wl)
        s[(wl < w.min()) | (wl > w.max())] = 0.0
        integ = np.trapezoid(s[ch], 1e4 / wl[ch] * -1)
        s = s / integ * ref * nCH
        T[name] = s
        prov[name] = f'NIST WebBook gas-phase IR ({hdr.get("TITLE")}, {fn}); absolute scale from C-H bond additivity vs HITRAN C2H6 3.2-3.6um (factor~2 uncertain); zero below {w.min():.2f} um'
    for k in T: T[k] = np.clip(np.nan_to_num(T[k]), 1e-32, None)
    np.savez(os.path.join(OPA, 'templates_lane3.npz'), wl=wl, **T)
    json.dump(prov, open(os.path.join(OPA, 'templates_lane3_provenance.json'), 'w'), indent=1)
    for k in T:
        print(f'{k:9s} peak {T[k].max():.2e} cm2 at {wl[T[k].argmax()]:.2f} um')
    return wl, T


def smooth_to_grid(w, s, grid):
    """Bin-average a (possibly high-res) cross section onto grid cells (edges at geometric midpoints)."""
    e = np.sqrt(grid[1:] * grid[:-1]); e = np.concatenate([[grid[0] ** 2 / e[0]], e, [grid[-1] ** 2 / e[-1]]])
    cs = np.concatenate([[0], np.cumsum(s[:-1] * np.diff(w))])
    I = np.interp(e, w, cs, left=np.nan, right=np.nan)
    out = np.diff(I) / np.diff(e)
    bad = ~np.isfinite(out)
    out[bad] = np.interp(grid[bad], w, s, left=0, right=0)
    return np.clip(out, 0, None)


def load_templates():
    z = np.load(os.path.join(OPA, 'templates_lane3.npz'))
    return z['wl'], {k: z[k] for k in z.files if k != 'wl'}

# ----------------------------------------------------------------------------------------------
# Spectrum loaders
def numrows(path, mincol=2, delim=None):
    rows = []
    for l in open(path, errors='ignore'):
        if l.lstrip().startswith(('#', '\\', '|', '%')): continue
        toks = l.replace(',', ' ').split() if delim is None else l.split(delim)
        try:
            v = [float(t) for t in toks]
        except ValueError:
            continue
        if len(v) >= mincol: rows.append(v)
    w = max(len(r) for r in rows)
    return np.array([r + [np.nan] * (w - len(r)) for r in rows])


def to_ppm(d):
    d = np.asarray(d, float)
    return d * 1e6 if np.nanmedian(np.abs(d)) < 1 else d


def read_nc(path):
    try:
        import h5py
        h = h5py.File(path, 'r')
        get = lambda k: np.array(h[k])
        keys = list(h.keys())
    except OSError:
        from scipy.io import netcdf_file
        h = netcdf_file(path, 'r', mmap=False)
        get = lambda k: np.array(h.variables[k].data)
        keys = list(h.variables.keys())
    wk = [k for k in keys if 'wave' in k.lower()][0]
    dk = [k for k in keys if k.lower() in ('transit_depth', 'depth', 'rp^2/rs^2')][0]
    ek = [k for k in keys if 'error' in k.lower() or 'err' in k.lower()][0]
    return get(wk), get(dk), get(ek)


def read_ipac(path):
    """Minimal fixed-width IPAC table reader (column boundaries from the first '|' header line)."""
    lines = open(path, errors='ignore').read().splitlines()
    hdr = [l for l in lines if l.startswith('|')]
    bars = [i for i, ch in enumerate(hdr[0]) if ch == '|']
    names = [hdr[0][a + 1:b].strip() for a, b in zip(bars[:-1], bars[1:])]
    cols = {n: [] for n in names}
    for l in lines:
        if not l.strip() or l.startswith(('|', '\\')): continue
        for n, a, b in zip(names, bars[:-1], bars[1:]):
            cols[n].append(l[a:b + 1].strip() if b + 1 < len(l) else l[a:].strip())
    out = {}
    for n, v in cols.items():
        try:
            out[n] = np.array([float(x) if x not in ('', 'null') else np.nan for x in v])
        except ValueError:
            out[n] = np.array(v, dtype=object)
    return out


def load_nea_tbl(path):
    t = read_ipac(path)
    meta = {}
    for l in open(path):
        if l.startswith('\\') and '=' in l:
            k, _, v = l[1:].partition('='); meta[k.strip()] = v.strip()
    c = {n.upper(): n for n in t}
    w = np.array(t[c['CENTRALWAVELNG']], float)
    bw = np.array(t[c['BANDWIDTH']], float) if 'BANDWIDTH' in c else np.full(len(w), np.nan)
    if 'PL_TRANDEP' in c:
        d = t[c['PL_TRANDEP']] * 1e4
        e1 = t[c['PL_TRANDEPERR1']] * 1e4
        e2 = t[c['PL_TRANDEPERR2']] * 1e4
        lim = np.nan_to_num(t[c['PL_TRANDEPLIM']].astype(float)) if 'PL_TRANDEPLIM' in c else np.zeros(len(w))
        if np.all(~np.isfinite(d)) and 'PL_RATROR' in c:
            r = t[c['PL_RATROR']].astype(float)
            re1 = t[c['PL_RATRORERR1']].astype(float)
            re2 = t[c['PL_RATRORERR2']].astype(float)
            d = r ** 2 * 1e6; e1 = 2 * r * re1 * 1e6; e2 = 2 * r * re2 * 1e6
        kind = 'Transmission'
    else:
        d = t[c['ESPECLIPDEP']].astype(float) * 1e4
        e1 = t[c['ESPECLIPDEPERR1']].astype(float) * 1e4
        e2 = t[c['ESPECLIPDEPERR2']].astype(float) * 1e4
        lim = np.zeros(len(w)); kind = 'Eclipse'
    e = np.nanmean(np.vstack([np.abs(e1), np.abs(e2)]), axis=0)
    ok = np.isfinite(w) & np.isfinite(d) & np.isfinite(e) & (e > 0) & (lim == 0)
    return dict(wl=w[ok], depth=d[ok], err=e[ok], bw=bw[ok], kind=kind, meta=meta)


# Curated Zenodo catalogue: (record, planet, instrument/mode, pipeline, reference, file-glob, parser, dup_of)
ZCAT = [
 # K2-18 b - Schmidt et al. 2025 independent re-analysis (NIRISS SOSS + NIRSpec G395H)
 ('14735689', 'K2-18 b', 'NIRISS SOSS O1', 'S25-exoTEDRF', 'Schmidt et al. 2025 (arXiv:2501.18477)', '*Ord1_exoTEDRF_R100.dat', 'cols0_2_3', None),
 ('14735689', 'K2-18 b', 'NIRISS SOSS O2', 'S25-exoTEDRF', 'Schmidt et al. 2025', '*Ord2_exoTEDRF_R100.dat', 'cols0_2_3', None),
 ('14735689', 'K2-18 b', 'NIRISS SOSS O1', 'S25-FIREFLy', 'Schmidt et al. 2025', '*Ord1_FIREFLy_R100.dat', 'cols0_2_3', None),
 ('14735689', 'K2-18 b', 'NIRISS SOSS O2', 'S25-FIREFLy', 'Schmidt et al. 2025', '*Ord2_FIREFLy_R100.dat', 'cols0_2_3', None),
 *[( '14735689', 'K2-18 b', f'NIRSpec G395H {d}', f'S25-{p}', 'Schmidt et al. 2025', f'*{d}_{pf}_R100.dat', 'cols0_2_3', None)
   for d in ('NRS1', 'NRS2') for p, pf in (('exoTEDRF', 'exoTEDRF'), ('FIREFLy', 'FIREFLy'), ('EurekaA', 'Eureka_Ahrer'), ('EurekaB', 'Eureka_Bell'))],
 # K2-18 b - Luque et al. 2025 joint analysis incl. MIRI LRS
 *[('15685551', 'K2-18 b', 'MIRI LRS', f'L25-{p}', 'Luque et al. 2025 (arXiv:2505.13407)', f'*MIRI__{p}_K2-18b_MIRI_LRS_R70.csv', 'luque', None) for p in ('Eureka', 'exoTEDRF', 'SPARTA')],
 *[('15685551', 'K2-18 b', f'NIRSpec G395H {d}', f'L25-{p}', 'Luque et al. 2025', f'*NIRSpec__{p}_K2-18b_NIRSpec_G395H_{d}_R200.csv', 'luque', None) for p in ('Eureka', 'exoTEDRF', 'SPARTA') for d in ('NRS1', 'NRS2')],
 ('15685551', 'K2-18 b', 'NIRISS SOSS', 'L25-exoTEDRF', 'Luque et al. 2025', '*NIRISS__exoTEDRF_K2-18b_NIRISS_SOSS_R100.csv', 'luque', None),
 ('16277833', 'K2-18 b', 'MIRI LRS', 'J25-Eureka(=L25 Eureka)', 'K2-18 b aerosol MIRI paper (zenodo:16277833)', '*K2-18b_miri_lrs_eureka_taurex.txt', 'cols0_1_2', 'L25-Eureka MIRI'),
 # TOI-270 d - Benneke et al. 2024 / Felix et al. 2025 native
 ('15228454', 'TOI-270 d', 'NIRISS SOSS', 'B24-native', 'Benneke et al. 2024 (arXiv:2403.03325) zenodo:15228454', '*native_NIRISS.dat', 'cols0_1_2', None),
 ('15228454', 'TOI-270 d', 'NIRSpec G395H NRS1', 'B24-native', 'Benneke et al. 2024', '*native_NRS1.dat', 'cols0_1_2', None),
 ('15228454', 'TOI-270 d', 'NIRSpec G395H NRS2', 'B24-native', 'Benneke et al. 2024', '*native_NRS2.dat', 'cols0_1_2', None),
 # TRAPPIST-1 e - Espinoza et al. 2025 (JWST-TST DREAMS), 6 pipelines x 4 visits + decontaminated
 *[('16125662', 'TRAPPIST-1 e', 'NIRSpec PRISM', f'E25-{p}-v{v}', 'Espinoza et al. 2025 ApJL 990 L52', f'*figure2__spectra__JWST_PRISM_{p}{v}.txt', 'cols0_3_4', None)
   for p in ('Espinoza', 'Canas', 'Grant', 'Gressier', 'Long', 'Stevenson') for v in ('001', '002', '003', '104')],
 ('16125662', 'TRAPPIST-1 e', 'NIRSpec PRISM', 'E25-decontaminated-combined', 'Espinoza et al. 2025 (Fig.3 stellar-decontaminated)', '*figure3__tspectra_decontaminated_corrected_flat_JWST-CLR-R10000.txt', 'cols0_1_2', None),
 # TRAPPIST-1 f NIRISS SOSS (5 visits combined)
 ('14501417', 'TRAPPIST-1 f', 'NIRISS SOSS', 'combined', 'TRAPPIST-1 f NIRISS SOSS (zenodo:14501417)', 'combined_transit_spectrum.ecsv', 'ecsv_wave_yval', None),
 # TRAPPIST-1 b/c back-to-back (Rathcke et al. 2025)
 ('14643606', 'TRAPPIST-1 b', 'NIRSpec PRISM', 'R25', 'Rathcke et al. 2025 ApJL', 'TRAPPIST-1b_transit_spectrum.txt', 'cols0_1_23', 'NEA Rathcke'),
 ('14643606', 'TRAPPIST-1 c', 'NIRSpec PRISM', 'R25', 'Rathcke et al. 2025 ApJL', 'TRAPPIST-1c_transit_spectrum.txt', 'cols0_1_23', 'NEA Rathcke'),
 # GJ 1132 b (Bennett et al. 2025) three pipelines, 4 visits weighted mean
 *[('15318917', 'GJ 1132 b', 'NIRSpec G395H/M', f'Be25-{p}', 'Bennett et al. 2025 (zenodo:15318917)', f'*weighted_mean__gj1132b_{p}_weighted_mean_transit_spectrum_R100.txt', 'cols0_2_3', None) for p in ('eureka', 'exotic', 'firefly')],
 # COMPASS small planets
 ('13363863', 'L 98-59 c', 'NIRSpec G395H', 'Sc24-Eureka-v1', 'Scarsdale et al. 2024', 'vis1_eureka_spectrum.csv', 'cols0_1_2', None),
 ('13363863', 'L 98-59 c', 'NIRSpec G395H', 'Sc24-Eureka-v2', 'Scarsdale et al. 2024', 'vis2_eureka_spectrum.csv', 'cols0_1_2', None),
 ('14841601', 'TOI-776 c', 'NIRSpec G395H', 'A25-Tiberius', 'Alderson/Teske et al. 2025 COMPASS', 'Tiberius_combined_spectrum_Feb2024.txt', 'cols0_2_3', None),
 ('14841601', 'TOI-776 c', 'NIRSpec G395H', 'A25-Eureka', 'COMPASS TOI-776 c', 'Eureka-Spectrum-TOI776c-joint-G395H-30pix.nc', 'nc', None),
 ('15742733', 'GJ 357 b', 'NIRSpec G395H', 'COMPASS-Eureka', 'COMPASS GJ 357 b (zenodo:15742733)', 'TOI562_quadT_spectrum.csv', 'cols0_1_2', None),
 ('15742733', 'GJ 357 b', 'NIRSpec G395H NRS1', 'COMPASS-Tiberius', 'COMPASS GJ 357 b', 'Tiberius_TransmissionSpectrum_NRS1.txt', 'cols0_2_34', None),
 ('15742733', 'GJ 357 b', 'NIRSpec G395H NRS2', 'COMPASS-Tiberius', 'COMPASS GJ 357 b', 'Tiberius_TransmissionSpectrum_NRS2.txt', 'cols0_2_34', None),
 ('18747984', 'TOI-260 b', 'NIRSpec G395H', 'COMPASS-Tiberius', 'COMPASS TOI-260 b (arXiv:2602.22329)', 'Spectrum-TOI260b-WeightedAverage-G395H-30pix-Tiberius.nc', 'nc', None),
 ('18747984', 'TOI-260 b', 'NIRSpec G395H', 'COMPASS-Eureka', 'COMPASS TOI-260 b', 'Spectrum-TOI260b-Joint-G395H-30pix-Eureka.nc', 'nc', None),
 ('15360236', 'HD 15337 c', 'NIRSpec G395H', 'COMPASS-Tiberius', 'COMPASS HD 15337 c', 'Spectrum-HD15337c-WeightedAverage-G395H-30pix-MCMC-Tiberius.nc', 'nc', None),
 ('15360236', 'HD 15337 c', 'NIRSpec G395H', 'COMPASS-Eureka', 'COMPASS HD 15337 c', 'Spectrum-HD15337c-Joint-G395H-30pix-MCMC-Eureka.nc', 'nc', None),
 ('19957166', 'LTT 1445 A b', 'NIRSpec G395H', 'COMPASS-Eureka', 'COMPASS LTT 1445 A b', 'Spectrum-LTT1445Ab-G395H-30pix-Eureka.nc', 'nc', None),
 ('19957166', 'LTT 1445 A b', 'NIRSpec G395H', 'COMPASS-ExoTiC-JEDI', 'COMPASS LTT 1445 A b', 'Spectrum-LTT1445Ab-G395H-30pix-ExoTiC-JEDI.nc', 'nc', None),
 ('7925111', 'LHS 475 b', 'NIRSpec PRISM', 'LY23-FIREFLy-LR', 'Lustig-Yaeger et al. 2023 Nat Astron', '*transit_spectrum_LR_firefly_ecsv.txt', 'pct_cols0_2_3', None),
 ('10408056', 'GJ 486 b', 'NIRSpec G395H', 'Mo23-mrt', 'Moran et al. 2023 ApJL', '*GJ486b_TransmissionSpectra.txt', 'mrt_gj486', None),
]


def load_zenodo_file(path, parser):
    if parser.startswith('pct_'):  # depth columns given in percent
        a = numrows(path, 3)
        return a[:, 0], a[:, 2] * 1e4, a[:, 3] * 1e4
    if parser.startswith('cols'):
        a = numrows(path, 3)
        spec = parser[4:].strip('_').split('_')
        iw, idp = int(spec[0]), int(spec[1])
        ecol = spec[2]
        e = a[:, int(ecol)] if len(ecol) == 1 else np.mean(np.abs(a[:, [int(ecol[0]), int(ecol[1])]]), axis=1)
        w, d = a[:, iw], a[:, idp]
        return w, to_ppm(d), (e * (1e6 if np.nanmedian(np.abs(d)) < 1 else 1))
    if parser == 'luque':
        df = pd.read_csv(path)
        e = df['dppm_err'] if 'dppm_err' in df else 0.5 * (df['dppm_err_neg'].abs() + df['dppm_err_pos'].abs())
        return df['wavelength'].values, df['dppm'].values, np.asarray(e)
    if parser == 'nc':
        w, d, e = read_nc(path)
        sc = 1e6 if np.nanmedian(np.abs(d)) < 1 else 1
        return w, d * sc, e * sc
    if parser == 'ecsv_wave_yval':
        from astropy.table import Table
        t = Table.read(path, format='ascii.ecsv')
        e = 0.5 * (np.abs(t['yerrLow']) + np.abs(t['yerrUpp'])) if 'yerrUpp' in t.colnames else np.abs(t['yerrLow'])
        return np.array(t['wave']), np.array(t['yval']), np.array(e)
    if parser == 'mrt_gj486':
        rows = []
        for l in open(path):
            tk = l.split()
            if len(tk) == 5 and not tk[0][0].isdigit():
                try: rows.append((tk[0], *map(float, tk[1:])))
                except ValueError: pass
        return rows
    raise ValueError(parser)


def planet_params():
    p = pd.read_csv(os.path.join(D, 'raw_nea', 'pscomppars.csv'))
    return p.set_index('pl_name')


def bin_to_R(w, d, e, R=100.0):
    lo, hi = np.log(w.min()), np.log(w.max())
    edges = np.exp(np.arange(lo, hi + 1.0 / R, 1.0 / R))
    idx = np.digitize(w, edges)
    W, Dd, E = [], [], []
    for k in np.unique(idx):
        m = idx == k
        wt = 1 / e[m] ** 2
        W.append(np.sum(w[m] * wt) / wt.sum()); Dd.append(np.sum(d[m] * wt) / wt.sum()); E.append(1 / np.sqrt(wt.sum()))
    return np.array(W), np.array(Dd), np.array(E)


def gather_spectra():
    """Return list of spectrum dicts (one per harvested file / pipeline / reduction)."""
    out = []
    man = pd.read_csv(os.path.join(D, 'nea_manifest.csv'))
    for _, r in man.iterrows():
        if not r.downloaded: continue
        try:
            s = load_nea_tbl(os.path.join(ROOT, r.local_file))
        except Exception as ex:
            print('NEA parse fail', r.local_file, ex); continue
        note = '' if pd.isna(r.note) else str(r.note)
        out.append(dict(id='NEA:' + os.path.basename(r.local_file).replace('.tbl', ''), planet=r.pl_name, kind=s['kind'],
                        instrument=r.instrument, facility='JWST' if 'James Webb' in r.facility else 'HST',
                        pipeline=note, reference=f'{r.authors} ({r.bibcode})', bibcode=r.bibcode,
                        source='NASA Exoplanet Archive spectra table', url=r.source_url, local_file=r.local_file,
                        wl=s['wl'], depth=s['depth'], err=s['err'], dup_of=None))
    for rid, planet, inst, pipe, ref, pat, parser, dup in ZCAT:
        files = sorted(glob.glob(os.path.join(D, 'zenodo', rid, pat)))
        if not files:
            print('MISSING zenodo', rid, pat); continue
        f = files[0]
        res = load_zenodo_file(f, parser)
        if parser == 'mrt_gj486':
            df = pd.DataFrame(res, columns=['red', 'w', 'hw', 'd', 'e'])
            for red, g in df.groupby('red'):
                out.append(dict(id=f'ZEN:{rid}:{red}', planet=planet, kind='Transmission', instrument=inst, facility='JWST',
                                pipeline=f'Mo23-{red}', reference=ref, bibcode='', source=f'Zenodo doi:10.5281/zenodo.{rid}',
                                url=f'https://zenodo.org/records/{rid}', local_file=os.path.relpath(f, ROOT),
                                wl=g.w.values, depth=g.d.values, err=g.e.values, dup_of=None))
            continue
        w, d, e = res
        ok = np.isfinite(w) & np.isfinite(d) & np.isfinite(e) & (e > 0)
        out.append(dict(id=f'ZEN:{rid}:{pipe}:{inst}'.replace(' ', '_'), planet=planet, kind='Transmission', instrument=inst,
                        facility='JWST', pipeline=pipe, reference=ref, bibcode='', source=f'Zenodo doi:10.5281/zenodo.{rid}',
                        url=f'https://zenodo.org/records/{rid}', local_file=os.path.relpath(f, ROOT),
                        wl=np.asarray(w)[ok], depth=np.asarray(d)[ok], err=np.asarray(e)[ok], dup_of=dup))
    return out


def inventory():
    specs = gather_spectra()
    pp = planet_params()
    rows = []
    for s in specs:
        teq = pp.pl_eqt.get(s['planet'], np.nan) if s['planet'] in pp.index else np.nan
        rows.append(dict(spectrum_id=s['id'], planet=s['planet'], teq_K=teq, kind=s['kind'], facility=s['facility'],
                         instrument=s['instrument'], pipeline_or_note=s['pipeline'], reference=s['reference'],
                         source=s['source'], url=s['url'], local_file=s['local_file'], n_points=len(s['wl']),
                         wl_min_um=np.round(np.min(s['wl']), 4) if len(s['wl']) else np.nan,
                         wl_max_um=np.round(np.max(s['wl']), 4) if len(s['wl']) else np.nan,
                         median_err_ppm=np.round(np.median(s['err']), 2) if len(s['wl']) else np.nan,
                         duplicate_of=s['dup_of'] or ''))
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(RES, 'lane3_spectra_inventory.csv'), index=False)
    print(df.groupby(['facility', 'kind']).size()); print('planets', df.planet.nunique(), 'spectra', len(df))
    return df

# ----------------------------------------------------------------------------------------------
# Model
H_PLANCK, C_LIGHT, K_B = 6.626e-34, 2.998e8, 1.381e-23

def planck(wl_um, T):
    l = wl_um * 1e-6
    return 1.0 / (l ** 5 * np.expm1(np.clip(H_PLANCK * C_LIGHT / (l * K_B * T), 1e-6, 700)))


class Spec:
    """A dataset = 1..n segments (each segment gets a free offset except the first)."""
    def __init__(self, name, planet, segs, wl_grid, T, pp, R_bin=100.0):
        self.name, self.planet = name, planet
        W, Dd, E, S = [], [], [], []
        for k, (w, d, e) in enumerate(segs):
            o = np.argsort(w); w, d, e = np.asarray(w)[o], np.asarray(d)[o], np.asarray(e)[o]
            m = (w >= WMIN) & (w <= WMAX) & np.isfinite(d) & np.isfinite(e) & (e > 0)
            w, d, e = w[m], d[m], e[m]
            if len(w) == 0: continue
            Rnat = np.median(w[1:] / np.diff(w)) if len(w) > 2 else 10
            if len(w) > 250 or Rnat > 250:
                w, d, e = bin_to_R(w, d, e, R_bin)
            W.append(w); Dd.append(d); E.append(e); S.append(np.full(len(w), k))
        self.wl = np.concatenate(W); self.y = np.concatenate(Dd); self.e = np.concatenate(E); self.seg = np.concatenate(S)
        u = np.unique(self.seg); self.seg = np.searchsorted(u, self.seg); self.nseg = len(u)
        self.n = len(self.wl)
        # bin edges per point (geometric midpoints within a segment)
        lo = np.empty(self.n); hi = np.empty(self.n)
        for k in range(self.nseg):
            idx = np.where(self.seg == k)[0]; w = self.wl[idx]
            if len(w) == 1:
                lo[idx] = w * 0.98; hi[idx] = w * 1.02; continue
            mid = np.sqrt(w[1:] * w[:-1])
            l = np.concatenate([[w[0] ** 2 / mid[0]], mid]); h = np.concatenate([mid, [w[-1] ** 2 / mid[-1]]])
            # cap absurdly wide bins (gaps) at R=30
            l = np.maximum(l, w * (1 - 1 / 60.)); h = np.minimum(h, w * (1 + 1 / 60.))
            lo[idx] = l; hi[idx] = h
        self.lo, self.hi = lo, hi
        self.sig = {k: self._bin(wl_grid, v) for k, v in T.items()}
        # planet scale-height amplitude prior
        teq, rp, rs, mp = 500., 2.5, 0.4, np.nan
        if planet in pp.index:
            r = pp.loc[planet]
            if isinstance(r, pd.DataFrame): r = r.iloc[0]
            teq = r.pl_eqt if np.isfinite(r.pl_eqt) else 500.; rp = r.pl_rade if np.isfinite(r.pl_rade) else 2.5
            rs = r.st_rad if np.isfinite(r.st_rad) else 0.4; mp = r.pl_bmasse
            self.tstar = r.st_teff if np.isfinite(r.st_teff) else 3500.
        else:
            self.tstar = 3500.
        if not np.isfinite(mp): mp = rp ** 2.06 if rp > 1.23 else rp ** 3.7
        g = 9.81 * mp / rp ** 2
        H = K_B * teq / (2.3 * 1.6605e-27 * g)
        self.A_h2 = 2 * H * rp * 6.371e6 / (rs * 6.957e8) ** 2 * 1e6  # ppm per e-fold of opacity
        self.teq = teq
        self.Amax = max(4 * self.A_h2, 5 * np.median(self.e))
        h2o = self.sig['H2O']; self.sw = (h2o / h2o.max()) ** 0.25
        self.lam = self.wl

    def _bin(self, grid, s):
        cs = np.concatenate([[0], np.cumsum(0.5 * (s[1:] + s[:-1]) * np.diff(grid))])
        I_lo = np.interp(self.lo, grid, cs); I_hi = np.interp(self.hi, grid, cs)
        out = (I_hi - I_lo) / (self.hi - self.lo)
        narrow = (self.hi - self.lo) < 2 * np.interp(self.wl, grid[1:], np.diff(grid))
        out[narrow] = np.interp(self.wl[narrow], grid, s)
        return np.clip(out, 1e-32, None)


class Model:
    def __init__(self, sp, species, tls=False, fixed_off=False):
        self.sp, self.species, self.tls = sp, list(species), tls
        names = ['D0', 'A', 'xc', 'xh', 'gam', 'xcia'] + [f'x_{s}' for s in self.species]
        lo = [np.min(sp.y) - 5 * np.max(sp.e) - abs(np.median(sp.y)), 0.0, -14, -14, -12, -14] + [-14] * len(self.species)
        hi = [np.max(sp.y) + 5 * np.max(sp.e) + abs(np.median(sp.y)), sp.Amax, 10, 10, 0, 10] + [8] * len(self.species)
        if tls:
            names += ['f_het', 'dT_het', 'cw']; lo += [0.0, -1500.0, 0.0]; hi += [0.6, 1200.0, 3.0]
        for k in range(1, sp.nseg):
            names.append(f'off{k}'); sc = 20 * np.median(sp.e) + 2000; lo.append(-sc); hi.append(sc)
        self.names, self.lo, self.hi = names, np.array(lo, float), np.array(hi, float)
        self.S = np.vstack([sp.sig[s] / 1e-22 for s in self.species]) if self.species else np.zeros((0, sp.n))
        self.cia = sp.sig.get('CIA_H2H2', np.ones(sp.n)); self.cia = self.cia / np.max(self.cia)
        self.ix = {n: i for i, n in enumerate(names)}
        self.k = len(names)

    def __call__(self, p):
        sp = self.sp
        inside = 10 ** p[2] + 10 ** p[3] * sp.wl ** p[4] + 10 ** p[5] * self.cia
        if len(self.species): inside = inside + (10 ** p[6:6 + len(self.species)]) @ self.S
        m = p[0] + p[1] * np.log(inside)
        j = 6 + len(self.species)
        if self.tls:
            f, dT, cw = p[j], p[j + 1], p[j + 2]; j += 3
            r = planck(sp.wl, sp.tstar + dT) / planck(sp.wl, sp.tstar) * np.exp(-cw * sp.sw)
            m = m / (1 - f * (1 - r))
        if sp.nseg > 1:
            off = np.concatenate([[0.0], p[j:j + sp.nseg - 1]])
            m = m + off[sp.seg]
        return m


def fit_model(M, mask=None, starts=None, nrand=4, rng=None, max_nfev=3000):
    sp = M.sp
    w = np.ones(sp.n, bool) if mask is None else mask
    y, e = sp.y[w], sp.e[w]
    rng = rng or np.random.default_rng(0)
    def res(p): return (M(p)[w] - y) / e
    X0 = list(starts or [])
    for _ in range(nrand):
        p = rng.uniform(M.lo, M.hi)
        p[0] = np.median(y) - 2 * M.sp.A_h2; p[1] = rng.uniform(0, min(M.hi[1], 2 * M.sp.A_h2 + 1e-9))
        p[2] = rng.uniform(-4, 6); p[4] = rng.uniform(-6, 0)
        for i, nm in enumerate(M.names):
            if nm.startswith('off'): p[i] = 0.0
            if nm == 'f_het': p[i] = rng.uniform(0, 0.1)
            if nm == 'dT_het': p[i] = rng.uniform(-300, 300)
            if nm == 'cw': p[i] = 0.0
        X0.append(p)
    best = None
    for x0 in X0:
        x0 = np.clip(x0, M.lo + 1e-9, M.hi - 1e-9)
        try:
            r = least_squares(res, x0, bounds=(M.lo, M.hi), method='trf', x_scale='jac', max_nfev=max_nfev)
        except Exception:
            continue
        c = float(np.sum(r.fun ** 2))
        if best is None or c < best[0]: best = (c, r.x)
    return best


def structured_starts(M, y):
    """Physically distinct starting points: cloud-, haze-, CIA- and each-molecule-dominated."""
    out = []
    base = np.clip(np.zeros(M.k), M.lo, M.hi)
    base[0] = np.median(y); base[1] = min(M.hi[1], M.sp.A_h2) * 0.5; base[2] = -14; base[3] = -14; base[4] = -4; base[5] = -14
    for i, n in enumerate(M.names):
        if n.startswith('x_'): base[i] = -14
        if n.startswith('off') or n in ('f_het', 'dT_het', 'cw'): base[i] = 0.0
    for key, val in [('xc', 2.0), ('xh', 2.0), ('xcia', 2.0)] + [(n, 2.0) for n in M.names if n.startswith('x_')]:
        q = base.copy(); q[M.ix[key]] = val
        if key != 'xc': q[M.ix['xc']] = -2.0
        out.append(q)
    return out


def map_params(Msrc, p, Mdst, fill=-14.0):
    """Translate a parameter vector between models with different species sets."""
    q = np.empty(Mdst.k)
    for i, n in enumerate(Mdst.names):
        if n in Msrc.ix: q[i] = p[Msrc.ix[n]]
        elif n.startswith('x_'): q[i] = fill
        elif n == 'f_het': q[i] = 0.0
        elif n == 'dT_het': q[i] = 0.0
        elif n == 'cw': q[i] = 0.0
        else: q[i] = 0.0
    return np.clip(q, Mdst.lo + 1e-9, Mdst.hi - 1e-9)


def z_from_dchi2(dc, dof=1):
    dc = max(dc, 0.0)
    p = 0.5 * stats.chi2.sf(dc, dof) if dof == 1 else stats.chi2.sf(dc, dof)
    p = max(p, 1e-300)
    return float(stats.norm.isf(p)) if p < 0.5 else 0.0, p


def window_hits(wl_lo, wl_hi):
    hits = []
    for name, ws in WINDOWS.items():
        for a, b in ws:
            if wl_hi >= a and wl_lo <= b: hits.append(f'{name} {a}-{b}um')
    return hits

# ----------------------------------------------------------------------------------------------
def blind_scan(sp, resid_y, e, widths_R=(60, 25, 10)):
    """Gaussian-bump matched filter on residuals (positive = excess absorption)."""
    out = []
    lnspan = np.log(sp.wl.max() / sp.wl.min())
    w = 1 / e ** 2
    for R in widths_R:
        centers = np.exp(np.arange(np.log(sp.wl.min()), np.log(sp.wl.max()), 0.5 / R))
        best = None
        for c in centers:
            g = np.exp(-0.5 * ((sp.wl - c) / (c / R / 2.355)) ** 2)
            if np.sum(g > 0.3) < 2: continue
            den = np.sum(w * g * g); num = np.sum(w * resid_y * g)
            amp = num / den; dc = num * num / den
            z = np.sqrt(dc) * np.sign(amp)
            if best is None or z > best[0]: best = (z, c, amp, R)
        if best is None: continue
        ntr = max(1.0, lnspan * R / 1.5)
        zl = best[0]
        pl = stats.norm.sf(zl) if zl > 0 else 0.5
        pg = 1 - (1 - pl) ** ntr
        zg = float(stats.norm.isf(pg)) if pg < 0.5 else 0.0
        # leave-one-bin-out jackknife for this bump (linear, exact)
        g = np.exp(-0.5 * ((sp.wl - best[1]) / (best[1] / R / 2.355)) ** 2)
        idx = np.where(g > 0.05)[0]; zj = []
        for i in idx:
            m = np.ones(sp.n, bool); m[i] = False
            den = np.sum((w * g * g)[m]); num = np.sum((w * resid_y * g)[m]); zj.append(num / np.sqrt(den))
        out.append(dict(R=R, center_um=round(float(best[1]), 4), amp_ppm=round(float(best[2]), 2), z_local=round(float(zl), 2),
                        n_trials=round(ntr, 1), z_global=round(zg, 2), jk_min_z=round(float(min(zj)) if zj else np.nan, 2),
                        windows=window_hits(best[1] * (1 - 1 / R), best[1] * (1 + 1 / R))))
    return out


def analyze_dataset(sp, do_jack=True, nrand=5, seed=1):
    rng = np.random.default_rng(seed)
    t0 = time.time()
    res = dict(name=sp.name, planet=sp.planet, n=int(sp.n), nseg=int(sp.nseg), wl_min=float(sp.wl.min()), wl_max=float(sp.wl.max()),
               A_H2_ppm=round(float(sp.A_h2), 2), teq=float(sp.teq), median_err=float(np.median(sp.e)))
    # 0) flat line (+offsets)
    Mflat = Model(sp, [], tls=False)
    flat_p = None
    # flat: A fixed 0 -> emulate by fitting with A upper bound ~0
    Mflat.hi[1] = 1e-9; Mflat.lo[1] = 0.0
    bf = fit_model(Mflat, nrand=2, rng=rng)
    res['chi2_flat'] = round(bf[0], 3); res['k_flat'] = 1 + sp.nseg - 1
    # 1) abiotic baseline (random + structured starts; later refined by projecting test fits)
    Mb = Model(sp, BASE_SPECIES, tls=False)
    bb = fit_model(Mb, nrand=nrand, rng=rng, starts=[map_params(Mflat, bf[1], Mb)] + structured_starts(Mb, sp.y))
    Mbt = Model(sp, BASE_SPECIES, tls=True)
    bbt = fit_model(Mbt, nrand=max(2, nrand - 2), rng=rng, starts=[map_params(Mb, bb[1], Mbt)])
    # pre-pass: project each add-one-species fit back onto the baseline to escape local minima
    for s in TESTS:
        if s not in sp.sig or np.max(sp.sig[s]) < 1e-26: continue
        Mt = Model(sp, BASE_SPECIES + [s], tls=False)
        st = []
        for xv in (-14.0, -6.0, -2.0, 1.0, 4.0):
            q = map_params(Mb, bb[1], Mt); q[Mt.ix['x_' + s]] = xv; st.append(q)
        bt = fit_model(Mt, nrand=0, rng=rng, starts=st)
        rb = fit_model(Mb, nrand=0, starts=[map_params(Mt, bt[1], Mb)])
        if rb[0] < bb[0] - 1e-6: bb = rb
    rb = fit_model(Mb, nrand=0, starts=[map_params(Mbt, bbt[1], Mb)])
    if rb[0] < bb[0] - 1e-6: bb = rb
    rbt = fit_model(Mbt, nrand=0, starts=[map_params(Mb, bb[1], Mbt)])
    if rbt[0] < bbt[0] - 1e-6: bbt = rbt
    n = sp.n
    res['baseline'] = dict(chi2=round(bb[0], 3), k=Mb.k, dof=max(n - Mb.k, 1), chi2_red=round(bb[0] / max(n - Mb.k, 1), 3),
                           BIC=round(bb[0] + Mb.k * np.log(n), 3),
                           params={nm: round(float(v), 3) for nm, v in zip(Mb.names, bb[1])})
    res['baseline_tls'] = dict(chi2=round(bbt[0], 3), k=Mbt.k, BIC=round(bbt[0] + Mbt.k * np.log(n), 3),
                               params={nm: round(float(v), 3) for nm, v in zip(Mbt.names, bbt[1])})
    res['flat_vs_baseline_dBIC'] = round((bf[0] + res['k_flat'] * np.log(n)) - (bb[0] + Mb.k * np.log(n)), 2)
    infl = np.sqrt(max(1.0, bb[0] / max(n - Mb.k, 1)))
    res['error_inflation'] = round(float(infl), 3)
    # 2) drop-one significance of abiotic species
    drops = {}
    for s in BASE_SPECIES:
        sp_list = [x for x in BASE_SPECIES if x != s]
        Md = Model(sp, sp_list, tls=False)
        bd = fit_model(Md, nrand=1, rng=rng, starts=[map_params(Mb, bb[1], Md)])
        dc = bd[0] - bb[0]
        z, p = z_from_dchi2(dc)
        zi, _ = z_from_dchi2(dc / infl ** 2)
        drops[s] = dict(dchi2=round(dc, 3), z=round(z, 2), z_inflated=round(zi, 2), log10_x=round(float(bb[1][Mb.ix['x_' + s]]), 2))
    res['abiotic_species'] = drops
    # 3) add-one tests for BVOC / biosignature / abiotic-alternative species
    tests = {}
    ymod_b = Mb(bb[1]); chi_b_i = ((ymod_b - sp.y) / sp.e) ** 2
    for s in TESTS:
        if s not in sp.sig: continue
        if np.max(sp.sig[s]) < 1e-26:  # no opacity in data range
            tests[s] = dict(dchi2=0.0, z=0.0, note='no opacity in range'); continue
        Mt = Model(sp, BASE_SPECIES + [s], tls=False)
        st = []
        for xv in (-14.0, -6.0, -2.0, 1.0, 4.0):
            q = map_params(Mb, bb[1], Mt); q[Mt.ix['x_' + s]] = xv; st.append(q)
        bt = fit_model(Mt, nrand=0, rng=rng, starts=st)
        dc = max(bb[0] - bt[0], 0.0)
        z, p = z_from_dchi2(dc)
        zi, _ = z_from_dchi2(dc / infl ** 2)
        ymod_t = Mt(bt[1]); chi_t_i = ((ymod_t - sp.y) / sp.e) ** 2
        contrib = chi_b_i - chi_t_i
        wfrac = {}
        for wn, ws in WINDOWS.items():
            m = np.zeros(sp.n, bool)
            for a, b in ws: m |= (sp.wl >= a) & (sp.wl <= b)
            if m.any() and dc > 0.5: wfrac[wn] = round(float(contrib[m].sum() / dc), 3)
        top = np.argsort(contrib)[::-1][:5]
        d = dict(dchi2=round(dc, 3), dBIC=round(dc - np.log(n), 3), z=round(z, 2), p=float(p), z_inflated=round(zi, 2),
                 log10_x=round(float(bt[1][Mt.ix['x_' + s]]), 2),
                 log10_x_over_CH4=round(float(bt[1][Mt.ix['x_' + s]] - bt[1][Mt.ix['x_CH4']]), 2),
                 window_fraction_of_dchi2=wfrac,
                 top_bins_um=[round(float(sp.wl[i]), 3) for i in top], top_bins_dchi2=[round(float(contrib[i]), 2) for i in top],
                 model_peak_ppm=round(float(np.max(ymod_t - Mt(np.where(np.arange(Mt.k) == Mt.ix['x_' + s], -14, bt[1])))), 2))
        if z >= 2.0 or (s in ('DMS', 'DMDS', 'C5H8') and z >= 1.0):
            # TLS degeneracy: same test with stellar contamination proxy in both models
            Mtt = Model(sp, BASE_SPECIES + [s], tls=True)
            q = map_params(Mbt, bbt[1], Mtt); q[Mtt.ix['x_' + s]] = bt[1][Mt.ix['x_' + s]]
            q0 = map_params(Mbt, bbt[1], Mtt)
            btt = fit_model(Mtt, nrand=0, rng=rng, starts=[q, q0, map_params(Mt, bt[1], Mtt)])
            rbt2 = fit_model(Mbt, nrand=0, starts=[map_params(Mtt, btt[1], Mbt), bbt[1]])
            base_tls_chi2 = min(bbt[0], rbt2[0])
            dct = max(base_tls_chi2 - btt[0], 0.0)
            d['tls'] = dict(dchi2=round(dct, 3), z=round(z_from_dchi2(dct)[0], 2),
                            f_het=round(float(btt[1][Mtt.ix['f_het']]), 3), dT_het=round(float(btt[1][Mtt.ix['dT_het']]), 1))
            # jackknife leave-one-bin-out
            if do_jack:
                zj = []
                pb, pt = bb[1], bt[1]
                for i in range(sp.n):
                    m = np.ones(sp.n, bool); m[i] = False
                    rb = fit_model(Mb, mask=m, nrand=0, starts=[pb], max_nfev=400)
                    rt = fit_model(Mt, mask=m, nrand=0, starts=[pt], max_nfev=400)
                    zj.append(z_from_dchi2(rb[0] - rt[0])[0])
                zj = np.array(zj)
                d['jackknife'] = dict(n=int(len(zj)), z_min=round(float(zj.min()), 2), z_median=round(float(np.median(zj)), 2),
                                      frac_z_ge_2=round(float(np.mean(zj >= 2)), 3),
                                      most_influential_bin_um=round(float(sp.wl[int(np.argmin(zj))]), 3))
        tests[s] = d
    res['tests'] = tests
    # best biosignature-type test and its abiotic competitors
    bio = {k: v for k, v in tests.items() if k in BIO_TESTS and 'z' in v}
    abio = {k: v for k, v in tests.items() if k in ABIO_ALTS and 'z' in v}
    if bio:
        kb = max(bio, key=lambda k: bio[k]['dchi2'])
        ka = max(abio, key=lambda k: abio[k]['dchi2']) if abio else None
        res['best_bio_test'] = dict(species=kb, z=bio[kb]['z'], dchi2=bio[kb]['dchi2'],
                                    best_abiotic_alt=ka, alt_dchi2=abio[ka]['dchi2'] if ka else None,
                                    unique=bool(ka is None or bio[kb]['dchi2'] - abio[ka]['dchi2'] > 2.0))
    # 4) blind residual scan on baseline residuals (raw & inflated errors)
    r = sp.y - ymod_b
    res['blind_scan'] = blind_scan(sp, r, sp.e)
    res['blind_scan_inflated'] = blind_scan(sp, r, sp.e * infl)
    # 5) Photosynthetic Chemical Disequilibrium Index
    Z = lambda s: drops[s]['z'] if s in drops else tests.get(s, {}).get('z', 0.0)
    zbio = max([tests[s]['z'] for s in BIO_TESTS if s in tests and 'z' in tests[s] and s not in ('O3', 'N2O')] + [0])
    c1 = min(Z('CH4'), Z('CO2')) * (1.0 if Z('CO') < 2 else 0.5)
    c2 = min(Z('O3'), Z('CH4'))
    c3 = min(zbio, max(Z('CH4'), Z('CO2')))
    xco = bb[1][Mb.ix['x_CO']]; xch4 = bb[1][Mb.ix['x_CH4']]
    res['PCDI'] = dict(index=round(max(c1, c2, c3), 2), C1_CH4_CO2_noCO=round(c1, 2), C2_O3_CH4=round(c2, 2), C3_BVOC_plus_C=round(c3, 2),
                       H2O_z=Z('H2O'), log10_CO_over_CH4=round(float(xco - xch4), 2) if Z('CH4') >= 2 else None,
                       note='sigma-like score; CH4+CO2 without CO is NOT unique to biology in H2-rich sub-Neptunes')
    res['runtime_s'] = round(time.time() - t0, 1)
    res['_model'] = dict(wl=sp.wl.tolist(), y=sp.y.tolist(), e=sp.e.tolist(), seg=sp.seg.tolist(), base=ymod_b.tolist())
    return res

# ----------------------------------------------------------------------------------------------
def build_datasets(specs, wl, T, pp):
    """Individual datasets for every transmission spectrum + combined multi-instrument sets."""
    ds = []
    for s in specs:
        if s['kind'] != 'Transmission': continue
        m = (s['wl'] >= WMIN) & (s['wl'] <= WMAX)
        if m.sum() < 6: continue
        ds.append(('single', s['id'], s['planet'], [s]))
    by = {s['id']: s for s in specs}
    def find(planet, *pats):
        out = []
        for p in pats:
            c = [s for s in specs if s['planet'] == planet and re.search(p, s['id'] + ' ' + s['pipeline'] + ' ' + s['instrument'] + ' ' + s['reference'])]
            out += c[:1]
        return out
    combos = {
        'K2-18 b | Madhusudhan+2023 NIRISS+NIRSpec + Madhusudhan+2025 MIRI (JExoRES)': find('K2-18 b', r'5255_2', r'5255_1', r'5638_1'),
        'K2-18 b | Madhusudhan+2025 MIRI JExoRES': find('K2-18 b', r'5638_1'),
        'K2-18 b | Madhusudhan+2025 MIRI JexoPipe': find('K2-18 b', r'5638_2'),
        'K2-18 b | Schmidt+2025 exoTEDRF NIRISS O1+O2 + NRS1+NRS2': find('K2-18 b', r'S25-exoTEDRF.*O1', r'S25-exoTEDRF.*O2', r'S25-exoTEDRF.*NRS1', r'S25-exoTEDRF.*NRS2'),
        'K2-18 b | Schmidt+2025 FIREFLy NIRISS O1+O2 + NRS1+NRS2': find('K2-18 b', r'S25-FIREFLy.*O1', r'S25-FIREFLy.*O2', r'S25-FIREFLy.*NRS1', r'S25-FIREFLy.*NRS2'),
        'K2-18 b | Schmidt+2025 EurekaA NRS1+NRS2': find('K2-18 b', r'S25-EurekaA.*NRS1', r'S25-EurekaA.*NRS2'),
        'K2-18 b | Schmidt+2025 EurekaB NRS1+NRS2': find('K2-18 b', r'S25-EurekaB.*NRS1', r'S25-EurekaB.*NRS2'),
        'K2-18 b | Luque+2025 exoTEDRF NIRISS+NRS1+NRS2+MIRI': find('K2-18 b', r'L25-exoTEDRF:NIRISS', r'L25-exoTEDRF:NIRSpec_G395H_NRS1', r'L25-exoTEDRF:NIRSpec_G395H_NRS2', r'L25-exoTEDRF:MIRI'),
        'K2-18 b | Luque+2025 SPARTA NRS1+NRS2+MIRI (+exoTEDRF NIRISS)': find('K2-18 b', r'L25-exoTEDRF:NIRISS', r'L25-SPARTA:NIRSpec_G395H_NRS1', r'L25-SPARTA:NIRSpec_G395H_NRS2', r'L25-SPARTA:MIRI'),
        'K2-18 b | Luque+2025 Eureka NRS1+NRS2+MIRI (+exoTEDRF NIRISS)': find('K2-18 b', r'L25-exoTEDRF:NIRISS', r'L25-Eureka:NIRSpec_G395H_NRS1', r'L25-Eureka:NIRSpec_G395H_NRS2', r'L25-Eureka:MIRI'),
        'TOI-270 d | Benneke+2024 native NIRISS+NRS1+NRS2': find('TOI-270 d', r'B24-native:NIRISS', r'B24-native:NIRSpec_G395H_NRS1', r'B24-native:NIRSpec_G395H_NRS2'),
        'TOI-270 d | Felix+2025 NIRISS+NIRSpec (NEA)': find('TOI-270 d', r'5800_1', r'5800_2'),
        'TOI-270 d | Holmberg&Madhusudhan 2024 NIRSpec native (NEA)': find('TOI-270 d', r'5949_6'),
        'LHS 1140 b | Cadieux+2024 NIRISS + Damiano+2024 G235H+G395H': find('LHS 1140 b', r'5422_1', r'5435_1', r'5435_2'),
        'GJ 9827 d | Piaulet-Ghorayeb+2024 NIRISS + Roy+2023 WFC3': find('GJ 9827 d', r'5513_1', r'5263_1'),
        'TRAPPIST-1 e | Espinoza+2025 4 visits (Espinoza pipeline)': find('TRAPPIST-1 e', r'E25-Espinoza-v001', r'E25-Espinoza-v002', r'E25-Espinoza-v003', r'E25-Espinoza-v104'),
        'GJ 1214 b | Schlawin+2024 NIRSpec + Kempton+2023 MIRI': find('GJ 1214 b', r'5520_1', r'5145_2'),
        'WASP-39 b (control) | Rustamkulov+2023 PRISM + Powell+2024 MIRI': find('WASP-39 b', r'5087_1', r'5352_1'),
        'WASP-107 b (control) | NEA NIRCam/NIRSpec/MIRI': [],
    }
    for name, segs in combos.items():
        if len(segs) >= 1 and not (len(segs) == 1 and name.count('+') == 0 and 'MIRI' not in name and 'native' not in name):
            ds.append(('combined', name, segs[0]['planet'], segs))
    return ds


def run_one(args):
    kind, name, planet, segs, wl, T, pp, jack = args
    sp = Spec(name, planet, [(s['wl'], s['depth'], s['err']) for s in segs], wl, T, pp)
    if sp.n < 6: return None
    r = analyze_dataset(sp, do_jack=jack)
    r['dataset_kind'] = kind
    r['segments'] = [dict(id=s['id'], instrument=s['instrument'], pipeline=s['pipeline'], reference=s['reference'], source=s['source'])
                     for s in segs]
    return r


def analyze(n_jobs=28, only=None):
    from joblib import Parallel, delayed
    wl, T = load_templates()
    pp = planet_params()
    specs = gather_spectra()
    ds = build_datasets(specs, wl, T, pp)
    if only: ds = [d for d in ds if re.search(only, d[1] + ' ' + d[2])]
    print('datasets', len(ds), 'combined', sum(d[0] == 'combined' for d in ds))
    jobs = [(k, n, p, s, wl, T, pp, True) for k, n, p, s in ds]
    # big datasets first for load balance
    jobs.sort(key=lambda j: -sum(len(s['wl']) for s in j[3]))
    out = Parallel(n_jobs=n_jobs, verbose=5)(delayed(run_one)(j) for j in jobs)
    out = [o for o in out if o]
    tag = '' if not only else '_' + re.sub(r'\W+', '_', only)
    json.dump(out, open(os.path.join(D, f'analysis_raw{tag}.json'), 'w'))
    print('done', len(out))
    return out


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd == 'templates': build_templates()
    elif cmd == 'inventory': inventory()
    elif cmd == 'analyze': analyze(only=sys.argv[2] if len(sys.argv) > 2 else None)
