import pandas as pd, numpy as np, json, glob
def funnel(p):
    r={}
    for s in ['','_shuf']:
        C=pd.read_parquet(f'comb_{p}{s}.parquet'); P=pd.read_parquet(f'post2_{p}{s}.parquet') if glob.glob(f'post2_{p}{s}.parquet') else None
        Q=pd.read_parquet(f'post_{p}{s}.parquet'); nq=int(((Q.incons==0)&(Q.extreme==0)).sum())
        M=pd.read_parquet(f'combM_{p}{s}.parquet')
        c1=C[(C.nf>=2)&(C.zmin>6)&(abs(C.dm)<1.5)&C.samepa]
        d={'galaxien_mehrfilter_gruppen':int(M.g.nunique()),'kohaerent_2filter_z>4':len(C),'z>6_|dm|<1.5_gleiche_PA':len(c1),
           'pointing-konsistent':nq,
           'final_npt>=2_kein_Randpixel':int(((P.npt>=2)&(P.pixshared==1)&(P.edge<0.5)).sum()) if P is not None and len(P) else 0}
        r['echt' if s=='' else 'kontrolle_vertauscht']=d
    return r
F={'1042 (F062,F146,F184; 9 Tage 24.10.-6.12.)':funnel('1042'),
   '1084 Teil a RA<264.3 (F158,F184; 1.10.-7.12.)':funnel('1084a'),
   '1084 Teil b RA>264.3':funnel('1084b'),
   '1043 (F087,F158; 16 Tage 20.9.-6.12.)':funnel('1043')}
inj=json.load(open('inj_1043_result.json'))
lc=json.load(open('lc42467.json'))
K=[{
 "typ":"variabler Galaxienkern, AGN/Blazar-Kandidat (schnelle, farbabhängige Kernvariabilität)",
 "ra":294.79814,"dec":46.38084,"prog":"1043","filt":"F062,F087,F106,F129,F146,F158,F184,F213",
 "zeiten":"11 Beobachtungstage 18.10.-6.12.2026 (davor liegt das Objekt außerhalb der Pointings); Ausbruch 27.10.2026 05:14-05:52 UT in allen 8 Filtern",
 "mag":{"kernapertur_r0.4as_AB_ruhig_23.10.":{"F087":20.4,"F158":19.2},"27.10.":{"F087":19.7,"F158":18.7},
        "differenz_punktquelle_AB":{"F087":20.4,"F158":19.8},
        "delta_mag_27.10._rel_median":{f:lc[f][[k for k in lc[f] if k.startswith('2026-10-27')][0]] for f in lc},
        "lichtkurve_delta_mag":lc},
 "verdikt":"Gemessen: Kernhelligkeit 27.10. um 0,78 mag (F062) bis 0,29 mag (F213) heller als im Median, 4 Tage davor und danach normal; zweites Maximum 6.11. (-0,24 mag F062, zwei Visits im Abstand von 14 h stimmen überein), Schwankungen ±0,1-0,2 mag bis 6.12.; Amplitude nimmt mit der Wellenlänge ab (blauer, wenn heller). Je Besuch 4 Belichtungen mit <2 % Streuung (Halbierungstest bestanden); Änderung in allen 8 Filtern gleichsinnig; 11.11. zwei Pointings auf verschiedenen Detektoren (WFI08/WFI07, PA 191/168) gleiche Helligkeit, Variabilität danach auch auf WFI07 sichtbar. Differenzbild: Punktquelle genau im Kern (DQ im Kern 0 bzw. 4=Sprungmarke). Kein Gaia-DR3-Stern <2,2\" (ESA-TAP); WISE-Quelle AllWISE J193911.58+462251.7 in 0,9\" mit W1-W2=0,80±0,06, W2-W3=2,97 (AGN/Blazar-Farbbereich); NVSS J193911+462251 (Radio, NED) in 4,4\" (innerhalb der typischen NVSS-Positionsfehler). Gefolgert: radiolauter AGN, am ehesten Blazar; Alternative: Stern-Flare/CV einer überlagerten Vordergrundquelle (b=+13°) – spricht dagegen: ausgedehnte Hostgalaxie, mehrwöchige Variabilität statt einzelnem Flare, WISE-/Radio-Gegenstück.",
 "sicherheit":"wahrscheinlich (Variabilität echt: hoch; AGN-Natur: wahrscheinlich, ohne Spektrum)",
 "png":"png/agn_1043_42467_f087.png, png/agn_1043_42467_f158.png","lc_png":"png/agn_1043_42467_lc.png",
 "text":"Kompakter heller Kern mit schwacher Hülle (is_extended in Ruhe ja, im Ausbruch punktförmig). Bisher in keinem Roman-Ergebnis (1043-Variabilitätssuche verlangte ≥1 mag in F106/F146/F158).",
 "bekannt":{"simbad":"kein Objekt <10\" (Harvard-Spiegel, 10.12.2026; CDS-Hauptserver nicht erreichbar)",
            "ned":"NVSS J193911+462251 (4,4\"), WISEA J193911.58+462251.7 (0,9\"), keine Rotverschiebung (10.12.2026)",
            "milliquas":"kein Eintrag <10\" (VizieR-CfA-Spiegel VII/294, 10.12.2026; Test 3C 273 erfolgreich)",
            "tns":"kein Eintrag <1' (10.12.2026; Test SN 2011fe erfolgreich)",
            "gaia_dr3":"kein Stern <2,2\" (ESA Gaia TAP, 10.12.2026)","skydex":"kein Eintrag (lokale Kopie skydex_ref)"}}]
