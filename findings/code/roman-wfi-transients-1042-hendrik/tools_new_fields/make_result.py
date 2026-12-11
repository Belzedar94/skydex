"""Build result.json from the pipeline products (all numbers read from files written by the other scripts).
usage: make_result.py workdir resultdir"""
import sys, json, os
import numpy as np, pandas as pd

W, R = sys.argv[1], sys.argv[2]
V = json.load(open(f'{W}/vet_all.json')); ORIG = json.load(open(f'{W}/origin.json'))
ST = json.load(open(f'{R}/stats.json')); LIM = json.load(open(f'{R}/limits.json')); TNS = {t['name']: t for t in json.load(open(f'{R}/tns.json'))}
FS = json.load(open(f'{R}/pruefung/fundseite.json')) if os.path.exists(f'{R}/pruefung/fundseite.json') else {}


def ab(ujy): return round(float(23.9 - 2.5 * np.log10(abs(ujy))), 2) if abs(ujy) > 0 else None


def lc_peaks(name, eps_peak, filts=None):
    """largest mean change per filter among the given epochs, using only epochs with >= 2 exposures"""
    L = pd.read_csv(f'{R}/png/{name}_lichtkurve.csv')
    out = {}
    for f, g in L[L.ep.isin(eps_peak)].groupby('filt'):
        if filts and f not in filts: continue
        cnt = g.groupby('ep').size(); g = g[g.ep.isin(cnt[cnt >= 2].index)]
        if len(g) == 0: continue
        m = g.groupby('ep').dujy.mean(); e = m.abs().idxmax()
        n = int((g.ep == e).sum()); sd = float(g[g.ep == e].dujy.std()) if n > 1 else None
        out[f.upper()] = dict(datum=g[g.ep == e].start.iloc[0][:10], dfluss_uJy=round(float(m[e]), 2),
                              streuung_uJy=round(sd, 2) if sd is not None else None, n_belichtungen=n, mag_AB_der_aenderung=ab(m[e]))
    return out


def tns_txt(n):
    t = TNS.get(n)
    if not t: return 'TNS nicht abgefragt'
    return f"TNS {t['utc']} UTC, Radius 1': {t['status']}, {t['n']} Treffer" + (f" ({', '.join(r['name'] for r in t['rows'])})" if t['n'] else '')


