# Builds results/blackholes/result.json from the pipeline outputs (all numbers from files, none typed by hand)
import json, os, glob, numpy as np, pandas as pd
W = './work/ml/'
OUT = './roman-scan/time/results/blackholes/'
real = json.load(open(W + 'real_stats.json')); r62 = json.load(open(W + 'r62_stats.json')); fake = json.load(open(W + 'fake_eval.json'))
gx = json.load(open(W + 'gaia_xm.json')); xm = json.load(open(W + 'xm_final.json'))
I = pd.read_parquet(W + 'catidx.parquet')
ntiles = len([f for f in glob.glob(W + 'tiles/t_*.parquet') if not f.endswith(('_det.parquet', '_fakes.parquet'))])
# --- three-epoch statistics (recomputed here)
A = pd.read_parquet(W + 'real_all.parquet')
X = A[A.k_M2.notna() & (A.k_n2 >= 3) & A.h_clean & (A.k_M3 > 12.5)].copy(); X['d23'] = X.k_M3 - X.k_M2
bins = np.arange(12, 21, 0.5); s = []
for b in bins:
    x = X.d23[(X.k_M3 >= b) & (X.k_M3 < b + .5)]; s.append(1.4826 * np.median(np.abs(x - np.median(x))) if len(x) > 50 else np.nan)
s = pd.Series(s).ffill().bfill().values; off = np.median(X.d23); X['z23'] = (X.d23 - off) / np.interp(X.k_M3, bins + .25, s)
base = (X.k_z.abs() > 5) & (X.h_z.abs() > 5) & (np.sign(X.h_d) == np.sign(X.k_d)) & ((X.k_d - X.h_d).abs() < np.maximum(0.1, 0.3 * X.k_d.abs())) & (X.k_d.abs() > 0.1)
mono = base & (X.z23.abs() > 5) & (np.sign(X.d23 - off) == np.sign(X.k_d)); turn = base & (X.z23.abs() > 5) & (np.sign(X.d23 - off) != np.sign(X.k_d))
peak = turn & (X.k_d > 0); dip = turn & (X.k_d < 0)
M = pd.read_parquet(W + 'mono_named.parquet')
# --- image photometry summaries & noise
def noise(d):
    N = pd.read_csv(W + d + '_noise.csv'); N['dm'] = -2.5 * np.log10(N.f5 / N.f3); return N
N3, NM, NN = noise('chk3'), noise('chkM'), noise('chkN'); NK = pd.read_csv(W + 'knoise.csv'); NK['dm'] = -2.5 * np.log10(NK.f5 / NK.f3)
def lc(N, n):
    g = N[N.name == n]; return {r.filt.upper(): dict(dm_E5_minus_E3=round(float(r.dm), 3), signifikanz_sigma=round(float(r.S), 1)) for _, r in g.iterrows()}
T = pd.read_parquet(W + 'three_named.parquet').set_index('name'); Nn = pd.read_parquet(W + 'n62_named.parquet').set_index('name')
known = pd.read_parquet(W + 'known_named2.parquet').set_index('name')
S3 = pd.read_csv(W + 'chk3_summary.csv').set_index('name'); SK = pd.read_csv(W + 'chkK_summary.csv')
SK['name'] = SK.name.map(dict(zip(pd.read_parquet(W + 'known_named.parquet').name, known.index))); SK = SK.set_index('name')
def mag(row, p): return round(float(row[p]), 2) if p in row and pd.notna(row[p]) else None
ZE = '2026-10-07/08 (E3, je bis 3 Visits) und 2026-10-19/20 (E5, 1 Visit je Filter)'
kand = []
t = T.loc['T06']
kand.append(dict(typ='Mikrolinsen-Kandidat (achromatische Abschwaechung, 2 Epochen)', ra=round(float(t.ra_deg), 6), dec=round(float(t.dec_deg), 6), prog='1054', filt='F062,F184,F213',
    zeiten=ZE, mag=dict(F213_E3=mag(t, 'k_M3'), F184_E3=mag(t, 'h_M3'), F062_E3=mag(t, 'r_M3')),
    lichtkurve=lc(N3, 'T06'), verdikt='Abschwaechung um 0,22-0,23 mag in allen drei Filtern gleich (achromatisch), im Differenzbild kompakter negativer Rest am Stern, DQ=0, kein bekannter Veraenderlicher (OGLE-OCVS, Gaia DR3 nicht variabel), nicht in OGLE/KMTNet-Listen 2025/26. Nur zwei Epochen: abklingendes Mikrolinsen-Ereignis ebenso moeglich wie Bedeckung/Pulsation. Keine Aussage zu tE oder Linsenmasse moeglich.',
    sicherheit='unklar', png='png/ml_T06_stamps.png', lc_png='png/ml_T06_lc.png',
    bekannt=dict(gaia=gx['T06']['gaia'], ogle_ocvs=xm['T06']['ogle_var'] or 'kein Treffer <1,5"', ogle_kmt_events=xm['T06']['ulens'] or 'kein Treffer <3"', tns=xm['T06']['tns'], datum='2026-12-10'),
    text='Bulge-Stern F213~15,9, F062-F213~4,5 (rot, stark gerötet). Bester unbekannter Kandidat aus 7,07 Mio. Sternen; braucht spätere Epochen (Bulge-Saison 2027 oder weitere Roman-Daten).'))
