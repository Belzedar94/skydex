import pandas as pd, numpy as np, json
def n(f): return len(pd.read_parquet(f))
H={}
# --- Teil 1: 1087 / 1018
two={}
for p in ['1087','1018']:
    d={}
    for m in ['real','shuf','split']:
        W=pd.read_parquet(f'twoc_{p}_f146_{m}.parquet')
        d[m]={'galaxien_beide_epochen':len(W),'z>6_|dm|>0.1':int(((abs(W.z)>6)&(abs(W.dm)>0.1)).sum()),'nach_nachbarkorrektur_halbierung':int(W.sel.sum())}
    two[p]=d
H['trichter_kernvariabilitaet_1087_1018']=two
H['methode_1087_1018']=("Nur F146. 1087: L4-Kataloge mit Überlappung der Epochen 9./10.10. und 3.11. (Auswahl per Parquet-Footer-Koordinaten, 2386 Kataloge), Visit 0108701012* (verschmierte PSF, s. misc_1087_1018/sn_host_1087) und Kataloge mit Nullpunkt-Abweichung >10 % ausgeschlossen. "
 "1018: LMC-Teilfeld 0,12°x0,12° um RA 80.057 Dec -69.626 (216 Kataloge 17.11., 150 zufällige von 1938 Katalogen 29./30.11.), S/N>12. Ausgedehnte Quellen, Kernapertur r=0,4\", Epochenmittel aus >=2 Visits je Epoche, Halbierung (abwechselnde Belichtungen) muss gleichsinnig >3 sigma zeigen, "
 "Änderung relativ zum Median der 60 räumlich nächsten Galaxien (entfernt PSF-/Nullpunkt-Unterschiede der Epochen), |z|>5 und |dm|>0,15. Kontrollen: (a) Epochen-Labels je Objekt vertauscht, (b) 'split' = zwei Hälften der Visits derselben späten Epoche gegeneinander.")
H['ergebnis_1087']="echt 1 vs. vertauscht 6 vs. split 0 -> kein Signalüberschuss. Der eine Treffer (290.8202 +50.9100, Okt. 0,47 und 0,70 im Abstand von 6 min, Nov. 1,00) ist kompakt (Segmentfläche ~1,2), die zwei Oktober-Werte widersprechen sich -> Messproblem bei unscharfer Oktober-PSF, verworfen. Kernvariabilität in 1087: kein Kandidat."
H['ergebnis_1018']="echt 271 vs. vertauscht 76 vs. split 89 (gleiche Epoche) -> Überschuss vorhanden, aber im LMC-Gedränge sind 'ausgedehnte' Quellen fast nur Sternblends, und zwischen den Epochen dreht die PA um 12,7°, was das Deblending ändert; die split-Kontrolle (gleiche PA) zeigt bereits 89. Ohne Differenzbildanalyse ist das nicht von Systematik trennbar -> kein Kandidat gemeldet, 1018 für Kernvariabilität per Katalog als nicht belastbar eingestuft."
H['nicht_doppelt']="misc_1087_1018 (Erscheinen/Verschwinden, 0 Kandidaten) und sn_host_1087 (283 SN-auf-Wirt-Fälle, 0 Kandidaten) gelesen; hier nur Helligkeitsänderung vorhandener Galaxienkerne, die dort ausdrücklich nicht gemacht wurde. Keine Position doppelt gemeldet."
# --- Teil 2: Punktquellen
ps={}
for p,fl in [('1043','F087,F158'),('1042','F062,F146,F184'),('1084a','F158,F184'),('1084b','F158,F184')]:
    d={}
    for s in ['','_shuf']:
        M=pd.read_parquet(f'psM_{p}{s}.parquet'); O=pd.read_parquet(f'ps_{p}{s}.parquet')
        d['echt' if s=='' else 'kontrolle_vertauscht']={'punktquellen_mehrfilter':int(M.g.nunique()),'variabel_korreliert_>=3_epochen_>=2_filter_ein_pointing':len(O)}
    ps[p+' ('+fl+')']=d
Z=pd.read_parquet('ps4_1043.parquet'); Zs=pd.read_parquet('ps3_1043_shuf.parquet')
v=Z[Z.other_var==1]
ps['1043 (F087,F158)']['echt'].update({'auch_in_zweitem_pointing_variabel':len(v),'davon_gaia_stern_plx_oder_pm>3sigma':int(v.star.sum()),'gaia_ohne_signifikante_bewegung':int(((v.gaia=='match')&~v.star).sum()),'ohne_gaia':int((v.gaia=='none').sum()),'mit_allwise':int(v.W1.notna().sum()),'W1-W2>=0.8':int((v.W12>=0.8).sum()),'streng_korreliert_in_2_pointings':n('ps2_1043.parquet')})
ps['1043 (F087,F158)']['kontrolle_vertauscht'].update({'auch_in_zweitem_pointing_variabel':int(Zs.other_var.sum()),'streng_korreliert_in_2_pointings':n('ps2_1043_shuf.parquet')})
H['trichter_punktquellen']=ps
H['methode_punktquellen']=("Punktquellen (is_extended<20 %) in >=3 Epochen; je Pointing (gleiche Detektorlage) Epochenmittel; variabel = chi2_red>5, rms>0,05 mag und >=2 Epochen >3 sigma, in >=2 Filtern im selben Pointing mit Korrelation der Epochenwerte r>0,7. Danach: Bestätigung in einem zweiten Pointing (anderer Detektor), Gaia DR3 (ESA TAP, r=1\": Parallaxe oder Eigenbewegung >3 sigma = Stern), AllWISE (IRSA TAP, r=2\", W1-W2>=0,8 Vega = AGN-Farbe), Bildprüfung. "
 "Detektionen mit HOT/WARM/DO_NOT_USE/SAT-Flags verworfen. Kontrolle: Epochen-Labels je Objekt und Pointing vertauscht.")
