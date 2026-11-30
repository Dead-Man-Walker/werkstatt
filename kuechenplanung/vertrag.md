# Küchenplanung v1

Ziel: fünf deutlich verschiedene Grundrisskonzepte für mehr freie Arbeitsfläche, Stauraum, effiziente Wege und elegante Gestaltung. Keine Kauf-/Ausführungsplanung. Keine Webrecherche nötig.

## Gelesene Grundlage

Eigene Wohnung W2, Plan-EG = 1. OG Vorderhaus, Hauptstraße 122. Aktuelle lokale Quelle `/home/kev/wissen/immobilien/gaiberg-hauptstr-122/bauplan/gaiberg122_eg.svg` (02.11.2026), Maße aus `plan_gaiberg122.py`, EG_M und eg(). PNG dort ist veraltet. Küchenraum ③: licht 4,24 m breit × 3,14 m tief = 13,31 m². Lokale Koordinaten: x von links, y von oben, Meter.

- Nordwand y=0: Fenster x=1,32..3,00. Brüstung, Heizkörper, Öffnungsflügel unbekannt.
- Westwand x=0: Tür zum Treppenhaus y=2,17..3,08; schwenkt in die Küche, Türbereich einschließlich Schwenkraum freihalten.
- Südwand y=3,14: Tür zum geplanten Wohnzimmer ⑤ bei x=1,72..2,56; rechts bei x=2,56 angeschlagen, öffnet ins Wohnzimmer. Vorgesehene Verbreiterung noch unbestimmt, Statik offen. Kein Konzept darf eine konkrete Öffnungsbreite als beschlossen darstellen.
- Ostwand x=4,24: Tür zum Flur bei y=1,99..2,90, übrige Wand geschlossen. Anschlag oben y=1,99, Tür schlägt nach links IN die Küche auf; Schwenkviertelkreis x=3,33..4,24/y=1,99..2,90 frei. Nebenraum ③a ist nicht Teil der Küche.
- Wasser/Abwasser, Steckdosen, Abluft, heutige Möblierung nicht dokumentiert. Spüle am Fenster ausschließlich Entwurfsannahme. Kupferspüle aus anderem Projekt nicht vorgegeben.
- Wohnraumerweiterung ⑤+⑥ und Ofen nur Absicht; kein Ofen im Küchenplan platzieren.

## Einheit und Ausgabe

Je Entwurf `vN.svg` (900×650, heller Hintergrund, maßstäblicher Raum mit 100px/m, Ursprung 150,140) und `vN.txt` (max. 20 Zeilen: Idee, konkrete Module/Positionen, nutzbare freie Platte als Schätzung mit Rechnung ohne Spüle/Herd/Hochschränke, Stauraum, Wege, Stil, Vorteile, Nachteile, Abhängigkeiten). SVG mit deutschen kurzen Labels, Fenster blau, Bestand dunkel, Möbel beige, freie Platte grün, Kochfeld/Spüle beschriftet. Alle Maße Entwurfsmaße; keine Bestandsanschlüsse behaupten. Explizit „Entwurf · Anschlüsse/Brüstung ungeprüft“. Keine Wände/Türen erfinden. Quelle klein am unteren Rand. Kurze Texte außerhalb Raum. SVG eigenständig, keine Imports. Render via `rsvg-convert -w 1200 vN.svg -o scratchpad/vN.png`, Bild ansehen, sichtbare Verbesserung ausführen und erneut rendern. Punktweise Sichtprüfung in `scratchpad/sicht-vN.txt` mit PASS/FAIL und konkret korrigiertem Punkt.

## Referenzmuster v1

Raumkontur 100 px/m ab (150,140), Ausgabe 900×650; Bestand dunkel, Fenster blau, Möbel beige, freie Platte grün. Titel und Entwurfsmaße außerhalb des Raums; Funktionslabels kurz am Modul, Türziele am Rand. Annahmen und Quelle am unteren Rand.

## Fünf Ansätze

1. L-Küche Nord+West, kompakter Hochschrankblock Nordost; Mitte frei, Bestandstüren erhalten. Referenz.
2. Zwei parallele Zeilen: Nord plus südlicher linker Arbeitsblock; keine Insel, klare Arbeitsgasse. Süd- und Westtür beachten.
3. U-Küche Nord+West+kurzer Halbinsel, zum Wohnen orientiert; südlichen Türweg freihalten, keine unrealistische Voll-U behaupten.
4. Nordzeile plus freistehender kompakter Arbeitstisch ohne Anschlüsse; umlaufende Wege und Türschwenk prüfen. Tisch bei Bedarf verschiebbar.
5. Offene Wohnküche: breite Öffnung zum Wohnzimmer als bedingte Option; Arbeits-/Stauraum in Wohnzimmer erweitern, Lage weiterer Möbel dort nicht als vermessen darstellen. Küchenraum mit Originalgeometrie, Erweiterung nur schematisch außerhalb. Mehr Platz auf Kosten von Wohnfläche/Bauaufwand.

## Abnahme

Je PASS/FAIL: Grundmaß, Fenster, beide Türen und östlicher Flurzugang, Türschwenk, plausibles Möbelmaß, belegte Gassenbreite, Funktion Kochfeld/Spüle/Kühlen, ehrliche Annahmen, lesbares Rendering, sichtbare Iteration. Kein Anspruch auf Montagefähigkeit. Prüfer prüft Original-SVG selbst und eine gerenderte Entwurfsvorschau; Bericht mit Belegen in `scratchpad/qm-vN.txt`.