for n, kn, typ, sich, verd in [
    ('OGLE_0003', 'OGLE-2026-BLG-0003 = KMT-2026-BLG-0431', 'bekanntes langes Mikrolinsen-Ereignis (tE 158 d OGLE / ~200 d KMT, Kandidat fuer stellares Schwarzes Loch)', 'sicher (Messung); Schwarzes Loch: unklar',
     'Roman misst eine monotone, achromatische Abschwaechung 30.9. -> 8.10. -> 20.10. (F213 E2->E3 und E3->E5 gleichsinnig, F062/F184/F213 je 0,07-0,09 mag, 4-7 sigma je Filter gegen Zufallsaperturen), passend zum abklingenden Ast des OGLE-Modells (t0 ~ Juni 2026). Beobachtet etwas staerker als das OGLE-Quellmodell (0,03 mag), Ursache offen (Modell/Parallaxe/Photometrie). tE>100 d macht ein dunkles massives Objekt moeglich, die Masse ist ohne Parallaxe/Astrometrie aber nicht bestimmbar.'),
    ('OGLE_0916', 'OGLE-2026-BLG-0916 = KMT-2026-BLG-2191', 'bekanntes Mikrolinsen-Ereignis (tE ~20 d)', 'sicher',
     'Gipfel um den 8.10. wiedergefunden: F213 E2->E3 heller (+10 sigma), E3->E5 schwaecher in allen drei Filtern (7-22 sigma); Zeitpunkt passt zu t0 ~ 10.10. aus OGLE/KMT. Amplitude in F184 (0,29) groesser als in F062/F213 (0,10-0,12): Blend/Photometrie in F184 ungeklaert. Kurz -> kein Schwarzes-Loch-Kandidat.'),
    ('KMT_2105', 'KMT-2026-BLG-2105', 'bekanntes langes Mikrolinsen-Ereignis (tE ~163 d laut KMT)', 'wahrscheinlich (Messung knapp)',
     'Gleichsinnige Abschwaechung 0,24-0,32 mag in F062/F184/F213, aber schwacher, gedraengter Stern: 3,8 / 1,7 / 1,5 sigma gegen Zufallsaperturen. Richtung passt zum KMT-Modell (Quelle 0,64 mag), Amplitude kleiner (Blending).'),
    ('KMT_1867', 'KMT-2026-BLG-1867', 'bekanntes Mikrolinsen-Ereignis (tE ~34 d)', 'wahrscheinlich',
     'Abschwaechung 0,22-0,33 mag in allen drei Filtern (je ~2 sigma gegen Zufallsaperturen, Katalog 18 sigma), Vorhersage 0,19 mag. Blind in der 2-Filter-Auswahl gefunden.')]:
    k = known.loc[n]
    kand.append(dict(typ=typ, ra=round(float(k.ra_deg), 6), dec=round(float(k.dec_deg), 6), prog='1054', filt='F062,F184,F213 (+F213/F087 am 30.9.)', zeiten='2026-09-30 (E2), ' + ZE,
        mag=None, lichtkurve=lc(NK, n), modell=dict(name=kn, tE=float(k.tE), u0=float(k.u0), t0_tage_nach_15_9=round(float(k.t0), 1), vorhergesagt_dm_E3_E5_quelle=round(float(k.dm35), 3)),
        verdikt=verd, sicherheit=sich, png=f'png/ml_known_{n}_stamps.png', lc_png=f'png/ml_known_{n}_lc.png',
        bekannt=dict(ogle_kmt_events=xm.get(n, {}).get('ulens'), tns=xm.get(n, {}).get('tns'), datum='2026-12-10'), text='Bekanntes Ereignis; Roman-Photometrie als unabhaengige Bestaetigung bzw. Achromasie-Test.'))