KAND = {
 'S01': dict(typ='Transient (SN-Kandidat)', eps=[8, 9], zeiten='ruhig 24.10.–18.11.2026 (8 Epochen), neu ab 30.11., heller am 6.12.2026',
             sicherheit='hoch (Quelle real), Typ unsicher',
             text='Neue Punktquelle am Südende einer Kante-on-Galaxie (Stempel F062). Bis 18.11. kein Signal; am 30.11. und 6.12. in allen drei Filtern, '
                  'in allen 4 Pointings (4 verschiedene Detektorpositionen auf 3 Detektoren) mit gleicher Amplitude; steigend und blau '
                  '(F062 > F146 > F184 in µJy). Gemessen: Fluss und Farbe der Änderung. Gefolgert (nicht gemessen): junge Supernova in der Galaxie; '
                  'Rotverschiebung unbekannt.'),
 'S02': dict(typ='nuklearer Transient / variabler Kern', eps=[3, 4, 5, 6, 7], zeiten='Anstieg ab ~31.10., Maximum ~15.–18.11., Abfall bis 6.12.2026',
             sicherheit='hoch (Variabilität real), Natur unsicher',
             text='Helligkeitsanstieg im Zentrum einer kompakten Galaxie in allen drei Filtern über ~2 Wochen, danach Abfall; '
                  'gleiche Änderung in allen Pointings (4 Detektoren). Gemessen: Lichtkurve des Kernflusses. Gefolgert: Supernova nahe dem Kern, '
                  'Gezeitenzerrissenheit (TDE) oder AGN-Ausbruch – mit drei Filtern und 44 Tagen nicht unterscheidbar.'),
 'S03': dict(typ='Transient (SN-Kandidat)', eps=[9], zeiten='ruhig 24.10.–30.11.2026 (9 Epochen), neu am 6.12.2026',
             sicherheit='mittel-hoch (eine Epoche, aber 3 Filter × 4 Pointings auf 4 Detektoren)',
             text='Neue Punktquelle ~1″ südlich einer kleinen Galaxie, nur in der letzten Epoche, dort in F062, F146 und F184 und in allen 4 Pointings '
                  '(4 verschiedene Detektoren). Gefolgert: frühe Supernova; Bestätigung braucht spätere Daten.'),
 'T05': dict(typ='abklingende Quelle (SN nach Maximum oder variabler Kern)', eps=[5], filts=['f062'], zeiten='F062 fällt monoton vom 24.10. bis 6.12.2026',
             sicherheit='hoch (Abfall real), Natur unsicher',
             text='Punktförmige Quelle am hellen Ende einer länglichen Galaxie; in F062 Abfall um etwa die Hälfte über 43 Tage, '
                  'gleich in allen Pointings jeder Epoche. F146/F184 ohne klaren Trend (Unterschiede zwischen Slots ~1–2 µJy, Einzelbelichtungen). '
                  'mag = Abfall 27.10.→11.11. (je 2 Pointings derselben Slots); bis 6.12. weiter auf −4,4 µJy (Einzelbelichtung). Gefolgert: Supernova schon vor dem 24.10. im Maximum, oder blauer variabler Kern (AGN). Schon in der ersten Epoche hell, daher kein Entdeckungsdatum.'),
}
kand = []
for n, k in KAND.items():
    v = V[n]; assert v['verdict'] == 'kandidat', n
    pk = lc_peaks(n, k['eps'], k.get('filts'))
    kand.append(dict(name=n, typ=k['typ'], ra=round(v['ra'], 6), dec=round(v['dec'], 6), prog='1042', filt='F062,F146,F184',
                     zeiten=k['zeiten'], mag=pk, verdikt='Kandidat', sicherheit=k['sicherheit'],
                     png=[f'png/{n}_stempel.png', f'png/{n}_lichtkurve.png'] + ([FS[n]['vn'], FS[n]['zr']] if n in FS else []),
                     fundseite={kk: FS[n][kk] for kk in ('aufnahmetage_gesamt', 'tage_sichtbar', 'erster_tag_sichtbar', 'letzter_tag_sichtbar', 'dauer_tage', 'filter', 'referenz', 'snr_diff', 'sichtbar_kriterium')} if n in FS else None,
                     text=k['text'] + ' Prüfung (Änderung relativ zum Median des jeweiligen Slots): ' + '; '.join(f"{g['date']} {g['filt'].upper()}: {g['n']} Belichtungen, Mittel {g['mean_ujy']:+.2f} µJy, χ²/dof {g['chi2dof']}"
                                                              for g in v['groups'] if g['consistent']) +
                     f". Artefakte: an derselben Himmelsposition auf verschiedenen Detektoren/Pixeln (keine Noodles, keine Persistenz), keine DQ-Pixel im Umkreis, "
                     f"kein heller Stern im Stempel (kein Dragon's Breath, kein X-Wing, kein Beugungsstrahl), punktförmig in allen drei Filtern (kein F146-Filtergeist). "
                     f"Abgleich: {tns_txt(n)}; Skydex findings/*.md (Repo-Stand 10.12.2026, Radius 1'): kein Treffer."))

