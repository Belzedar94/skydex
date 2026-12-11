"""Light-curve summary for vetting: per object, filter and epoch the difference flux of every covering exposure
relative to the slot median over all epochs (uJy, aperture-corrected) and its S/N.
A real sky source must show the same change in all exposures of the same filter and epoch (pointings minutes apart).
usage: nf_summ.py lcdir name [name ...]  -> prints table, writes lcdir/{name}_summ.json"""
import sys, json
import numpy as np, pandas as pd

APCOR = {'f062': 0.73, 'f146': 0.65, 'f184': 0.64}
LCD = sys.argv[1]
for name in sys.argv[2:]:
    d = json.load(open(f'{LCD}/{name}.json')); M = pd.DataFrame(d['meas'])
    if len(M) == 0:
        print(name, 'no coverage'); continue
    M = M[~M.bad_near].copy()
    M['ujy'] = 10 ** (-0.4 * (M.zp - 23.9)) * M.flux_direct / M.filt.map(APCOR)
    M['eujy'] = 10 ** (-0.4 * (M.zp - 23.9)) * M.err / M.filt.map(APCOR)
    M['d'] = M.ujy - M.groupby('slot').ujy.transform('median')
    M['snr'] = M.d / M.eujy
    out = {}
    T = M.groupby(['filt', 'ep']).ujy.agg(['mean', 'std', 'size']).round(2).unstack(0)
    print(T.to_string())
    out['abs'] = {f'{ep}|{f}': [float(M[(M.ep == ep) & (M.filt == f)].ujy.mean()), float(M[(M.ep == ep) & (M.filt == f)].ujy.std() if ((M.ep == ep) & (M.filt == f)).sum() > 1 else 0), int(((M.ep == ep) & (M.filt == f)).sum())]
                  for (f, ep) in M.groupby(['filt', 'ep']).groups}
    print(f"== {name} {d['cand']['ra']:.6f} {d['cand']['dec']:+.6f}  ref-level(median uJy per filt):",
          {f: round(float(g.ujy.median()), 2) for f, g in M.groupby('filt')})
    for (ep, f), g in M.groupby(['ep', 'filt']):
        s = ' '.join(f"{r.d:+6.2f}({r.snr:+5.1f})p{r.ptg:02d}" for r in g.itertuples())
        print(f'  ep{ep} {g.start.iloc[0][:13]} {f}: {s}')
        out[f'{ep}|{f}'] = [[float(r.d), float(r.snr), int(r.ptg)] for r in g.itertuples()]
    json.dump(out, open(f'{LCD}/{name}_summ.json', 'w'))