H['ergebnis_punktquellen']=("1043: 93 vs. 30 (Kontrolle) im Einzel-Pointing, davon 70 im Pointing PA 217 (28.9.-14.10., bekannte Streulicht-Phase); Bildprüfung der stärksten (294.72077 +46.15870, 294.81640 +46.31580) zeigt heiße Pixel/Dipole -> Artefakt. Mit Bestätigung in zweitem Pointing 42 vs. 21; davon 13 Gaia-Sterne, keiner mit AllWISE W1-W2>=0,8 (nur 3 haben ein WISE-Gegenstück, W1-W2 0,25/-0,06/-); 23 ohne Gaia sind zu schwach für Gaia/WISE und nicht klassifizierbar (überwiegend vermutlich Veränderliche Sterne im Kepler-Feld, b=+13°). Streng (korreliert in 2 Pointings): 0 vs. 2. "
 "1042: 5 vs. 1; alle 5 nur in einem Pointing auffällig, gleichzeitige andere Pointings konstant bzw. heißes Nachbarpixel im Bild (268.49350 +64.94827) -> Artefakte. 1084: 1 vs. 0 (264.55838 +73.05724: Pointing 264.35 x2-11, gleichzeitiges Pointing 264.36 konstant -> pixelgebunden). "
 "Ergebnis: kein Punktquellen-Quasar-Kandidat. Begrenzt: gilt für Punktquellen mit S/N>8 (1084 F158 >15) in >=3 Epochen; WISE-Test nur für W1<~17 (Vega) möglich, also für die hellsten Roman-Quellen.")
H['new_fields_1042']="results/new_fields (Differenzbild-Transienten 1042) ist komplementär; keine der 5 hier geprüften 1042-Positionen wird als Kandidat gemeldet."
H['fehlgeschlagene_abfragen']="keine neuen; Gaia (ESA TAP) und AllWISE (IRSA TAP) für alle 99 geprüften Punktquellen-Kandidaten erfolgreich (1043: 93, 1042: 5, 1084: 1). Milliquas/NED/SIMBAD wurden mangels Kandidaten nicht mehr abgefragt."
H['nachweisgrenze']="Keine eigene Injektion in diesem Teil; Injektion aus agn_part.json (1043, Galaxienkerne) gibt für eintägige Ausbrüche ~50 % Wiederfindung erst bei Faktor 2. Für 1087 (nur 2 Epochen, nur F146) liegt die praktische Schwelle wegen der Nachbarkorrektur bei |dm|>0,15 und 5 sigma."
json.dump({"kandidaten":[],"verworfen":[
 {"ra":290.8202,"dec":50.9100,"prog":"1087","muster":"Kern Okt. 0,47/0,70, Nov. 1,00 (F146)","verdikt":"verworfen: Oktober-Werte widersprechen sich innerhalb 6 min, kompakte Quelle, unscharfe Oktober-PSF"},
 {"ra":294.72077,"dec":46.15870,"prog":"1043","muster":"Punktquelle x7,6 (F087)/x4,2 (F158) ab 8.10.","verdikt":"verworfen: Differenzbild = Dipol, DQ im Kern gesetzt (heißes Pixel)"},
 {"ra":294.81640,"dec":46.31580,"prog":"1043","muster":"Punktquelle x4 bis 18.11., dann normal","verdikt":"verworfen: DQ HOT/DO_NOT_USE im Kern, Differenz Einzelpixel"},
 {"ra":268.49350,"dec":64.94827,"prog":"1042","muster":"F062/F146 x1,5-6 im Pointing 268.83 (18.11.-6.12.)","verdikt":"verworfen: heißes Nachbarpixel, nur ein Pointing"},
 {"ra":264.55838,"dec":73.05724,"prog":"1084","muster":"x2-11 F158/F184 29.10./6.11. im Pointing 264.35","verdikt":"verworfen: gleichzeitiges Pointing 264.36 konstant -> pixelgebunden"},
 {"anzahl":"1018: 271 Treffer","klasse":"Kernvariabilität im LMC-Teilfeld","verdikt":"nicht belastbar (Sternblends, PA-Drehung 12,7°, split-Kontrolle 89)"}],"hinweise":H},open('agn_part2.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(H['trichter_kernvariabilitaet_1087_1018'])); print(json.dumps(ps))
