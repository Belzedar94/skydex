"""lc42467_csv.py: Lichtkurve 1043_42467 als CSV mit Fehlern pro Punkt.
Eingabe: det_1043x_<filt>.parquet (aus fetch.py 1043 <filt> '' 294.77,294.83,46.36,46.40 1043x ; var.py 1043x <filt>)
Ausgabe: lc_1043_42467.csv (je Filter und Beobachtungsblock: Kernapertur r=0,4", aper04_flux, Nullpunkt je Katalog wie var.py)."""
import pandas as pd, numpy as np, sys
ra, dec = 294.79814, 46.38084
F = ['f062','f087','f106','f129','f146','f158','f184','f213']
out = sys.argv[1] if len(sys.argv) > 1 else 'lc_1043_42467.csv'
rows = []
for f in F:
    D = pd.read_parquet(f'det_1043x_{f}.parquet', columns=['ra','dec','t','fn','fne','visit','det','image_flags'])
    d = np.hypot((D.ra-ra)*np.cos(np.radians(dec)), D.dec-dec)*3600; S = D[d < 0.15].copy()
    S['day'] = np.floor(S.t*4)/4
    for day, g in S.groupby('day'):
        n = len(g); fl = g.fn.median()
        e_emp = g.fn.std()/np.sqrt(n) if n > 1 else np.nan          # Streuung der Einzelbelichtungen
        e_cat = np.sqrt((g.fne**2).sum())/n                          # Katalogfehler, fortgepflanzt
        e = np.nanmax([e_emp, e_cat])                                # konservativ: groesserer Wert
        rows.append(dict(filter=f.upper(), mjd=round(g.t.mean(), 4), datum_utc=str(pd.Timestamp('1858-11-17')+pd.Timedelta(days=g.t.mean()))[:16],
                         n_belichtungen=n, detektoren=','.join(sorted(set(g.det.astype(str)))), fluss_uJy=fl/1000, fehler_uJy=e/1000,
                         fehler_streuung_uJy=e_emp/1000, fehler_katalog_uJy=e_cat/1000, image_flags_gesetzt=int((g.image_flags != 0).sum())))
R = pd.DataFrame(rows)
ref = R.groupby('filter').fluss_uJy.transform('median')
R['dmag_rel_median'] = -2.5*np.log10(R.fluss_uJy/ref); R['dmag_fehler'] = 1.0857*R.fehler_uJy/R.fluss_uJy
R['mag_AB'] = -2.5*np.log10(R.fluss_uJy*1e-6/3631)
R.round(dict(fluss_uJy=4, fehler_uJy=4, fehler_streuung_uJy=4, fehler_katalog_uJy=4, dmag_rel_median=3, dmag_fehler=3, mag_AB=3)).to_csv(out, index=False)
print(R.groupby('filter').size().to_dict()); print(R[R['filter']=='F062'].to_string())