V=[
 {"ra":268.26188,"dec":64.50081,"prog":"1042","muster":"F062 ×2,7 am 1.11. nur in einem Pointing, anderes Pointing 15.11. ×0,5; F146/F184 flach","verdikt":"verworfen: nur ein Filter wirklich, Pointings widersprechen sich"},
 {"ra":262.80086,"dec":73.27944,"prog":"1084","muster":"F158/F184 +24-29 % am 29.10./6.11.","verdikt":"verworfen: nur auf WFI18 Pixel (1707,610) erhöht; gleichzeitige Belichtungen 6.11. in anderen Pointings (WFI03/WFI12) und 1./7.12. normal -> pixelgebunden"},
 {"ra":264.57666,"dec":73.08194,"prog":"1084","muster":"diffuser Fleck 14.10. hell, 29.10. -40 % (F158/F184), 6.11. wieder normal; Nachbar 264.68459/73.11083 gleiches Muster im gleichen Pointing","verdikt":"verworfen: gleiches Muster bei mehreren Objekten im Pointing 264.16/72.57 am 29.10. -> Systematik (Hintergrund/Streulicht), Differenz ausgedehnt statt punktförmig"},
 {"ra":263.40668,"dec":72.95504,"prog":"1084","muster":"+10-13 % 29.10./6.11. nur in einem Pointing","verdikt":"verworfen: Differenzbild leer, anderes Pointing gleichzeitig normal"},
 {"anzahl":"alle übrigen","klasse":"Pointing-gebundene Stufen, heiße/warme Pixel (image_flags HOT/WARM/DO_NOT_USE), gleiche Detektorpixel bei verschiedenen Himmelsorten (1042 WFI11 x3995 y3708), achromatische Faktor-0,55-Stufen am 18.11. in 1042 (Teilabdeckung), Deblending-Ketten","verdikt":"Artefakte; Zahlen im Trichter"},
 {"ra":294.13772,"dec":46.72156,"prog":"1043","muster":"F087 -0,5 mag Abfall 28.9.->8.10.","verdikt":"verworfen: Differenzbild leer, sehr schwach"}]
