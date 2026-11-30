# Küchenplanung

## Stand (2026-11-30)

| Fassung | Inhalt | Status |
|---|---|---|
| variante3-r3.svg/html | Ausgewählte Variante3 vertieft: Spüle rechts, durchgehende Platte über Heizkörper, Schnitt/Modultabelle | aktuell, unabhängige Entwurfs-QM PASS, `scratchpad/qm-r3.txt`; keine Ausführungsfreigabe |
| ausgabe/variante3-r3.png | Aktuelle bemaßte Einzelvorschau | aktuell, gerendert und angesehen |
| r2-1 bis r2-5, konzepte-r2.html, uebersicht-r2.svg/png | Frühere Vergleichsserie mit komplett freier Fensterzone | historisch, unabhängige Konzept-QM PASS; unverändert bewahrt |
| v1–v5, konzepte.html, uebersicht.svg / ausgabe/uebersicht.png | Erste Serie ohne Heizkörperberücksichtigung | historisch, unverändert bewahrt; durch R2 ersetzt |

## Entscheidungen

- Plan-EG entspricht eigener Wohnung im 1. OG Vorderhaus; Quelle und Grenzen in `vertrag.md`.
- R3 ausgewählt: Spüle rechts; Nordplatte3140×600 mit Lüftungsfeld über Heizkörper, Front/unterer Lufteintritt frei. Heizkörper-/Fenstermaße, Ventil, Gitter-Nettoquerschnitt und Tragung unbekannt. OK920/Dicke38 nur Vorschlag; keine Ausführungsfreigabe.
- R3 Nordkette3140+30+400Vorrat+20+600Kühlen+50=4240mm; Flügel1200×400, Spüle600×600 bei y1300..1900. Kühlnische700mm eng/kein Durchgang; Geräteöffnung/Wandblende prüfen. GSP450 nur optionaler Tausch des West45ers mit ungeklärtem Leitungsweg.
- R3 Nutzplatte geschätzt1,94m² ohne Gitter/Wandstreifen/Ecken/Funktionen; geometrisch nach Gitter2,02m². Quelle/Modultabelle/Rechnung/Heizdetail in `variante3-r3.html`.
- Anschlüsse, Brüstung und heutige Einrichtung unbekannt; alle Möbel Entwurf. Spüle in R2-1/3 West, R2-2/4/5 Ost, durchgehend 60-cm-Spülen-/Kochfeldmodule.
- Originaltüren maßgeblich: Ost öffnet oben angeschlagen in die Küche, Süd rechts angeschlagen ins Wohnen; alle Endentwürfe korrigiert.
- Historische R2-Einordnung: R2-4 flexibler Tisch, R2-2 Alternative, R2-5 bedingte Wohnraumerweiterung; aktuelle User-Auswahl ist R3/Variante3.
- Historische R2-Flächen:0,54/1,04/0,75/1,44/bedingt1,80m², Küche5 allein0,72. Keine belastbare Vorherfläche, kein belegter Gewinn zur heutigen Küche.
- Historischer R2-Stauraum einschließlich Spüle/Kochfeld: R2-1 vier Unterschränke+Ecke; R2-2 vier+flacher Südblock; R2-3 drei+zwei flache+zwei Eckzonen; R2-4/5 vier. Je ein50er Vorrats-/60er Kühl-Hochschrank; R2-5 bedingte Wohnmöbel.
- Unterschrankmodule gegenüber historischer Serie, jeweils ohne Eckzonen: 6→4 / 6→5 / 8→5 / 5→4 / 5→4 (R2-1..5); R2-1 enthält jetzt einen schmalen 30er, Vorrat überall 50 statt 60 cm. Kein belastbares Stauraumvolumen; unterschiedliche Breiten/Eck-/Sondertiefen beachten.

## Offene Punkte

- Aufmaß ausgewählter Variante3: Heizkörper samt Ventil, Fensterbank/Flügel, rechte Anschlüsse, konkrete Geräteöffnung; Tragkonzept/Gitter-Nettofläche. Keine weitere Grundsatzwahl offen.
- R2-1 nur 7 cm vor Westhülle; R2-2 Südblock mit 5/6-cm-Reserven; R2-3 Sondertiefe/1,05-m-Gasse; R2-4 0,88 m bei offener Osttür; R2-5 Statik/Öffnungsbreite/Wohnraum-Stellplatz/Wege ungeprüft. Nordost nur 2 cm neben Entwurfsreserve, tatsächliche Heizkörper-/Montageabstände prüfen.

## Reproduktion

`python3 zeichnung-r3.py` erzeugt den Patch für `variante3-r3.svg/html`; über `apply_patch` anwenden. `rsvg-convert -w 1800 variante3-r3.svg -o ausgabe/variante3-r3.png`; `xdg-open variante3-r3.html`. Sichtbeleg `scratchpad/sicht-r3.txt`, unabhängige Entwurfs-QM PASS in `scratchpad/qm-r3.txt`. Grundriss200px/m, Schnitt schematisch ohne Maßstab.

Historische R2-Reproduktion:

`python3 scratchpad/build-r2.py` erzeugt den Patch für `r2-1.svg/txt` bis `r2-5.svg/txt`; über `apply_patch` anwenden.

`rsvg-convert -w 1200 r2-1.svg -o scratchpad/r2-1.png`; analog R2-2 bis R2-5.

