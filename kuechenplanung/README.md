# Küchenplanung

## Stand (2026-11-30)

| Fassung | Inhalt | Status |
|---|---|---|
| r2-1 bis r2-5 | Fünf revidierte Konzepte mit freier Heizkörperzone, neue Spülenlage | aktuell, unabhängige Konzept-QM PASS; keine Ausführungsfreigabe |
| konzepte-r2.html | Aktuelle Zeichnungen/Texte und neu berechneter Vergleich | aktuell, eigene und unabhängige Browser-Sichtprüfung PASS |
| uebersicht-r2.svg / ausgabe/uebersicht-r2.png | Aktuelle fünf Ansichten und Vergleich, 1800×1950 | aktuell, unabhängige Integrations-QM PASS |
| v1–v5, konzepte.html, uebersicht.svg / ausgabe/uebersicht.png | Erste Serie ohne Heizkörperberücksichtigung | historisch, unverändert bewahrt; durch R2 ersetzt |

## Entscheidungen

- Plan-EG entspricht eigener Wohnung im 1. OG Vorderhaus; Quelle und Grenzen in `vertrag.md`.
- Heizkörper unter Fenster laut User; Breite/Tiefe/Höhe/Ventil und notwendige Abstände unbekannt. Reserve x=1,22–3,12/y=0–0,60 m vollständig ohne Schränke, Platte, Geräte, Spüle oder Überbau; kein bestätigtes Heizkörpermaß. Tatsächlicher Heizkörper kann größer sein.
- Anschlüsse, Brüstung und heutige Einrichtung unbekannt; alle Möbel Entwurf. Spüle in R2-1/3 West, R2-2/4/5 Ost, durchgehend 60-cm-Spülen-/Kochfeldmodule.
- Originaltüren maßgeblich: Ost öffnet oben angeschlagen in die Küche, Süd rechts angeschlagen ins Wohnen; alle Endentwürfe korrigiert.
- Neue Einordnung: R2-4 plausibel stärkster Ausgangspunkt mit flexiblem Tisch; R2-2 ruhige Alternative; R2-5 bedingte Wohnraumerweiterung. L/U verlieren durch die freie Fensterzone viel Arbeitsfläche.
- Aktuelle freie Platte geschätzt: R2-1 0,54 / R2-2 1,04 / R2-3 0,75 / R2-4 1,44 / R2-5 bedingt 1,80 m², davon Küche 0,72 m². Keine belastbare Vorherfläche, kein belegter Gewinn zur heutigen Küche.
- Aktueller Küchen-Stauraum einschließlich Spüle/Kochfeld: R2-1 vier Unterschränke+Ecke; R2-2 vier+flacher Südblock; R2-3 drei+zwei flache+zwei Eckzonen; R2-4/5 vier. Je ein 50er Vorrats- und 60er Kühl-Hochschrank; R2-5 zusätzlich bedingte Wohnmöbel.
- Unterschrankmodule gegenüber historischer Serie, jeweils ohne Eckzonen: 6→4 / 6→5 / 8→5 / 5→4 / 5→4 (R2-1..5); R2-1 enthält jetzt einen schmalen 30er, Vorrat überall 50 statt 60 cm. Kein belastbares Stauraumvolumen; unterschiedliche Breiten/Eck-/Sondertiefen beachten.

## Offene Punkte

- Auswahl, Aufmaß der Anschlüsse/Fenster/Heizkörper, Gerätebedarf, Öffnung zum Wohnzimmer.
- R2-1 nur 7 cm vor Westhülle; R2-2 Südblock mit 5/6-cm-Reserven; R2-3 Sondertiefe/1,05-m-Gasse; R2-4 0,88 m bei offener Osttür; R2-5 Statik/Öffnungsbreite/Wohnraum-Stellplatz/Wege ungeprüft. Nordost nur 2 cm neben Entwurfsreserve, tatsächliche Heizkörper-/Montageabstände prüfen.

## Reproduktion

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
