# Skripte: variable Galaxienkerne / AGN (Teil 2)

Skripte, mit denen die Zahlen und Bilder von Teil 2 in `../result.json` und `../STATUS.md` erzeugt wurden. Sie sind so abgelegt, wie sie gelaufen sind. Die absoluten Pfade (Scratchpad `./work Repo `.`) müssen beim Nachrechnen angepasst werden. Die Zwischendateien (`cats_*`, `det_*`, `comb*`, `ps*` …, insgesamt mehrere GB) sind nicht im Repo.

Voraussetzungen:
- Python 3 mit pandas, pyarrow, numpy, scipy, fsspec/aiohttp, asdf, Pillow und matplotlib.
- `SSL_CERT_FILE` muss auf das CA-Bundle des Proxys zeigen.
- Daten kommen per HTTP-Range-Request von `stpubdata.s3.amazonaws.com`.
- Die Schlüsselliste ist `roman-scan/time/meta/catkeys.txt.gz`.

## Eingaben
| Datei | Herkunft |
|---|---|
| `meta/catkeys.txt.gz` | Liste aller L4-Katalog- und L2-cal-Schlüssel im Repo |
| `hdr_<prog>.json` | `agn/hdr.py <prog>`: Startzeit, Pointing und PA je Visit und Belichtung |
| `cats_<prog>_<filt>.parquet` | `agn/fetch.py <prog> <filt> [regex\|@keyliste] [ra1,ra2,de1,de2] [name]`: Spaltenauswahl aus den L4-Katalogen, det_significance > 5 |

## A) Kernvariabilität ausgedehnter Quellen (1043, 1042, 1084)
Die Reihenfolge steht in `agn/prep.sh` (Gesamtlauf) bzw. `agn/runp.sh <prog> <filter,…>`.
1. `fetch.py`: Katalogspalten holen. Danach `trim.py` (S/N-Schnitt). Bei 1084 trennt `split.py` die beiden Pointings in 1084a und 1084b.
2. `var.py <prog> <filt>`: Objekte über Kataloge verbinden (0,12″), astrometrische Ausrichtung je Katalog, Nullpunkt je Katalog aus hellen Sternen. Ausgabe `det_<prog>_<filt>.parquet`.
3. `stats.py <prog> <filt> [shuf]`: Epochenstatistik je Objekt. **`shuf` ist die Kontrolle mit vertauschten Epochen.**
4. `comb.py <prog> <f1,f2,…> [shuf]`: Änderung der Kernapertur (r = 0,4″), die in mehreren Filtern gleichsinnig auftritt.
5. `post.py`, `npt.py`: Gruppen verwerfen, die zwischen Pointings widersprüchlich sind, und Pointings bzw. Pixelpositionen zählen.
6. Bildprüfung: `stamp.py` (cal-Ausschnitte, vorher | nachher | Differenz, Norden oben), `mkstamp.py` (Aufruf aus den Tabellen).
7. Injektion: `inj.py`, Ergebnis in `result.json` (teil2_agn).
8. `final.py`: Trichterzahlen und Kandidatenliste. Ausgabe `agn_part.json`.

Reine Ansichts- und Hilfsskripte: `show.py`, `showp.py`, `sel.py`, `cut.py`, `run.sh`, `run1042.sh`, `rerun.sh`.

## B) Nachtrag: 1087/1018 und Punktquellen
- **Footprints und Schlüssel:** `foot.py`
- **Zwei-Epochen-Vergleich der Kerne:**
  - `two_ep.py` mit den Modi real, shuf und split (split = Kontrolle innerhalb einer Epoche).
  - `nbcorr.py` korrigiert jede Galaxie relativ zu ihren 60 Nachbarn und prüft die Halbierung.
- **Punktquellen:**
  - `ps.py <prog> <filter> [shuf]`: mindestens 3 Epochen, mindestens 2 Filter.
  - `ps2.py`: Variabilität muss in mindestens 2 unabhängigen Pointings auftreten.
  - `mkstamp2.py`: Bildstempel.
- **Abgleich mit Gaia DR3 (ESA TAP) und AllWISE (IRSA):** `xm.py`
- **Zusammenfassung:** `final2.py`, Ausgabe `agn_part2.json`

## C) Kandidat 1043_42467: Lichtkurve und Fundseite
- `agn/lc42467.py` erzeugt `png/agn_1043_42467_lc.png`. Eingabe sind `det_1043_*`/`det_1043x_*` (alle 8 Filter).
- `agn/lc42467_csv.py` erzeugt `../lc_1043_42467.csv`. Für die Eingabe muss je Filter Folgendes laufen:
  ```
  python3 fetch.py 1043 <filt> '' 294.77,294.83,46.36,46.40 1043x
  python3 var.py 1043x <filt>
  ```
  Dafür muss `hdr_1043x.json` eine Kopie oder ein Link von `hdr_1043.json` sein.
- `fundseite/`: Kopie der Werkzeuge aus `results/gifs/tools`. In `build.py` ist der Eintrag `'AGN'` ergänzt.
  1. `cov.py` liefert `work/coverage.json` mit den F062-Belichtungen am Ort.
  2. `FILT=f062 OUTDIR=<png> OUTID=1043_42467 python3 build.py AGN` erzeugt `vn_1043_42467.png` und `zr_1043_42467.gif` sowie die S/N je Tag (`rec_1043_42467.json`).
- `ergebnis/build_result.py` fügt Teil 1, `agn_part.json`, `agn_part2.json` und die Fundseiten-Zahlen zu `../result.json` zusammen.

## Lichtkurve `../lc_1043_42467.csv`
Eine Zeile je Filter und Beobachtungsblock (Bins von 6 h).

| Spalte | Bedeutung |
|---|---|
| `fluss_uJy` | Median der Einzelbelichtungen, Kernapertur r = 0,4″ (aper04) mit Nullpunkt je Katalog. Kein Gesamtfluss der Galaxie. |
| `fehler_uJy` | Der größere der beiden folgenden Werte |
| `fehler_streuung_uJy` | Standardabweichung der Einzelbelichtungen geteilt durch √n |
| `fehler_katalog_uJy` | Katalogfehler, fortgepflanzt |
| `dmag_rel_median` ± `dmag_fehler` | Helligkeitsänderung relativ zum Median desselben Filters, positiv = schwächer |
| `mag_AB` | AB-Größe der Aperturhelligkeit |
| `n_belichtungen` | Zahl der Einzelbelichtungen im Bin |
| `detektoren` | Beteiligte Detektoren |
| `image_flags_gesetzt` | Zahl der Belichtungen mit gesetztem Bildflag |

Was nicht in den Fehlern steckt:
- **Nullpunkt:** Der systematische Fehler des Nullpunkts je Katalog (etwa 1 %) ist nicht enthalten. Für die CSV wurde der Nullpunkt nur aus Sternen im Ausschnitt 0,06° × 0,04° bestimmt. Gegenüber der Grafik (ganzes Feld) weichen die Werte deshalb um bis zu etwa 0,01 mag ab.
- **Detektorwechsel:** Der Wechsel von Detektor 8 auf 7 ab dem 11.11. kann zusätzlich einige 0,01 mag ausmachen.