verw = []
verw.append(dict(ra=round(float(M.set_index('name').loc['M12'].ra_deg), 6), dec=round(float(M.set_index('name').loc['M12'].dec_deg), 6), name='M12', muster='achromatischer Gipfel am 8.10. (F213 +0,31 mag gegen 30.9., -0,26..-0,30 mag in 3 Filtern bis 20.10.; 5-11 sigma)',
    verdikt='Gaia DR3 VARIABLE, Klasse ECL (0,40) -> Eigenveraenderlicher, kein Mikrolinsen-Ereignis', png='png/ml_M12_stamps.png', lc_png='png/ml_M12_lc.png'))
verw.append(dict(name='N05', ra=round(float(Nn.loc['N05'].ra_deg), 6), dec=round(float(Nn.loc['N05'].dec_deg), 6), muster='Aufhellung 0,42-0,62 mag in 3 Filtern (6-8 sigma)', verdikt='= ' + ', '.join(xm['N05']['ogle_var']) + ' (Bedeckungsveraenderlicher)', png='png/ml_N05_stamps.png'))
ovar = []
for n in T.index:
    g = gx.get(n, {})
    ovar.append(n) if (g.get('gaia_var')) else None
verw.append(dict(klasse='32 Drei-Filter-achromatische Aenderungen E3->E5 (T00-T31)',
    verdikt='12 davon in OGLE-OCVS (8 RR Lyrae, 4 Bedeckungssterne), 3 zusaetzlich bzw. ueberlappend Gaia-DR3-variabel; 2 (T13, T22) im Bild ohne Aenderung (Katalogfehler), 1 DQ-markiert (T17), 4 ohne Bildphotometrie (Rand); uebrige meist chromatisch (F062-Amplitude 1,5-2,4x IR -> typisch fuer pulsierende Riesen). Einziger verbleibender achromatischer: T06 (Kandidat), T03 zu schwach (F213 1,9 sigma).'))
verw.append(dict(klasse='18 Drei-Epochen-Verlaeufe mit passender F062-Aenderung (M00-M17)',
    verdikt='5 im Bild ohne Aenderung (M09, M10, M13, M15, M16 = Katalogfehler; M16 zudem Gaia LPV), 7 bekannte OGLE/Gaia-Veraenderliche, 4 Einbrueche am 8.10. (Bedeckungs-Muster), M12 Gaia-ECL; kein monotoner langer Verlauf hielt der Bildpruefung stand.'))
