# Revision 2 — Heizkörper

User-Vorgabe 30.11.2026: „Arbeite in deinen Plan mit ein, dass unter dem Fenster ein Heizkörper ist, der im entsprechend freibleiben muss“.

Gelesen/User-Angabe: Heizkörper unter Fenster. Breite/Tiefe/Höhe/Ventil unbekannt. Entwurfsreserve: x=1,22..3,12 m, y=0..0,60 m vor Nordwand vollständig frei von Schränken, Platte, Spüle und Geräten; Fenster x=1,32..3,00. Das ist KEIN bestätigtes Heizkörpermaß/Herstellerabstand. Heizkörper nur schematisch in Reserve, mit Beschriftung „Heizkörper · Maße offen“. Tatsächliche Breite kann größer sein: Aufmaßabhängigkeit ausdrücklich nennen. Fenster/Heizkörper nicht verändern, versetzen oder einbauen.

Geometrie/Türen laut `vertrag.md`, Ursprung150,140 bei100px/m bleiben. Vorherige Fassungen v1.svg bis v5.svg, Texte, konzepte.html, uebersicht.svg und ausgabe/uebersicht.png NICHT überschreiben. Neue Entwürfe `r2-1.svg/txt` bis `r2-5.svg/txt`, `konzepte-r2.html`, `uebersicht-r2.svg`, `ausgabe/uebersicht-r2.png`. Arbeitskopie vorhandenen Integrationsskripts als `scratchpad/build-integration-r2.py`; nur neue Dateien einlesen und erzeugen. Anforderungen/README/Status/Index auf r2 aktualisieren, alte Werte nur historisch. Änderungen per apply_patch, protokollieren. Kein Commit.

Änderung zusammenhängend über fünf Entwürfe: Nordzeile aufbrechen, Spüle aus Fensterzone entfernen, Kochfeld/Kühlen weiter plausibel verteilen. Alle fünf Grundideen erhalten soweit möglich; geänderte Namen ehrlich. Freie Plattenflächen aus tatsächlich grünen rechteckigen Flächen neu rechnen, Ecken nicht doppelt, ausgeschlossene Spüle/Kochfeld/Kühlgeräte. Alte Empfehlungen/Flächenangaben nicht übernehmen. Durchgehend 60cm tiefe Koch-/Spülenmodule als Konzept, keine unnötigen Sondermaße. Stauraumverlust durch Heizkörper offenlegen. Gassen/Engstellen gegen drei Türschwenke neu prüfen. Fensterzone auch nicht von Hängeschränken/Regal überbauen.

## Prüfumfang

Bestand gegen Original-SVG; Heizkörper gegen User-Angabe (Lage unter Fenster, freie Reserve in allen fünf). Jede Variante ansehen, nach erstem Render sichtbare Korrektur und erneut rendern. Belege `scratchpad/r2-N.png` und `scratchpad/sicht-r2.txt` mit PASS/FAIL je Variante zu Heizkörperreserve, Türen, Plattenrechnung, Lesbarkeit. Integration Browser/PNG ansehen. Unabhängiger Prüfer nachher: `scratchpad/qm-r2.txt`, Screenshot und konkrete Befunde. Keine Ausführungsfreigabe behaupten.

## Änderungsprotokoll

- 30.11.2026: Mit `apply_patch` `AGENTS.md` und `heizkoerper-r2.md` angelegt; User-Korrektur und gemeinsame Revision festgehalten.
- 30.11.2026: Mit `ln -s AGENTS.md /home/kev/werkstatt/kuechenplanung/CLAUDE.md` gemeinsame Regelquelle für beide Umgebungen verlinkt; `anforderung.md` mit `apply_patch` ergänzt.
