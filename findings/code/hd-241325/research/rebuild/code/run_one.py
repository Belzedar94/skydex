"""Fit one source and bootstrap it. Usage: python -I run_one.py DATA(zip|xml) SOURCE_ID OUTDIR [NBOOT]
Writes OUTDIR/<sid>.json (fit + bootstrap summary), OUTDIR/<sid>_boot.csv, OUTDIR/<sid>_pgram.csv, OUTDIR/<sid>_transits.csv."""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eafit  # noqa: E402

path, sid, outdir = sys.argv[1], int(sys.argv[2]), sys.argv[3]
nboot = int(sys.argv[4]) if len(sys.argv) > 4 else 200
os.makedirs(outdir, exist_ok=True)
d = eafit.transits(eafit.read_rows(path, sid))
np.savetxt(os.path.join(outdir, f'{sid}_transits.csv'),
           np.column_stack([d['tid'], d['t'], d['sin'], d['cos'], d['pf'], d['w'], d['sig'], d['nccd']]),
           delimiter=',', header='transit_id,t_yr_rel_J2017.5,sin_theta,cos_theta,parallax_factor_al,w_mas,sigma_mas,n_ccd',
           fmt=['%d', '%.8f', '%.8f', '%.8f', '%.6f', '%.5f', '%.5f', '%d'], comments='')
res = eafit.fit_source(d)
Ps, dchi2 = res.pop('periodogram')
np.savetxt(os.path.join(outdir, f'{sid}_pgram.csv'), np.column_stack([Ps, dchi2]), delimiter=',',
           header='period_d,delta_chi2_vs_single_star', comments='', fmt='%.5f')
bs = eafit.bootstrap(d, res, nboot=nboot)
np.savetxt(os.path.join(outdir, f'{sid}_boot.csv'), bs, delimiter=',', header='P,a0,e,inc,plx', comments='', fmt='%.6f')
P = res['P']
within = np.abs(bs[:, 0] / P - 1) < 0.05
res.update(boot_n=len(bs), boot_frac_P_within5pct=float(within.mean()),
           boot_P_med=float(np.median(bs[:, 0])), boot_P_p16=float(np.percentile(bs[:, 0], 16)),
           boot_P_p84=float(np.percentile(bs[:, 0], 84)),
           boot_a0_med=float(np.median(bs[:, 1])), boot_a0_std=float(np.std(bs[:, 1])),
           boot_a0_std_inP=float(np.std(bs[within, 1])) if within.sum() > 2 else np.nan,
           boot_e_std_inP=float(np.std(bs[within, 2])) if within.sum() > 2 else np.nan,
           boot_inc_std_inP=float(np.std(bs[within, 3])) if within.sum() > 2 else np.nan,
           boot_P_std_inP=float(np.std(bs[within, 0])) if within.sum() > 2 else np.nan,
           boot_plx_std=float(np.std(bs[:, 4])),
           meta=d['meta'], source_id=sid)
res['peaks'] = [[float(a), float(b)] for a, b in res['peaks']]
with open(os.path.join(outdir, f'{sid}.json'), 'w') as f:
    json.dump({k: (float(v) if isinstance(v, (np.floating, np.integer)) else v) for k, v in res.items()}, f, indent=1)
print(sid, 'P_boot_within5%:', res['boot_frac_P_within5pct'], 'a0 std(inP):', res['boot_a0_std_inP'])
