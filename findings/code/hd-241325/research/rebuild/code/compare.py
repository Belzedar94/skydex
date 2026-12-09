"""Compare blind fits (fits.csv) with gaiadr4.nss_two_body_orbit. Usage: python -I compare.py fits.csv gaia.csv out.csv"""
import csv
import sys
import numpy as np

mine = {r['source_id']: r for r in csv.DictReader(open(sys.argv[1]))}
gaia = {r['source_id']: r for r in csv.DictReader(open(sys.argv[2]))}
pairs = [('P', 'boot_P_std_inP', 'period', 'period_error'), ('a0', 'boot_a0_std_inP', 'semi_major_axis', 'semi_major_axis_error'),
         ('e', 'boot_e_std_inP', 'eccentricity', 'eccentricity_error'), ('inc', 'boot_inc_std_inP', 'inclination', 'inclination_error'),
         ('plx_orb', 'boot_plx_std', 'parallax', 'parallax_error')]
out = []
for sid, m in mine.items():
    g = gaia.get(sid)
    row = {'source_id': sid, 'role': m['role'], 'n_ccd_mine': m['N_ccd'], 'gaia_solution_type': g['solution_type'] if g else 'none',
           'gaia_n_good_obs_al': g['astrometric_n_good_obs_al'] if g else ''}
    for a, ae, b, be in pairs:
        x, sx = float(m[a]), float(m[ae]) if m[ae] not in ('', 'nan') else np.nan
        row[f'{a}_mine'] = f'{x:.5g}'
        row[f'{a}_mine_err'] = f'{sx:.3g}'
        if g:
            y, sy = float(g[b]), float(g[be]) if g[be] else np.nan
            row[f'{a}_gaia'] = f'{y:.5g}'
            row[f'{a}_gaia_err'] = f'{sy:.3g}'
            row[f'{a}_dsigma'] = f'{(x - y) / np.hypot(sx, sy):+.2f}'
    out.append(row)
keys = list(out[0].keys())
for r in out:
    for k in r:
        if k not in keys:
            keys.append(k)
with open(sys.argv[3], 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=keys)
    w.writeheader()
    w.writerows(out)
for r in out:
    print(r['source_id'], r['gaia_solution_type'], ' '.join(f"{a}:{r[f'{a}_mine']}/{r.get(f'{a}_gaia')} ({r.get(f'{a}_dsigma')})" for a in ['P', 'a0', 'e', 'inc', 'plx_orb']))