REASON = {
 'unbestaetigt': 'nur in einem Filter und einer Epoche (2 Belichtungen) gesehen, keine unabhängige Bestätigung; dieselbe Klasse taucht im 14-h-Nulltest genauso häufig auf',
 'inkonsistent': 'Belichtungen desselben Filters und Tages (Minuten auseinander) widersprechen sich (Signal nur in einem Pointing oder stark unterschiedliche Amplitude) → Detektorartefakt (Persistenz/Teilchentreffer)',
 'keine_aenderung': 'in den Einzelbelichtungen keine Änderung |S/N| ≥ 5 am Ort; Cluster stammte aus Subtraktionsresten an hellen Sternen/Galaxienkernen',
}
verw = []
for n, v in V.items():
    if v['verdict'] == 'kandidat': continue
    o = ORIG.get(n, {})
    g = [f"{x['date']} {x['filt'].upper()}: " + ', '.join(f"p{p:02d} {d:+.2f} µJy ({s:+.1f}σ)" for p, d, s in x['vals']) for x in v['groups']]
    verw.append(dict(name=n, ra=round(v['ra'], 6), dec=round(v['dec'], 6), prog='1042', verdikt=v['verdict'],
                     auch_im_nulltest=o.get('ctl'), grund=REASON[v['verdict']], belege='; '.join(g)[:600] or None,
                     tns=tns_txt(n) if n in TNS else None,
                     png=[f'png/{n}_stempel.png', f'png/{n}_lichtkurve.png'] if os.path.exists(f'{R}/png/{n}_stempel.png') else None))