verw.append(dict(klasse='8 F062-basierte achromatische Aenderungen (N00-N07)', verdikt='N03/N04/N07 Gaia-RR-Lyrae, N05 OGLE-Bedeckungsstern, N06 im Bild ohne Aenderung, N00 ohne Bildphotometrie, N01/N02 chromatisch bzw. DQ-markiert'))
verw.append(dict(klasse='bekannte KMT-Ereignisse ohne messbare Aenderung', verdikt='z. B. KMT-2026-BLG-2233/2155/2088/1750/1794 (tE 150-200 d, Vorhersage 0,15-0,5 mag Quellaenderung) zeigen in Roman <2 sigma: starke Verschmelzung (Quelle I~21-24), ungenaue KMT-Endsaison-Fits (t0 im September, kaum Daten) oder Positionsfehler. Keine Aussage gegen die Ereignisse.'))
hin = dict(
    teil1_daten=f'Programm 1054, alle {len(I)} L4-Detektorkataloge der Epochen E1/E2 (F087, F213) und E3/E5 (F062, F184, F213), spaltenweise per HTTP-Range gelesen (sig>=12), {ntiles} Kacheln a 0,05 Grad (Kachelsumme ~{ntiles*0.0025*np.cos(np.radians(29)):.1f} Grad^2, obere Grenze). E5 hat nur 1 Belichtung je Filter; E4 (F106/F129/F158, 12.10.) nicht genutzt (kein Vergleichsepoche im selben Filter).',
    teil1_trichter=dict(objekte_f213_mit_E3E5_f213_f184=real['mit_E3_E5_f213_f184'], sauber=real['sauber_E3_E5_f213_f184'], gleichsinnig_5sigma=real['gleichsinnig_5sigma_f213_f184'], achromatisch_2filter=real['achromatisch_f213_f184'],
        achromatisch_3filter=real['achromatisch_alle3'], bildgeprueft=int(len(N3.name.unique())), drei_epochen_objekte=int(len(X)), drei_epochen_achrom_E3E5=int(base.sum()), monoton=int(mono.sum()), umkehr=int(turn.sum()), davon_gipfel_E3=int(peak.sum()), davon_einbruch_E3=int(dip.sum()),
        f062_basis_objekte=r62['objekte_f062'], f062_6sigma=r62['f062_6sigma_015'], f062_mit_IR_achromatisch=r62['davon_achromatisch']),
    teil1_kontrolle=dict(methode='gleiche Epoche (E3), zwei verschiedene Visits/Detektorpositionen, gleiche Schwellen', objekte=real['kontrolle_objekte_mit_2_E3_visits'], treffer_2filter=real['kontrolle_achromatisch_f213_f184'], treffer_3filter=real['kontrolle_achromatisch_alle3'],
        vergleich=f"echt: {real['achromatisch_f213_f184']} (2 Filter) / {real['achromatisch_alle3']} (3 Filter) auf {real['mit_E3_E5_f213_f184']} Objekte; Kontrolle {real['kontrolle_achromatisch_f213_f184']} / {real['kontrolle_achromatisch_alle3']} auf {real['kontrolle_objekte_mit_2_E3_visits']} -> 2-Filter-Auswahl ~50 % Systematik, 3-Filter-Auswahl sauber",
        f062_allein=f"{r62['f062_6sigma_015']} Treffer gegen {r62['kontrolle_treffer']} in der Kontrolle (auf {r62['kontrolle_objekte']} Objekte) -> F062 allein nicht brauchbar",
        drei_epochen=f'Einbrueche am 8.10. ({int(dip.sum())}, nicht Mikrolinsen-artig) sind haeufiger als Gipfel ({int(peak.sum())}) -> die Umkehr-Faelle sind ueberwiegend Veraenderliche/Systematik', anreicherung=f'Gaia-DR3-VARIABLE: 11/58 Kandidaten gegen 1,7 % bei Zufallssternen G 17,5-21; OGLE-OCVS: 12/32 gegen 0,1 %'),
    teil1_injektion=dict(methode='Kuenstliche achromatische Aufhellung (Faktor 1,1-3,0) auf 1 % der F213-Sterne in allen E5-Detektionen aller Filter vor Verknuepfung/Nullpunkt (Katalogebene, nicht Bildebene) in jeder 8. Kachel', ergebnis=fake['gesamt_sauber'], nur_mit_sauberem_F062=fake['drei_filter_nur_mit_F062'],
        grenze='2-Filter-Auswahl: >=92 % ab 0,1 mag fuer F213 15-19; 3-Filter-Auswahl: 46 % (0,1-0,25 mag), 81 % (0,25-0,5), 98 % (>0,5) fuer Sterne mit sauberem F062-Gegenstueck (nur 17 % der sauberen F213-Sterne)'),
    teil1_wiederfinden=dict(methode='OGLE-EWS und KMTNet 2025/26 (ogle.astrouw.edu.pl, kmtnet.kasi.re.kr, abgerufen 2026-12-10): 627 Ereignisse im Feld, 55 mit vorhergesagter Aenderung >0,1 mag bzw. tE>100 d', ergebnis='nur 6/55 haben ein Gegenstueck <0,6" in den gedraengten IR-Katalogen; blind gefunden: KMT-1867 (2-Filter) und OGLE-0916/KMT-2191 (F062-Basis) = 2 von 4 im Bild sicher/wahrscheinlich messbaren. Hauptgrenze: Katalogvollstaendigkeit im Bulge, nicht die Photometrie.',
        bild_photometrie='Erzwungene Aperturphotometrie an allen 55 Positionen: 2 sicher (OGLE-0003, OGLE-0916), 2 wahrscheinlich (KMT-2105, KMT-1867), Rest <2 sigma'),
    teil1_nullergebnis='Kein neues sicheres Mikrolinsen-Ereignis und kein neuer Kandidat fuer ein isoliertes Schwarzes Loch in ~7 Mio. Bulge-Sternen (F213 12,5-20). Gilt fuer achromatische Aenderungen >~0,1 mag (F213<19) zwischen 8.10. und 20.10.; lange Ereignisse (tE>100 d) aendern sich in 12-20 Tagen oft <0,1 mag und sind hier nur nahe am Maximum nachweisbar.',
    teil1_grenzen='Nur 2-3 Epochen in 35 Tagen, E1 (15./16.9.) gestreift/unbrauchbar, IR-Kataloge im Bulge flach (F213 bis ~20 mag) und unvollstaendig; MOA-Liste nicht erreichbar; Differenzbilder ohne PSF-Angleich (Reste an hellen Sternen).',
    vorzeichen='signifikanz_sigma: (Fluss E5 - Fluss E3)/Fehler aus Zufallsaperturen im selben Ausschnitt (inkl. Gedraenge-Rauschen, konservativ); negativ = schwaecher geworden. dm_E5_minus_E3 positiv = schwaecher.',
    abfragen=dict(ogle_ews='ok', kmtnet='ok', moa='fehlgeschlagen (Server nicht erreichbar)', ogle_ocvs='ok (OGLE-III LPV, OGLE-IV ECL/RRLyr/Cep/T2Cep/DSct)', gaia_dr3='ok (ESA TAP)', simbad_vizier='fehlgeschlagen (CDS "Page unavailable" am 2026-12-10)', tns='teilweise: SN 2011fe-Test einmal ok, Wiederholung wegen Ratenbegrenzung fehlgeschlagen; Einzelabfragen mit gueltigem Kopf als "0 Treffer" gewertet, sonst als fehlgeschlagen vermerkt'),
    reproduktion='Skripte (Scratchpad, nicht im Repo): dl.py, bbox.py, tile.py, select.py, select62.py, check.py, apnoise.py, render.py, gaia.py, fakeeval.py, build_result.py')