`python3 scratchpad/build-integration-r2.py` gibt einen Patch für `uebersicht-r2.svg` und `konzepte-r2.html` aus; über `apply_patch` anwenden. Ausschließlich neue R2-SVG/TXT werden eingebettet.

`rsvg-convert -w 1800 uebersicht-r2.svg -o ausgabe/uebersicht-r2.png`

`xdg-open konzepte-r2.html`

Aktuelle Sichtbelege: `scratchpad/r2-1.png` bis `r2-5.png`, `scratchpad/sicht-r2.txt`, `scratchpad/konzepte-r2.png`, `scratchpad/konzepte-r2-lang.png`. Unabhängige R2-Konzept-/Integrations-QM PASS in `scratchpad/qm-r2.txt`; keine offenen Defekte, keine Ausführungsfreigabe. Historische Berichte bleiben in `scratchpad/qm-v1.txt` bis `qm-v5.txt` und `scratchpad/schluss-qm.txt`; sie geben keine R2-Freigabe.

Fassungsbewahrung: `sha256sum -c scratchpad/r2-historische-sha256.txt` prüft die 13 unveränderten alten Artefakte. Historische Generatoren `scratchpad/build-integration.py` und ursprüngliche SVG/TXT nur zur Reproduktion der alten Serie verwenden.

## Änderungsprotokoll

- 30.11.2026: Mit `apply_patch` Projektgrundlage `vertrag.md`, `status.md`, `anforderung.md`, `README.md` angelegt; Quellplan unverändert.
- 30.11.2026: Mit `apply_patch` L-Küche in `v1.svg`, `v1.txt`, `scratchpad/sicht-v1.txt` und Referenzmuster in `vertrag.md` ergänzt; `rsvg-convert -w 1200 v1.svg -o scratchpad/v1.png` nach Sichtkorrektur erneut ausgeführt.
- 30.11.2026: Mit `apply_patch` `v2.svg/v2.txt` bis `v5.svg/v5.txt` und jeweilige Sicht-/QM-Berichte angelegt; `rsvg-convert -w 1200 vN.svg -o scratchpad/vN.png` je Entwurf vor/nach sichtbarer Iteration ausgeführt. Ost-/Südtür in `vertrag.md` und allen Entwürfen anhand Original korrigiert.
- 30.11.2026: Mit `apply_patch` `scratchpad/build-integration.py`, `uebersicht.svg`, `konzepte.html`, `scratchpad/sicht-integration.txt` angelegt und `README.md`, `status.md`, `../index.md` aktualisiert; `rsvg-convert -w 1800 uebersicht.svg -o ausgabe/uebersicht.png` zweimal ausgeführt, Tabellenkopf sichtbar verbessert. Chromium erzeugte Browser-Sichtbelege `scratchpad/konzepte.png` und `scratchpad/konzepte-lang.png`.
- 30.11.2026: Mit `apply_patch` `README.md`, `status.md`, `../index.md` nach Schluss-QM mit unabhängigen Teilprüfungen `scratchpad/schluss-qm.txt` auf fertig geprüfte Entwürfe gesetzt; keine Auswahl/Montagefreigabe, kein Commit.
- 30.11.2026: Mit `apply_patch` R2-Generatoren `scratchpad/build-r2.py`, `scratchpad/build-integration-r2.py`, `r2-1.svg/txt` bis `r2-5.svg/txt`, `konzepte-r2.html`, `uebersicht-r2.svg`, Sicht-/SHA256-Belege angelegt; `anforderung.md`, `README.md`, `status.md`, `../index.md` aktualisiert. Heizkörperreserve vollständig freigehalten, Spülen umgelegt, Flächen/Stauraum neu gerechnet. `rsvg-convert` erzeugte R2-Einzelbilder/Übersicht vor/nach sichtbarer Iteration, Chromium die Browserbelege. Alte Artefakte unverändert; kein Commit.
- 30.11.2026: Mit `apply_patch` `README.md`, `status.md`, `../index.md` nach unabhängiger R2-QM PASS (`scratchpad/qm-r2.txt`) finalisiert; Stauraumvergleich präzisiert, doppelte Änderungsrubrik in `anforderung.md` bereinigt. Keine Ausführungsfreigabe, kein Commit.
- 30.11.2026: Mit `apply_patch` `zeichnung-r3.py`, `variante3-r3.svg/html`, `scratchpad/sicht-r3.txt` angelegt und `README.md`, `anforderung.md`, `status.md`, `../index.md` auf ausgewählte R3-Vertiefung aktualisiert. `python3 zeichnung-r3.py` lieferte die angewandten SVG/HTML-Patches, `rsvg-convert -w 1800 variante3-r3.svg -o ausgabe/variante3-r3.png` vor/nach sichtbarer Korrektur ausgeführt; Chromium erzeugte `scratchpad/variante3-r3-browser.png`/`-lang.png`. Historische Zeichnungen unverändert; kein Commit.
- 30.11.2026: Mit `apply_patch` Spülenlabel in `zeichnung-r3.py` nach QM-Hinweis vom Osttürblatt in eigenes Modul verschoben, SVG/HTML regeneriert und PNG/Browserbild erneut angesehen; `README.md`, `status.md`, `../index.md` nach unabhängiger Entwurfs-QM PASS (`scratchpad/qm-r3.txt`) finalisiert. Keine Ausführungsfreigabe.