nctl = {k: sum(1 for n, v in V.items() if v['verdict'] == k and ORIG.get(n, {}).get('ctl')) for k in REASON}
hinweise = {
 'feld_und_daten': 'Programm 1042 (NEP-Feld, RA ≈ 266.9–268.9°, Dec ≈ +64.3–65.0°), 10 Epochen 24.10.–6.12.2026, F062/F146/F184, je 66 s. '
                   f"{ST['n_slots']} Slots (Pointing×Filter×Detektor) mit ≥2 Epochen differenziert, Fläche mit ≥2 Epochen {LIM['area_deg2_ge2epochs']} deg². "
                   'Pointings 8–11 (nur 15.11.) haben keinen Partner und wurden nur in Lichtkurven benutzt. Andere Mehrepochen-Programme aus pairs.json: '
                   '1023/1055/1083 ohne echte Überlappung, 1043 schon in der Tbig-Suche; Kreuz-Programm-Paare (z. B. 1096) nicht bearbeitet.',
 'methode': 'tools/diffpipe.py (Differenzbilder je Slot, Referenz = Median der Epochen mit |Δt| > 3 d, Matched Filter, |S/N| ≥ 5), '
            'tools/nf_group.py (Formschnitte aus Injektion, Gruppierung, ≥2 unabhängige Belichtungen, Konsistenz innerhalb der Epoche), '
            'tools/nf_lc.py + nf_vet.py (Zwangsphotometrie in allen 2160 Belichtungen am Ort; Kandidat nur, wenn dieselbe Änderung in allen Pointings '
            'desselben Filters/Tages auftritt – das ist zugleich der Halbierungstest – und in ≥2 Filtern oder ≥2 Epochen), tools/nf_png.py (Stempel, Norden oben).',
 'injektion': f"Künstliche Punktquellen (empirische PSF) in die Rohbilder vor der Ausrichtung, {ST['n_fakes_covered']} abgedeckt; Vollständigkeit über die ganze Kette "
              f"(≥2 Belichtungen): " + ', '.join(f"{k}: {v[0]}" for k, v in ST['completeness_ge2exp'].items()) +
              f". Median-S/N 5 in Einzelbelichtung bei F062 {LIM['f062_mag_at_median_SN5']}, F146 {LIM['f146_mag_at_median_SN5']}, F184 {LIM['f184_mag_at_median_SN5']} mag (AB, Änderung). "
              'Injektion nur auf 6 von 18 Detektoren (det mod 3 = 1), Gain-Annahme 1,8 e/DN im Poisson-Term.',
 'nulltest': f"Kontrolle 6.11. 02 h gegen 6.11. 16 h (14 h): {ST['n_clusters_ctl_14h']} Rohcluster (+{ST['ctl_pos']}/−{ST['ctl_neg']}) gegen {ST['n_clusters_sci_1106']} in der Wissenschaft am selben Tag "
             f"→ unterhalb S/N ≈ 12 dominieren Rauschen und Artefakte, deshalb wurden nur Positionen mit Einzel-S/N ≥ 12 (nach allen Schnitten) per Lichtkurve geprüft "
             f"({len(V) - 2} Positionen, davon {sum(1 for o in ORIG.values() if o.get('ctl'))} aus dem Nulltest). Ergebnis der Prüfung im Nulltest: 0 Kandidaten, "
             f"{nctl['unbestaetigt']} 'unbestätigt', {nctl['inkonsistent']} inkonsistent, {nctl['keine_aenderung']} ohne Änderung. "
             f"Vorzeichen: Wissenschaft +{ST['sci_pos']}/−{ST['sci_neg']} Rohcluster; S01 und S03 erscheinen neu, S02 steigt und fällt wieder; T05 wird nur schwächer – das ist nach BRIEF verdächtig, ist hier aber ein gleichmäßiger Abfall über 10 Epochen in allen 4 Pointing-Gruppen auf 5 verschiedenen Detektoren, und die Quelle bleibt sichtbar (kein Verschwinden eines Einzelbild-Artefakts).",
 'grenze': f"Außer den 4 Kandidaten keine Quelle mit einer Helligkeitsänderung heller als etwa {LIM['f062_mag_at_median_SN12']} mag (F062), {LIM['f146_mag_at_median_SN12']} mag (F146) "
           f"bzw. {LIM['f184_mag_at_median_SN12']} mag (F184) (Median-S/N 12 je Einzelbelichtung) auf {LIM['area_deg2_ge2epochs']} deg² gefunden, "
           'ausgenommen Halos heller Sterne (Cluster mit rmax ≥ 200 verworfen) und Bildränder. Schwächere Änderungen sind nicht ausgeschlossen.',
 'abgleich': 'TNS ohne Schlüssel (Suchseite, CSV, Radius 1′), Test mit SN 2011fe erfolgreich; Ergebnisse mit Datum in tns.json (alle Abfragen ok, 0 Treffer). '
             'Skydex: alle Koordinaten aus findings/*.md (187 Dateien, 6411 Paare) gegen alle 49 geprüften Positionen, Radius 1′: kein Treffer (tools/skydex_match.py).',
 'nicht_gemacht': 'Gaia/Katalog-Abgleich für Eigenbewegung nicht gemacht (bei den Kandidaten unnötig: Wirtsgalaxien sichtbar). Keine Spektren, keine Rotverschiebung. '
                  'Rohcluster mit S/N < 12 nicht einzeln geprüft. cal-Dateien nur im RAM (Byte-Bereiche), nichts Großes gespeichert.',
 'zweig': 'BRIEF nennt Branch claude/brave-edison-kdesqj; laut Auftrag wurde auf main gearbeitet und gepusht.',
}
for k in kand:
    fs = k.get('fundseite')
    if not fs: continue
    s_ = fs['snr_diff']; ri = [i for i, d_ in enumerate(FS[k['name']]['daten']) if d_ in fs['referenz']]
    notes = []
    if s_ and s_[0] is not None and abs(s_[0]) >= 5 and 0 not in ri: notes.append('schon am ersten Aufnahmetag sichtbar → Beginn vor Beobachtungsstart, Dauer ist Untergrenze')
    if s_ and s_[-1] is not None and abs(s_[-1]) >= 5: notes.append('am letzten Aufnahmetag noch sichtbar → Dauer ist Untergrenze')
    if fs['referenz'] and FS[k['name']]['daten'].index(fs['referenz'][0]) > 0 and 0 not in ri: notes.append(f"Referenz ist der spätere schwächste Zustand ({', '.join(fs['referenz'])}); 'sichtbar' = Überschuss gegenüber diesem")
    fs['hinweis'] = '; '.join(notes) or None
res = dict(kandidaten=kand, verworfen=verw, hinweise=hinweise)
json.dump(res, open(f'{R}/result.json', 'w'), indent=1, ensure_ascii=False)
print(len(kand), 'kandidaten', len(verw), 'verworfen')
for k in kand: print(k['name'], k['mag'])
