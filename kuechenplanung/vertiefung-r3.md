# R3 — Variante 3 vertiefen

User 30.11.2026: „Variante (3) kommt in Frage, nur mit Spüle rechts wegen Anschlüssen und eine durchgängige Arbeitsplatte über dem Heizkörper (vor dem Heizlörper frei, oben Lüftungsschlitze). Gehe nächher auf diese Variante ein mit genaueren Maßen“.

Aktuelle Projektregel AGENTS.md angepasst; alte R2-Dateien erhalten. Ab jetzt Variante3 ausgewählt zur Vertiefung, keine Ausführungsfreigabe. Angefragtes Aufmaß (Heizkörperbreite/Vorsprung/Oberkante, Fensterbankhöhe, rechte Anschlüsse) noch offen; ohne Antwort weiter mit ausdrücklich vorgeschlagenen Möbelmaßen. Keine Messwerte erfinden. Raum und Bestandsöffnungen aus vertrag.md und Original-SVG, nicht aus eigenen Zwischenfassungen.

## Entwurfsziel und Vorschlag

U-Grundform West+Nord+kurzer Flügel erhalten, Spüle zusätzlich rechts. Lokale Koordinaten x links/y oben in mm. Raum4240×3140. Nordplatte durchgehend über Fenster/Heizkörper bis Hochschrankblock, nicht durch Kühl-Hochschrank hindurch. Links/oben600 tief; Flügel1200×400 bei x600..1800/y1650..2050. Links Auszugsmodule statt alter Spüle. Kochfeld Nordwest. Rechts Nassbereich oberhalb Osttür, möglicher schmaler Geschirrspüler als Option/Annahme. Kühlschrank/Vorrat sowie Blenden/Frontkollisionen ausdrücklich planen, Mindestrestmaße nicht blind als Montagefugen behandeln. Raum-/Türlagen Planbestand, alle Möbel und Plattenhöhen Entwurf.

Heizkörperfront/unterer Lufteintritt/Ventil zugänglich, kein durchgehender Sockel/Schrank/Rückwand vor Heizkörper. Platte an Wand/seitlichen Möbeln tragen, keine Last auf Heizkörper, Überbrückung konstruktiv ungeprüft. Lüftungsauslass über Heizkörper, demontierbares Gitter/Schlitzfeld; Maße nur Vorschlag, freier Nettoquerschnitt ungeprüft, nicht feste Leistungszusage. Größere Ausschnitte berücksichtigen Plattenfestigkeit; Hersteller/Plattenmaterial bestimmen Tragkonstruktion. Höhenzeichnung: Oberkante Platte etwa920mm nur Entwurfsannahme, Dicke z.B.38mm nur Vorschlag; Abstand = Unterkante Platte minus gemessene Heizkörperoberkante bleibt offen. Fensterflügel/Brüstung unbekannt.

Gelesene Primärquelle selbst abgerufen 30.11.2026: Purmo FAQ `https://www.purmo.com/de-de/service-support/haeufig-gestellte-fragen/`, Abschnitt „Verursachen Heizkörperverkleidungen Wärmeverlust?“: ausreichend Freiraum oben/unten, sonst volle Wärmeleistung nicht garantiert. Dort Daumenregel TC=D×1,1 für Abstand unter Fensterbank; KEINE Freigabe unserer Arbeitsplatte/Gitter und keine allgemeine Norm. Quelle in HTML als Link, spezifische Herstellerangaben des vorhandenen Heizkörpers ausstehend. Keine pauschal ausreichende Schlitzbreite behaupten.

## Deliverable

`variante3-r3.svg`: gut lesbare detaillierte Draufsicht + separater schematischer Heizkörper-/Plattenschnitt, klarer Maßstab für Grundriss, Schnitt mit unbekannten Maßen gekennzeichnet. Lieber größeres Blatt statt gedrängter Texte. Titel userfreundlich „Variante 3 · U-Küche mit Spüle rechts“.

`variante3-r3.html`: Zeichnung eingebettet, genaue Modultabelle (Lage/Breite/Tiefe/Funktion/Status), Raumketten und Gassen, neue Arbeitsflächenrechnung mit Abzug Gitter, netto Nutzfläche nur als Schätzung ohne Ecken/Funktionsmodule, Stauraum-/Ablaufbeschreibung, Heizdetail/Unterstützung, verbleibende Aufmaße. Keine Ausweitung in fünf Konzepte, keine neuen Grundsatzoptionen. `zeichnung-r3.py` als reproduzierbare Quelle; Änderungen per apply_patch. `ausgabe/variante3-r3.png`; Sichtiteration dokumentiert `scratchpad/sicht-r3.txt`. Original und gerendertes Endbild ansehen, nach erster Sicht sichtbare Verbesserung und erneut rendern. HTML in Browser rendern/ansehen.

Doku README/anforderung/status/index aktualisieren (zuvor *.md auflisten); Protokoll Datei-/Befehlsnamen. Keine historischen Zeichnungen überschreiben. Unabhängige QM beauftragt Hauptagent nach fertigem Entwurf; anhand Original/User-Vorgabe, tatsächlicher Geometrie/Flächenrechnung, Ventil-/Luftwege als ungeprüft, kein falscher Fertigungsanspruch. Hohe Präzision in Zahlen ≠ gemessen.

## Änderungsprotokoll

- 30.11.2026: `AGENTS.md` mit `apply_patch` auf User-Vorgabe Platte über Heizkörper/Spüle rechts aktualisiert; `vertiefung-r3.md` angelegt.