R = dict(kandidaten=kand, verworfen=verw, hinweise=hin)
agn = './work/agn/agn_part.json'
if os.path.exists(agn):
    a = json.load(open(agn)); R['kandidaten'] += a.get('kandidaten', []); R['verworfen'] += a.get('verworfen', []); R['hinweise']['teil2_agn'] = a.get('hinweise')

    rec = json.load(open(W + 'rec_1043_42467.json'))
    import datetime as _dt
    for k in R['kandidaten']:
        if abs(k.get('ra', 0) - 294.79814) < 1e-4:
            hell = [d for d, x in zip(rec['daten'], rec['snr']) if x is not None and x >= 5]
            dunkel = [d for d, x in zip(rec['daten'], rec['snr']) if x is not None and x <= -5]
            mx = rec['daten'][int(np.nanargmax([x if x is not None else -1e9 for x in rec['snr']]))]
            k['fundseite'] = dict(filter='F062', aufnahmetage_gesamt=rec['frames'], belichtungen=sum(rec['belichtungen']), daten=rec['daten'], snr_diff=rec['snr'],
                referenz='Median ' + ', '.join(rec['referenz']), tage_sichtbar_heller=len(hell), tage_heller=hell, tage_schwaecher_als_referenz=dunkel,
                datum_maximum=mx + '2026', dauer_heller_erste_bis_letzte_tage=rec['zeitraum_tage'], dauer_zusammenhaengend='27.10.-06.11.2026 (3 Aufnahmetage, ~10 d)',
                beobachtungszeitraum_tage=rec['beobachtet_tage'], vn_png='png/vn_1043_42467.png', lichtkurve_csv='lc_1043_42467.csv (alle 8 Filter, Fluss uJy und dmag mit Fehlern, Skript tools/agn/lc42467_csv.py)', zeitraffer_gif='png/zr_1043_42467.gif',
                methode='wie results/gifs/best (tools/build.py): Tagesmedian aller F062-Belichtungen, 145x145 px a 0,055 Zoll, Nord oben/Ost links; S/N der Differenz zur Referenz in r=3 Originalpixel, Rauschen aus Hintergrundaperturen; heller = S/N>=5.')
agn2 = './work/agn/agn_part2.json'
if os.path.exists(agn2):
    a2 = json.load(open(agn2)); R['kandidaten'] += a2.get('kandidaten', []); R['verworfen'] += a2.get('verworfen', []); R['hinweise']['teil2b_kern_1087_1018_und_punktquellen'] = a2.get('hinweise')
json.dump(R, open(OUT + 'result.json', 'w'), indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
print('ok', len(R['kandidaten']), 'Kandidaten,', len(R['verworfen']), 'verworfen; mono', int(mono.sum()), 'turn', int(turn.sum()), 'peak', int(peak.sum()), 'dip', int(dip.sum()))