H={"trichter":F,
 "methode":"L4-Belichtungskataloge spaltenweise per HTTP-Range; Quellen per Positionsabgleich (0,12\", nach Astrometrie-Korrektur je Katalog), Nullpunkt je Katalog aus Ensemble heller Quellen; Kernfluss = aper04 (r=0,4\") zentriert; nur ausgedehnte Quellen (is_extended>50 %); Epochenmittel je Pointing (gleiche Detektorlage); Kandidat: zwischen zwei Epochen desselben Pointings gleichsinnige Änderung >4σ und >0,05 mag in ≥2 Filtern, dann z>6, |Δm|<1,5, Pointing-Konsistenz (andere Pointings derselben Epoche dürfen nicht >5σ und >8 % abweichen), Objekt in ≥2 Pointings, kein gemeinsamer Detektorpixel mit anderen Kandidaten, nicht am Detektorrand, Detektionen mit HOT/WARM/DO_NOT_USE/SAT-Flags verworfen; danach Bildprüfung (cal-Ausschnitte, Nord oben, Differenz).",
 "kontrolllauf":"Epochen-Labels je Objekt und Pointing zufällig vertauscht, sonst identische Kette: Ergebnis je Programm unter trichter.*.kontrolle_vertauscht. Echt/Kontrolle am Ende: 1042 1/0, 1084 6/0, 1043 14/3; nach Bildprüfung bleibt nur 1 Objekt (1043).",
 "halbierung":"Kandidat 1043: jede der 4 Belichtungen je Visit einzeln, Streuung <2 %; Ausbruch in beiden Hälften und in beiden Filterblöcken (F158 05:31, F087 05:50) sowie in allen 8 Filtern.",
 "fake_injektion":{"beschreibung":"1043: 600 zufällige Galaxien (beide Filter, vorher nicht markiert), Kernfluss an einem Beobachtungstag um Faktor (1+A) erhöht, ganze Kette ab Epochenstatistik neu gerechnet; Anteil wiedergefunden je A (comb = nach Kohärenz/Schwelle, final = nach allen Artefaktschnitten)","ergebnis":inj,
   "folgerung":"Nachweisgrenze (50 %) für eintägige Kernausbrüche etwa Faktor 2 (≈0,75 mag) in 1043; +30 % nur zu ~25 %, +5 % nicht. Für langsame, mehrtägige Änderungen höher. Nullergebnis begrenzt formuliert: in den durchsuchten Galaxien (1043 F087/F158, 1084 F158/F184 mit S/N>15, 1042 F062/F146/F184) kein weiterer Kern, der sich um mehr als ~0,75 mag an einem Tag oder ~0,3 mag dauerhaft geändert hätte, außer dem Kandidaten – Vollständigkeit siehe Injektion."},
 "wiederfinden":"Bekannte Transienten (PFAC AT 2026amvp, SN 149014, AT 2026amwd, AT 2026amwe, PFAC-VAR-R5, Skydex E in 1084; Skydex F, G in 1042): 0 von 8 als variabler Kern markiert. Grund: es sind neu auftauchende, meist 24-26 mag schwache SNe neben bzw. ohne katalogisierten Wirtskern; diese Kette sucht nur Helligkeitsänderung bereits vorhandener ausgedehnter Quellen (S/N>8 bzw. >15 in 1084 F158) und ist kein Ersatz für eine Differenzbild-Transientensuche. Skydex C (1020, Kernaufhellung 140.68692/+27.09360) ist bereits in results/fast_1009 als nuklearer Transient geführt und wurde nicht wiederholt.",
 "nicht_durchsucht":"1020/1089 (in results/fast_1009 schon inkl. Galaxien-Systematik geprüft, C dort gefunden), 1009 (fast_1009), 1087/1018 (misc_1087_1018: nur Erscheinen/Verschwinden, keine Variabilität; hier aus Zeitgründen nicht nachgeholt), 1043 nur F087/F158 (Kandidat dann in allen 8 Filtern nachgemessen), 1084 nur F158/F184 (F106/F129/F087 nicht), 1084 F158 nur S/N>15, 1042<->1096 F184 nicht gemacht; Punktquellen (Quasare ohne sichtbaren Wirt) bewusst ausgeschlossen, weil dort Sterne dominieren.",
 "ueberschneidung":"1042: results/new_fields (anderer Agent) macht Differenzbilder über alle 648 Slots; diese Katalogsuche fand in 1042 keinen haltbaren Kernkandidaten; die 13 Positionen nach Kohärenzschnitt (vor dem HOT/WARM-Schnitt) wurden einzeln verworfen (2 Bildprüfungen: Einzelpixel, DQ 4096 bzw. DO_NOT_USE). Abgleich mit deren Endliste stand bei Abschluss aus (dort noch laufend). Skydex F/G (1042) liegen nicht in meiner Kandidatenliste.",
 "fehlgeschlagene_abfragen":"CDS (simbad.cds.unistra.fr, vizier.cds.unistra.fr, tapvizier) am 10.12.2026 'Page unavailable' -> Spiegel simbad.harvard.edu und vizier.cfa.harvard.edu benutzt (funktionierten, Tests M 101 / 3C 273). NVSS-Flussabfrage über VizieR lieferte nur leeres VOTable – Radiofluss daher nicht angegeben. NED-Photometrie-Tabelle nicht verfügbar.",
 "speicher":"nur Spalten-Auszüge der Kataloge im Scratchpad; keine Rohdaten im Repo."}
json.dump({"kandidaten":K,"verworfen":V,"hinweise":H},open('agn_part.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(F,indent=0)[:3000]); print(inj)
