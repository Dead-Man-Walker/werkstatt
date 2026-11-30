# Gehämmerte Kupferspüle

Lichtes Becken ca. 600 × 440 × 150 mm; Boden, Wände und Auflagerand aus einem Hauptzuschnitt, Ecken hartgelötet.

## Stand (2026-11-30)

| Fassung | Inhalt | Status |
|---|---|---|
| v3 | `bauplan_v3.md`; Varianten A geneigter Boden, B flacher Boden, C mittige Mulde; Herstellungsgrenzen und 8-mm-Gefällebeispiel | aktuell; Variante noch nicht gewählt, keine Fertigungsfreigabe |
| v2 | `bauplan_v2.md`; Fachkorrekturen, 5-mm-Bodenmulde, Ventilaufnahme und Prüfablauf | durch v3 ersetzt; Muldenherstellung nicht als einfache Eigenbaulösung belegt |
| v1 | `bauplan_v1.md`, `zeichnung_v1.py`, `ausgabe/bauplan_v1.html`, zwei SVG-Zeichnungen | durch Text v2 ersetzt; Zeichnungen nur früheres Prinzip, Ablaufdetail nicht aktualisiert |
| Beschaffung v1 | [Preisvergleich 1,0/1,5 mm](beschaffung_v1.md); Metallparadies 207,42 € / ProKilo 314,31 € vor Versand | aktuell; Materialzustand/Versand noch nicht vollständig bestätigt |

## Entscheidungen

| Punkt | Entscheidung | Grund |
|---|---|---|
| Maße | innen 600 × 440 × 150 mm | User-Vorgabe |
| Herstellung | möglichst ein Bauteil, biegen und hartlöten | User-Vorgabe |
| Entwurf | senkrechte Wände, 25 mm Außenrand, weiches Cu-DHP 1,5 mm | Annahme: handwerklich biegbar, Auflage auf Rahmen |
| Eckverbindung | vier außenliegende Laschen, Randstöße von unten hinterlegt | Entwurfsentscheidung: Innenraum möglichst glatt, Kapillarlötung |
| Boden/Ablauf v3 | Variantenwahl offen; geneigter ebener Boden zur weiteren Planung empfohlen | kein großflächiges Treiben; Restwasser an tiefer Kante bleibt möglich. Mittige Mulde nur eine Alternative |
| Ablaufbefestigung | geklemmter 3½-Zoll-Siebkorb ohne Überlauf als Bauart vorgesehen | demontierbar; Produkt, Dichtprofil und Klemmbereich offen |
| Beschaffung | ein Blech 1000 × 850 mm; 1000 × 1000 mm als Ausweichformat | rechnerische Hülle 950 × 790 mm plus Arbeitsreserve |

## Offene Punkte

- Entwurf abnehmen; Rand/Einbauart, Materialdicke und Ablauf noch nicht bestätigt.
- Bodenvariante A/B/C auswählen. Bei A Ablauf nach hinten versetzen und Abwicklung, Biegewinkel, Wandhöhen sowie Kaufmaß neu prüfen; 8 mm auf 440 mm ist ein Beispiel, keine Festlegung. Bei B Restwasser bewusst akzeptieren; bei C Formverfahren praktisch klären.
- 1,5 mm ist kein nachgewiesenes Mindestmaß; 1,0 mm wird als Alternative geprüft. Keine Kaufentscheidung getroffen.
- Beschaffung: Metallparadies liefert R240 halbhart statt weich; ProKilo nennt keine eindeutige Sorte/Härte. Weiches Cu-DHP mit bestätigtem Onlinepreis nicht gefunden. Versandgesamtpreise aus Tarifen gerechnet, nicht im Warenkorb bestätigt; Lieferort/Abholradius offen.
- Endgültige Eckfreischnitte, Biegelinien und Lötspalt am Kupfer-Probestück festlegen; Zeichnung ist keine 1:1-Schnittschablone.
- Brennerleistung und vorhandene Spann-/Biegewerkzeuge unbekannt.
- Ablaufgarnitur, Lochmaß, Dichtsitz und Überlaufkonzept vor Lochschnitt auswählen.
- Nur Variante C: 5-mm-Gefälle ist Formziel, kein geprüfter Mindestwert; tiefste Kupferfläche wegen Ventilaufnahme unter ca. 155 mm. Zulässige Gesamttiefe und Bauraum für jede Variante klären.
- Konkrete Garnitur samt Materialverträglichkeit und Probe der geprägten Aufnahme erforderlich; Blechreserve für Ablaufmuster einplanen. Lebensmittelkontakt-/Reinigungsmittel-Eignung der gesamten Werkstoffkombination nicht nachgewiesen.
- Praktische Dichtheit, Bodenablauf und Tragfähigkeit erst am gebauten Becken prüfbar; bislang keine physische Prüfung.

## Reproduktion

Aktuellen Text in `bauplan_v3.md` lesen. Kein Renderer für v3; folgende Befehle reproduzieren ausschließlich die historische Darstellung v1.

Voraussetzungen: `python3` (Standardbibliothek), `rsvg-convert`, Browser. Im Projektordner ausführen:

```bash
python3 zeichnung_v1.py
rsvg-convert -w 1600 ausgabe/ansichten_v1.svg -o ausgabe/ansichten_v1.png
rsvg-convert -w 1600 ausgabe/zuschnitt_v1.svg -o ausgabe/zuschnitt_v1.png
xdg-open ausgabe/bauplan_v1.html
```

## Änderungsprotokoll

- 2026-11-30: Mit `apply_patch` die Fassung `bauplan_v3.md` aus v2 angelegt: drei Bodenvarianten, Herstellungsgrenzen, Empfehlung ohne Variantenwahl, 8-mm-Gefällebeispiel und notwendige Neuabwicklung ergänzt; Muldenbaufolge ausdrücklich Variante C zugeordnet. `README.md`, `anforderung.md` und `../index.md` aktualisiert.

- 2026-11-30: Mit `apply_patch` den vollständigen Textentwurf `bauplan_v2.md` aus v1 angelegt und um Material-/Lotkorrekturen, Rohblech-/Fertiggewicht, 5-mm-Gefälleboden, geformte Ventilaufnahme, Montage und Werkstückprüfungen ergänzt; `README.md`, `anforderung.md` und `../index.md` auf aktuellen Stand gebracht. Historische Zeichnungen unverändert, keine Fertigungsfreigabe, kein Commit/Push.

- 2026-11-29: Projekt angelegt; `anforderung.md`, `bauplan_v1.md`, `README.md`, `zeichnung_v1.py` geschrieben, `python3 zeichnung_v1.py` erzeugt SVG/HTML; `../index.md` ergänzt. Kein Commit, kein Push.
- 2026-11-29: Ausgangsentwurf anschließend mit `git commit -m 'Kupferspüle mit Bauplan und Blechbedarf anlegen'` als `b399865` committet.
- 2026-11-29: `beschaffung_v1.md` mit Preisvergleich, Quellen, Prüfstatus, korrigierten Recherchebefunden und Konfigurationsschritten angelegt; `README.md` und `../index.md` um Beschaffungsstand ergänzt.
