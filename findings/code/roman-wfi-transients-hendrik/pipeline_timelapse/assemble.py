import json,os,sys
import os; W=os.environ.get('WORK','work'); OUT=os.environ.get('OUT','gifs')
NOTE=json.load(open(W+'/notes.json')) if os.path.exists(W+'/notes.json') else {}
EXTRA=json.load(open(W+'/extra.json')) if os.path.exists(W+'/extra.json') else {}
order='DFCEGAB'; gifs=[]
for c in order:
    fn=f'{W}/rec_{c}.json'
    if not os.path.exists(fn): continue
    r=json.load(open(fn))
    auto=(f"{r['frames']} Tagesmedian-Frames in {r['filter']} ({sum(r['belichtungen'])} Belichtungen); Referenz = Median {', '.join(r['referenz'])}. ")
    if r['defekt_weggelassen']: auto+=f"Weggelassen (keine gültigen Pixel in der Apertur, DQ/Detektorrand): {', '.join(r['defekt_weggelassen'])}. "
    r['hinweis']=auto+NOTE.get(c,'')
    r.update(EXTRA.get(c,{}))
    gifs.append(r)
H=("Je Beobachtungstag (UTC) ein Frame: alle Belichtungen im gewählten Filter, deren Detektor (WCS aus dem cal-Header) die Position enthält, "
   "bilinear auf ein festes Gitter (145x145 px, 0.055\"/px, Nord oben, Ost links) resampelt, DQ!=0 -> NaN, je Belichtung Median-Hintergrund abgezogen, dann Median. "
   "Filterwahl: meiste Beobachtungstage, bei Gleichstand f158 vor f106. Photometrie: Apertur r=3 Originalpixel (~6 Gitterpixel) im Differenzbild zur Referenz; "
   "Rauschen = robuste Streuung (1.4826*MAD) gleich großer Aperturen im Hintergrund desselben Differenzbilds (berücksichtigt korreliertes Rauschen durch das Resampling). "
   "Referenz = Median der führenden Frames ohne Quelle (iterativ, S/N<5); Frames in der Referenz sind teilweise selbstsubtrahiert, ihr S/N ist daher leicht nach 0 gezogen. "
   "sichtbar = S/N>=5. zeitraum_tage = Abstand erste–letzte Sichtbarkeit; beobachtet_tage = gesamte Zeitspanne der Frames. "
   "Daten nur per HTTPS-Range-Request (Header, data- und dq-Block) aus s3://stpubdata/roman/public/. Skripte unter tools/. Keine Glättung, keine Retusche; "
   "die GIF-Graustufen sind ggf. auf wenige Stufen reduziert (Feld 'graustufen'), um <500 KB zu bleiben.")
json.dump(dict(gifs=gifs,hinweise=H),open(OUT+'/result.json','w'),indent=1,ensure_ascii=False)
print([g['id'] for g in gifs])
