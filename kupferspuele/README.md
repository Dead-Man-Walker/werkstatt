# Gehämmerte Kupferspüle

Lichtes Becken ca. 600 × 440 × 150 mm; Boden, Wände und Auflagerand aus einem Hauptzuschnitt, Ecken hartgelötet.

## Stand (2026-11-29)

| Fassung | Inhalt | Status |
|---|---|---|
| v1 | `bauplan_v1.md`, `zeichnung_v1.py`, `ausgabe/bauplan_v1.html`, zwei SVG-Zeichnungen; Kaufmaß 1000 × 850 × 1,5 mm | aktuell; Entwurf zur Vorlage, nicht abgenommen |

## Entscheidungen

| Punkt | Entscheidung | Grund |
|---|---|---|
| Maße | innen 600 × 440 × 150 mm | User-Vorgabe |
| Herstellung | möglichst ein Bauteil, biegen und hartlöten | User-Vorgabe |
| Entwurf | senkrechte Wände, 25 mm Außenrand, weiches Cu-DHP 1,5 mm | Annahme: handwerklich biegbar, Auflage auf Rahmen |
| Eckverbindung | vier außenliegende Laschen, Randstöße von unten hinterlegt | Entwurfsentscheidung: Innenraum möglichst glatt, Kapillarlötung |
| Beschaffung | ein Blech 1000 × 850 mm; 1000 × 1000 mm als Ausweichformat | rechnerische Hülle 950 × 790 mm plus Arbeitsreserve |

## Offene Punkte

- Entwurf abnehmen; Rand/Einbauart, Materialdicke und Ablauf noch nicht bestätigt.
- Endgültige Eckfreischnitte, Biegelinien und Lötspalt am Kupfer-Probestück festlegen; Zeichnung ist keine 1:1-Schnittschablone.
- Brennerleistung und vorhandene Spann-/Biegewerkzeuge unbekannt.
- Ablaufgarnitur, Lochmaß, Dichtsitz und Überlaufkonzept vor Lochschnitt auswählen.
- Praktische Dichtheit, Bodenablauf und Tragfähigkeit erst am gebauten Becken prüfbar; bislang keine physische Prüfung.

## Reproduktion

Voraussetzungen: `python3` (Standardbibliothek), `rsvg-convert`, Browser. Im Projektordner ausführen:

```bash
python3 zeichnung_v1.py
rsvg-convert -w 1600 ausgabe/ansichten_v1.svg -o ausgabe/ansichten_v1.png
rsvg-convert -w 1600 ausgabe/zuschnitt_v1.svg -o ausgabe/zuschnitt_v1.png
xdg-open ausgabe/bauplan_v1.html
```

## Änderungsprotokoll

- 2026-11-29: Projekt angelegt; `anforderung.md`, `bauplan_v1.md`, `README.md`, `zeichnung_v1.py` geschrieben, `python3 zeichnung_v1.py` erzeugt SVG/HTML; `../index.md` ergänzt. Kein Commit, kein Push.
