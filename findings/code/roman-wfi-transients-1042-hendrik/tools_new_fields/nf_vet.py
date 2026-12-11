"""Scripted vetting of light curves from nf_lc.py.
Per exposure: d = flux - median(flux of the same slot over all epochs), S/N = d/err (aperture r=3, uJy aperture-corrected;
err includes 3 % of the slot median flux for the flux-scale uncertainty).
Group = (epoch, filter). A group is 'significant' if one exposure has |S/N| >= 5. It is 'consistent' if it has >= 2 exposures
without bad pixels nearby, chi2/dof of the amplitudes around their weighted mean < 5 and a combined S/N of the mean >= 5
(the same sky source must show the same change in every pointing minutes apart; this is also the halving test).
Verdicts:
  kandidat          consistent groups in >= 2 filters or >= 2 epochs, and more consistent than inconsistent significant groups
  unbestaetigt      exactly one consistent group (one filter, one epoch): no independent confirmation
  inkonsistent      significant groups exist but none consistent -> detector artefact (persistence, particle hits, ...)
  keine_aenderung   no exposure with |S/N| >= 5 at the position (cluster came from residuals around bright sources)
usage: nf_vet.py lcdir out.json name [name ...]"""
import sys, json
import numpy as np, pandas as pd

APCOR = {'f062': 0.73, 'f146': 0.65, 'f184': 0.64}
SYS = 0.03
LCD, OUTF, names = sys.argv[1], sys.argv[2], sys.argv[3:]
res = {}
for name in names:
    d = json.load(open(f'{LCD}/{name}.json')); M = pd.DataFrame(d['meas'])
    if len(M) == 0:
        res[name] = dict(verdict='keine_abdeckung'); continue
    M['ujy'] = 10 ** (-0.4 * (M.zp - 23.9)) * M.flux_direct / M.filt.map(APCOR)
    M['eujy'] = 10 ** (-0.4 * (M.zp - 23.9)) * M.err / M.filt.map(APCOR)
    M = M[~M.bad_near].copy()
    med = M.groupby('slot').ujy.transform('median')
    M['eujy'] = np.hypot(M.eujy, SYS * med.abs())   # flux-scale uncertainty between epochs (star-based scaling)
    M['d'] = M.ujy - med; M['snr'] = M.d / M.eujy
    groups = []
    for (ep, f), g in M.groupby(['ep', 'filt']):
        if g.snr.abs().max() < 5: continue
        w = 1 / g.eujy ** 2; mu = float((w * g.d).sum() / w.sum())
        chi = float(((g.d - mu) ** 2 * w).sum() / max(len(g) - 1, 1))
        cons = len(g) >= 2 and chi < 5 and abs(mu) * np.sqrt(w.sum()) >= 5
        groups.append(dict(ep=int(ep), filt=f, date=g.start.iloc[0][:10], n=int(len(g)), mean_ujy=round(mu, 2), chi2dof=round(chi, 1),
                           consistent=bool(cons), vals=[[int(p), round(float(x), 2), round(float(s), 1)] for p, x, s in zip(g.ptg, g.d, g.snr)]))
    C = [g for g in groups if g['consistent']]; I = [g for g in groups if not g['consistent'] and g['n'] >= 2]   # single-exposure groups: no test possible, ignored
    if not groups: v = 'keine_aenderung'
    elif not C: v = 'inkonsistent'
    elif (len({g['filt'] for g in C}) >= 2 or len({g['ep'] for g in C}) >= 2) and len(C) > len(I): v = 'kandidat'
    elif len(C) == 1 and not I: v = 'unbestaetigt'
    else: v = 'gemischt'
    res[name] = dict(ra=d['cand']['ra'], dec=d['cand']['dec'], verdict=v, n_exp=int(len(M)), groups=groups)
    print(f"{name} {d['cand']['ra']:.6f} {d['cand']['dec']:+.6f} {v:16s} cons={[(g['ep'], g['filt'], g['mean_ujy']) for g in C]} "
          f"incons={[(g['ep'], g['filt'], [x[1] for x in g['vals']]) for g in I]}")
json.dump(res, open(OUTF, 'w'), indent=1)
