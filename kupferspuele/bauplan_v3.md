# Kupferspüle – Bauplan v3

Status: Variantenvergleich vom 2026-11-30, keine Variantenwahl oder Fertigungsfreigabe. Ersetzt bauplan_v2.md als Textgrundlage; SVG/HTML v1 zeigen den früheren Stand. Die folgenden Grundmaße und Abwicklung stammen vom Muldenentwurf; für einen geneigten Boden neu auslegen. Maße in mm. User-Vorgaben: lichte Beckenmaße ca. 600 × 440 × 150; möglichst ein Bauteil, Biegen und Hartlöten. Alle weiteren Maße sind Entwurfsannahmen. Rechenprüfung ersetzt keine Werkstattprobe.

## Konstruktion

- Senkrechte Wände; Boden und vier Wände zusammenhängend. Vier obere Streifen nach außen biegen: umlaufender Auflagerand 25, ab innerer Wandebene gemessen. Fertiges Außenmaß nominell 650 × 490; Arbeitsplattenausschnitt erst am fertigen Becken abnehmen.
- Materialvorschlag: Kupferblech Cu-DHP/CW024A, weichgeglüht, unbeschichtet, Dicke 1,5. Werkstoffzustand beim Händler ausdrücklich angeben. Dicke ist eine Entwurfswahl, kein nachgewiesener Festigkeitswert.
- Boden-Wand-Innenradius als Startwert 6, Rand-Innenradius 3; reale Radien hängen von Werkzeug und Probe ab. Keine scharf eingekerbten Biegelinien.
- Vier Laschen an den Enden der langen Wände nach außen um die kurzen Wände legen. Ziel: ca. 10 wirksame Überlappung; zunächst 15–20 Material stehen lassen, nach Biegeprobe anpassen. Laschen außen, durchgängige Lötfuge innen ohne offenen Schmutzspalt.
- Lange Randstreifen reichen seitlich je 25 über die Wand hinaus und bilden die vier Randecken mit. Kurze Randstreifen stoßen daran. Vier Stöße am Rand mit ca. 15–20 breiten Kupferstreifen aus Verschnitt unterlegen und hartlöten. Hauptschale bleibt ein Bauteil; kleine Hinterlegungen sind zusätzliche Teile.
- Die drei zusammentreffenden Flächen an jeder unteren Ecke brauchen angepasste Freischnitte und Laschenenden. Nicht einfach vier Rechtecke bis zum Boden ausschneiden: sonst entstehen Löcher an den Radien. Erst eine Ecke mit Bodenradius und Lasche in Originaldicke herstellen. Falls die Ecke nur mit großem Lotklumpen dicht wird: Passung überarbeiten; nötigenfalls kleiner angeformter Kupferflicken aus Verschnitt als ausdrücklich zusätzliche Komponente.
- Rand umlaufend auf tragfähigem Rahmen/Arbeitsplatte lagern, befestigen und abdichten; Beckenboden zusätzlich über passend geformte, feuchtebeständige Auflagen stützen, Ablauf zugänglich halten. Ca. 39,6 l geometrischer Inhalt ohne Radien/Gefälle; Wasser allein knapp 40 kg, dazu Becken und Nutzlast. Randblech allein ist kein nachgewiesener Lastträger.

## Kaufmaß und Rechnung

Nominelle Hüllmaße bei ideal scharfen Biegungen, noch keine Fertigungsabwicklung:

| Richtung | Rechnung | Ergebnis |
|---|---|---:|
| Länge | 600 + 2 × 150 + 2 × 25 | 950 |
| Breite | 440 + 2 × 150 + 2 × 25 | 790 |
| Arbeitsreserve | 25 je Längsende, 30 je Breitenende | +50 / +60 |
| Kaufzuschnitt | 950 + 50; 790 + 60 | **1000 × 850** |

**Kaufvorschlag: 1 × Kupferblech 1000 × 850 × 1,5 mm, Cu-DHP weichgeglüht.** Falls nur Tafeln verfügbar: 1000 × 1000 × 1,5 mm oder größeren Händlerzuschnitt. Beschaffungsstand siehe beschaffung_v1.md; Sorte/Zustand und Versand noch offen, kein Kauf freigegeben. 1000 × 800 ist für diesen Entwurf ohne verlässlich bestimmte Abwicklung zu knapp; 900 × 740 enthält keinen Rand und keine Arbeitsreserve.

Die Laschen und Randverlängerungen liegen in den vier ansonsten ausgeschnittenen Eckbereichen; sie vergrößern die 950 × 790-Hülle nicht. Hinterlegungen und Probestücke aus ausreichend großen Eckresten gewinnen. Nicht sämtliche Eckreste vor der Probe fertig ausschneiden.

Fläche Kaufblech 0,85 m²; Masse mit angesetzter Kupferdichte 8960 kg/m³: 0,85 × 0,0015 × 8960 = **11,424 kg**. Quadrattafel 1 m²: 13,44 kg. Idealisiertes Beckenblech ohne Radien, Laschen und Hinterlegungen: Boden 0,264 + Wände 0,312 + Rand (0,650 × 0,490 − 0,600 × 0,440) 0,0545 = **0,6305 m²**, ca. 8,47 kg. Differenz zum Kaufblech ist Verschnitt/Arbeitsreserve, kein vollständiger Abfall.

Biegeradien und Materialdicke verändern die Abwicklung. Für einen 90°-Bogen gilt als Modell BA = π/2 × (r + K × t); K ist hier nicht gemessen. Deshalb keine scheinpräzisen CNC-Biegelinien: Kaufmaß enthält Reserve, endgültige Linien durch Probestreifen und Soll-Innenmaß bestimmen. Hammerschlag nur flach; tiefes Treiben, große Rundungen, schräg ausladende Wände oder ein umgelegter Saum sind in diesem Kaufmaß nicht bemessen.

## Boden und Ablauf

### Varianten und Herstellbarkeit

Korrektur des bisherigen Entwurfs: Eine mittige, gleichmäßig entwässernde Mulde aus 1,5-mm-Kupfer ist mit „Hammer und Holzform“ noch nicht praktisch ausführbar beschrieben. Der Boden muss räumlich umgeformt werden; bloßes Herunterdrücken der Mitte kann Wellen und Gegenfälle erzeugen. Mit unbekannter Werkzeugausstattung und ohne Formprobe ist diese Bauweise keine belegte einfache Eigenbaulösung.

| Variante | Herstellung | Vorteile | Grenzen |
|---|---|---|---|
| A: ebener, nach hinten geneigter Boden | Gefälle durch Zuschnitt und Biegewinkel; Bodenfläche bleibt eben, oberer Rand waagerecht | Keine großflächige Mulde treiben; für weitere Planung mit einfachen Biegewerkzeugen bevorzugt | Ablauf nach hinten versetzen; Wandhöhen, Biegewinkel, Ecklaschen und Abwicklung ändern. Wasser läuft zur hinteren Kante, nicht automatisch seitlich zum Ablauf. Restwasser dort möglich |
| B: ebener Boden ohne geplantes Gefälle | Einfache Biegeform mit gleich hohen Wänden | Geringster Formaufwand; mittiger Ablauf möglich | Restwasser akzeptieren und auswischen; Welligkeit durch Fertigung/Löten kann Pfützen verstärken |
| C: mittige Mulde, bisheriger Entwurf | Räumliches Treiben mit abgestimmter Gegenform oder Herstellung durch Blechbetrieb | Gefälle aus allen Richtungen zum mittigen Ablauf möglich | Höherer Formaufwand; Erfahrung, Werkzeug und Probe erforderlich. Gleichmäßiger Ablauf nicht durch die Beschreibung allein nachgewiesen |

Empfehlung: Variante A weiter ausarbeiten, wenn begrenztes Restwasser entlang der tiefen Kante akzeptabel ist. Variante B ist die einfachste Alternative bei bewusst akzeptiertem Auswischen. Variante C nur mit geklärtem Formverfahren oder externer Fertigung. Der User hat die Aufnahme der Varianten beauftragt, noch keine ausgewählt.

### Variante A: geometrisches Beispiel, keine Schnittschablone

Beispielannahme: über 440 mm horizontale Beckentiefe 8 mm nach hinten abfallen, entsprechend etwa 1,82 % beziehungsweise 1,04°. Bei waagerechtem Auflagerand wäre die vordere Wand nominell 150 mm, die hintere 158 mm hoch; die seitlichen Wandhöhen gehen entsprechend ineinander über. Die Bodenfläche wird schräg eingebaut, nicht zur Mulde gehämmert. Das gesamte Becken samt Auflagerand schrägzustellen ist nicht vorgesehen.

Bei senkrechten Vorder-/Rückwänden sind deren Winkel zum Boden nicht beide 90°; die seitlichen Randlinien und Eckanschlüsse müssen zur Neigung passen. Die vorhandenen Biegelinien und der 950 × 790-mm-Hüllansatz dürfen deshalb nicht unverändert übernommen werden. Kaufmaß 1000 × 850 mm erst nach Variantenwahl und neuer Abwicklung bestätigen.

Ablauf hinten vorsehen; Abstand zur Wand erst nach Flanschdurchmesser, Werkzeugzugang und Platz für Gegenbefestigung/Siphon bestimmen. Die bisherige mittige Position 300 / 220 gilt hier nicht. Ein einzelnes Längsgefälle liefert keinen gezielten Quertransport entlang der hinteren Kante. Ein zusätzliches Quergefälle, eine Sammelrinne oder lokale Mulde wäre eine weitere Konstruktion, im Beispiel nicht enthalten.

### Ablaufaufnahme bei allen Varianten

Der Ventilflansch darf möglichst keine aufstehende Schwelle bilden. Auch A und B lösen die örtliche Ventilaufnahme nicht automatisch: Passende Garnitur und Dichtkontur auswählen, Aufnahme separat am Probestück erproben. Für B gehören verbleibendes Restwasser und Auswischen zum Konzept; bei A ist Restwasser an der hinteren Kante möglich. Die unten geforderte pfützenfreie Ablaufprobe ist daher das Ziel für C, keine bereits zugesicherte Eigenschaft aller Varianten.

### Variante C: bisherige Form und Höhen

Bisheriger Vorschlag für Variante C, noch nicht am Werkstück erprobt: mittiger, herausnehmbarer 3½-Zoll-Siebkorb; mechanisch geklemmte Ablaufgarnitur ohne Überlauf, keine eingelötete Ablaufleitung. Ablaufachse 300 / 220 von den inneren Wandebenen. Ein konkretes Produkt ist noch nicht ausgewählt; 3½ Zoll bezeichnet die Ventilgröße, nicht ein verbindliches Lochmaß.

Der Boden wird als flache, gerundete Mulde aus demselben Blech geformt. Vom umlaufenden Boden-Wand-Übergang fällt er in allen Richtungen zur Ablaufzone. Vier gedachte Gefällefelder helfen beim Kontrollieren; keine eingeschnittenen Diagonalen, keine zusätzlichen Bodennähte und keine scharfen Falzrippen. Eine bloße Delle direkt am Ablauf genügt nicht: Auf dem übrigen flachen Boden bliebe Wasser stehen.

Höhenbezug: Oberseite des Auflagerands = 0; Boden an der Wand nominell 150 mm darunter. Ziel für den Zulauf unmittelbar außerhalb der örtlichen Ventilaufnahme: 5 mm tiefer, also etwa 155 mm unter Rand. Die 5 mm ersetzen die bisherige Spanne 3–5 mm als eindeutigen Formzielwert; kein nachgewiesenes Mindestgefälle. Bezogen auf die Strecke zur mathematischen Bodenmitte ergeben sich etwa 1,67 % längs, 2,27 % quer und 1,34 % entlang der längsten Diagonale. Zur tatsächlichen Ablaufzone sind die Wege kürzer. Diese Zahlen beschreiben nur die Zielgeometrie; lokale Gegenfälle und Hammerschlagmulden sind gesondert auszuschließen.

Unter dem Ventilflansch liegt eine zusätzlich abgesenkte, ebene Ringfläche. Deren Tiefe ergibt sich aus Flanschprofil und gegebenenfalls oberer Dichtung in montiertem Zustand. Der wasserführende Eintritt des montierten Ventils darf gegenüber dem angrenzenden Boden keine aufstehende Schwelle bilden. Die tiefste Kupferfläche liegt deshalb voraussichtlich unter 155 mm; genaue Tiefe erst mit gewähltem Ventil festlegen. Falls 150 mm eine absolute Maximaltiefe sein soll, müssen die Wände kürzer werden. Freiraum unter dem Becken umfasst zusätzlich Ventilkörper, Anschluss und Siphon.

### Ventilaufnahme und Dichtung

Vor dem Hauptzuschnitt Ablaufgarnitur samt Herstellerzeichnung und Montageanleitung beschaffen und am Probestück prüfen:

| Benötigte Angabe | Zweck |
|---|---|
| Lochdurchmesser, Toleranz und Kontur | Endgültiger Lochschnitt; kein pauschales 90-mm-Loch |
| Flanschdurchmesser und Unterseitenprofil | Form der örtlichen Vertiefung und Werkzeugkontur |
| Vorgesehene obere Abdichtung, untere Dichtung und Gegenstück | Reihenfolge und Dichtflächen nach Hersteller |
| Zulässige Beckenblechdicke/Klemmbereich | Eignung für 1,5-mm-Kupfer und tatsächliche Form |
| Kontaktwerkstoffe und Eignung für Kupferbecken | Werkstoffverträglichkeit statt bloßer Farbwahl |
| Anschlussgewinde und erforderliche Bauhöhe | Passender Siphon, Montage- und Reinigungszugang |

Die glatte ringförmige Dichtzone muss auf beiden Blechseiten zur Garnitur passen; keine Hammerschläge, Grate, radialen Riefen oder Lötstellen dort. Eine konisch geprägte Standardaufnahme darf nicht durch eine beliebige ebene Delle ersetzt werden: Das ausgewählte Ventil bestimmt die Gegenform. Außen an die Ringfläche schließt ein weicher Übergang zum Gefälleboden an; keine umlaufende Rinne außerhalb des Flanschs erzeugen.

Ventil einsetzen und mit seiner vorgesehenen Gegenbefestigung klemmen, nicht an das Becken löten. Dichtungen, Dichtstoff und Anzug ausschließlich nach Anleitung; kein pauschaler Silikonauftrag. Gegenstück und Form müssen die Klemmkraft aufnehmen, ohne das weiche Blech einzuziehen. Siphon spannungsfrei anschließen; Rohrleitung separat halten, keine Seitenkräfte in den Ablauf einleiten. Ablaufgarnitur ohne Überlaufanschluss bevorzugen; ein vorhandener Anschluss müsste herstellerkonform verschlossen werden.

Kein Überlauf vorgesehen. Ein geschlossener Stopfen und weiterlaufendes Wasser können das Becken überfüllen; ein Überlauf wäre eine eigene Planergänzung mit zusätzlicher Öffnung und Leitung.

### Herstellung der Bodenform C – ungeprüfter Verfahrensansatz

1. Zuerst an einem ausreichend großen Reststück die komplette lokale Ventilaufnahme aus 1,5-mm-Kupfer herstellen und das echte Ventil montieren. Profil, Dichtheit und schwellenfreien Zulauf prüfen. Die Materialreserve für dieses Muster vor dem Zerlegen der Eckreste einplanen; reicht sie nicht, zusätzliches Probenblech beschaffen.
2. Für den noch flach zugänglichen Hauptzuschnitt eine glatte Holz-Gegenform mit flacher Mulde und geschütztem Boden-Wand-Übergang herstellen. Boden mit Holz-/Kunststoffhammer in kleinen, verteilten Schritten formen; keine tiefe Einzeldelle durch konzentrierte Schläge. Werkzeugkontur durch Schablonen prüfen. Holzformen ausschließlich zum kalten Formen benutzen.
3. Gefälle mit Längs-, Quer- und Diagonalschablonen gegen den 5-mm-Zielwert kontrollieren. Tiefer dekorativer Hammerschlag am Boden ist ungünstig; bevorzugt Wände strukturieren, Boden nur flach und mit anschließender Ablaufkontrolle. Umformen vor dem endgültigen Anreißen der Wände: Die Mulde verändert die Abwicklung geringfügig.
4. Lokale Ventilaufnahme mit zur Garnitur passender Ober-/Unterform prägen. Zunächst ohne endgültiges Ablaufloch; ein verfahrensbedingt benötigtes Pilotloch muss vollständig innerhalb des späteren Ausschnitts liegen. Boden gegen Verzug unterstützen, Dichtzone glatt halten.
5. Wände und Rand formen, Ecken löten. Danach Bodenform und Randebene erneut kontrollieren und gegebenenfalls kalt richten. Erst anschließend endgültiges Ablaufloch schneiden, entgraten und Ventil montieren.
6. Becken auf endgültiger Unterstützung ausrichten. Bodenauflagen an die fertige Mulde anpassen; keine starre ebene Platte darunterpressen. Ablauf, Klemmteile und Siphon müssen zugänglich bleiben.

### Abnahme am Werkstück

- Mit montiertem, geschlossenem Ventil auf endgültiger Unterstützung füllen; Ecknähte, Ventildichtung und Anschlüsse getrennt auf Leckagen prüfen, anschließend über Nacht kontrollieren.
- Ventil öffnen und mit Wasser aus allen vier Ecken sowie entlang der Wände prüfen. Keine zusammenhängenden Pfützen, Gegenfälle oder ein stehenbleibender Wasserring am Flansch; einzelne Benetzungstropfen sind davon zu unterscheiden.
- Bei Flanschstau zuerst Aufnahmeprofil/Einbauhöhe korrigieren, nicht das ganze Becken schräg stellen. Bei Bodenpfützen betroffene Fläche nachformen. Nach jeder Nacharbeit Dichtheits- und Ablaufprobe wiederholen.
- Belastbarkeit mit festgelegter Gebrauchslast und endgültigen Auflagen separat prüfen. Bisher keine geprüfte Tragfähigkeit oder Dauerbeständigkeit; die Wasserprobe allein weist diese nicht nach.

## Werkzeuge und Baufolge

Bisherige Baufolge für Variante C. Vor Umsetzung von A oder B sind variantenspezifischer Zuschnitt und Baufolge festzulegen; insbesondere entfällt dort das großflächige Treiben der Mulde.

Benötigt: Blechschere/Nibbler oder geeignete Säge, Feilen, stabile Spannwangen mit gerundeter Kante, Schraubzwingen, Holz-/Kunststoffhammer, glatter polierter Treibhammer, stabile Gegenform, ausreichend leistungsfähiger Hartlötbrenner, feuerfeste Unterlage, Fixierung, passendes Silberhartlot/Flussmittel. Eine kleine Elektronik-Lötstation reicht nicht. Lange 1,5-mm-Kupferkanten erfordern eine verwindungssteife Spannvorrichtung; Machbarkeit mit vorhandenen Werkzeugen noch offen.

1. Pappmodell der Kreuzform samt Laschen und Randverlängerungen falten; Kollisionen beim Biegen prüfen. Dann aus einem Eckrest ein Kupfer-Eckmuster mit Bodenradius, Wandlasche und Rand herstellen. Freischnitt so klein wie möglich und an den tatsächlichen Radius angepasst; komplette Ecke dicht löten. Kupferprobe bestimmt Biegekorrektur und Lötspalt.
2. Rechteckiges Kaufblech zunächst vollständig behalten. Hauptflächen anreißen, Rohkontur mit Randreserve markieren; Eckreste nur so weit entnehmen, dass die Probe und der spätere Laschenzuschnitt möglich bleiben. Innenflächen flach hämmern, solange gut zugänglich; Biege-, Löt- und Dichtzonen glatt lassen. Nach dem Hämmern neu vermessen und die endgültigen Bezugslinien anreißen.
3. Mit Gegenform das flache Bodengefälle und die Ventilaufnahme gemäß Abschnitt „Boden und Ablauf“ herstellen. Bei starker Verfestigung fachgerecht zwischenglühen; nach Glüh-/Lötvorgängen bleibt Kupfer weicher. Keine planmäßige großflächige Streckung in dieser Abwicklung.
4. Obere Randstreifen und Ecklaschen vorformen, solange frei zugänglich. Danach Wände stufenweise hochbiegen, lange Seiten zuerst, kurze Seiten einpassen. Herausnehmbaren Formklotz/Spannwangen verwenden; keine durch geschlossene Wände gefangene Biegevorrichtung. Innenmaße, Diagonalen und Randebene prüfen.
5. Außenlaschen anlegen, ohne den Kapillarspalt zuzupressen. Kontaktflächen metallisch blank und entfettet. Ein bleifreies, cadmiumfreies Silberhartlot mit Herstellerfreigabe für Werkstoff und vorgesehenen Einsatz wählen; Ag 155 ist ein möglicher Lötwerkstoff, keine pauschale Lebensmittelkontaktfreigabe. Passendes Flussmittel nach Datenblatt. Lötspalt und Arbeitstemperatur richten sich nach dem ausgewählten Produkt.
6. Ecken einzeln auf feuerfester Vorrichtung hartlöten, diagonal wechseln, Form prüfen; vorhandene Nähte beim Weiterlöten nicht wieder aufschmelzen. Die dünne Schale kann sich verziehen. Nicht auf Holzform löten. Schutzbrille, Lüftung/Absaugung und Brandschutz; Flussmittelreste anschließend vollständig nach Herstellerangabe entfernen.
7. Randstöße unterlegen und hartlöten, Rand eben richten, erst jetzt auf Endmaß beschneiden. Außenkanten entgraten/abrunden. Keine zusätzliche Saumfalzung eingeplant.
8. Ablaufgarnitur anpassen, Dichtsitz prüfen, Loch herstellen und entgraten; Ablauf montieren. Schale auf endgültiger Unterstützung mit Wasser füllen, alle Nähte und Anschlüsse auf trockenem Untergrund auf Leckagen prüfen, zunächst kurz, anschließend über Nacht. Danach vollständig ablaufen lassen, stehende Pfützen markieren und Form nacharbeiten. Dichtheits- und Ablaufprobe nach jeder Nacharbeit wiederholen.

## Varianten und Grenzen

| Variante | Vorteil | Nachteil / Einordnung |
|---|---|---|
| 1,5 mm, integrierter Rand, Außenlaschen | guter Kompromiss für den Entwurf; Hauptschale einteilig | Eckmuster und stabile Spannvorrichtung erforderlich; Empfehlung |
| 1,0 mm | leichter zu biegen, ca. 7,62 kg Kaufblech | leichter verformbar, mehr Verzug; nur mit geeigneter Unterstützung, hier nicht bevorzugt |
| 2,0 mm | widerstandsfähiger gegen Dellen | ca. 15,23 kg Kaufblech, höhere Biegekräfte und Wärmebedarf |
| Rand separat anlöten | Schale leichter zu kanten | weitere Bauteile und lange Naht; widerspricht Ziel möglichst einteilig |
| Ecken stumpf hartlöten | keine Laschen | kleine Fügefläche, anspruchsvollere Passung; nicht bevorzugt |
| Nahtlos treiben / tiefziehen | keine Ecknähte | deutlich höherer Formaufwand; nicht gewählte Bauweise |

Keine praktische Fertigung oder Dichtheit nachgewiesen. Dieser Plan legt Geometrie, Einkaufsreserve und Baufolge fest; Eckmuster und Ablaufteil bleiben notwendige Fertigungsgrundlagen.

## Gelesene Quellen (2026-11-29)

- Kupferverband, Verarbeitung: https://kupfer.de/kupferwerkstoffe/verarbeitung/?lang=en — Seite abgerufen; allgemeiner Hintergrund zur Kupferverarbeitung, keine Freigabe dieses Eigenbaus.
- Johnson Matthey, SILVER-FLO: https://matthey.com/products-and-markets/pgms-and-circularity/pgm-industrial-products/metal-joining/silver-flo-filler-metals-new-page — Seite abgerufen; Ag 155/Silver-flo 55, Zusammensetzung 55 Ag / 21 Cu / 22 Zn / 2 Sn, Schmelzbereich 630–660 °C, cadmiumfrei, für Kupfer geeignet. Keine geprüfte Freigabe für diese Spüle abgeleitet.
- CDA-Formability-Seite nicht abrufbar (HTTP 401), nicht als Beleg verwendet. Dickenwahl, Radien, Überlappung und Reserven sind eigene Entwurfsannahmen.

## Fachabgleich und Korrekturen (2026-11-30)

Status: Quellen im Volltext gelesen; Massen nachgerechnet; Empfehlungen sind planerische Bewertungen, keine Werkstattprüfung.

- Cu-DHP R220 bleibt für Handformung und Hammerschlag bevorzugt. R240 ist eine Werkzeug-/Verfahrensalternative, keine automatische Verbesserung des fertigen Beckens; Hartlöten erweicht die erhitzten Zonen. 1,5 mm bleibt Entwurfswahl, 1,2 mm ist kein belegtes Mindestmaß.
- Kupferinstitut, Datenblatt Stand 2005: bei dünnem R240-Blech A50 mindestens 8 %, nicht 15 %; H065 65–95 HV. Festigkeitszustand R und Härtezustand H nicht als zwei unabhängig zugesicherte Bestellmerkmale behandeln. E-Modul dort 110 GPa geglüht, 132 GPa kaltumgeformt. Werkstoffdaten ersetzen keinen Tragfähigkeitsnachweis.
- Bei 30 mm Rand ergibt sich eine nominelle Hülle von 960 × 800 mm. Deren Masse bei 1,5 mm und 8940 kg/m³ beträgt 10,30 kg; die idealisierte fertige Schale ohne Laschen und Lot etwa 8,61 kg. Unser 25-mm-Rand bleibt unverändert. Die bisherige Rechnung mit 8960 kg/m³ ergibt 8,47 kg statt 8,46 kg; diese kleine Dichteannahme ist für die Beschaffung unerheblich.
- Silberhartlot Ag 155: Schmelzbereich 630–660 °C; Ag 145: 640–680 °C. Schmelzbereich nicht mit Arbeitstemperatur gleichsetzen. Für den Entwurf weiter geeignetes bleifreies/cadmiumfreies Silberhartlot bevorzugen; konkrete Einsatzfreigabe für die Spüle offen.
- CuP 179 = L-CuP6, Arbeitstemperatur ca. 760 °C; CuP 279 = L-Ag2P, ca. 740 °C; CuP 281 = L-Ag5P, ca. 710 °C. Laut Hersteller bei Kupfer–Kupfer ohne Flussmittel möglich; Einsatz für schwefelhaltige Medien ausgeschlossen. CuP deshalb erst nach anwendungsbezogener Klärung als Alternative auswählen. Keine Zusage einer unsichtbaren oder identisch patinierenden Naht.
- Spaltmaß, Flussmittel und Rückstandsentfernung nach konkretem Produktdatenblatt; „0,05–0,2 mm exakt“ und „heißes Wasser reicht immer“ sind keine allgemeinen Fertigungsvorgaben. Dasselbe gilt für die Brennerauswahl: Gasname allein belegt die ausreichende Wärmeeinbringung nicht.
- Überlappte Hartlötverbindung bleibt bevorzugt. Stumpfstoß erfordert anspruchsvollere Passung; Weichlöten wäre eine gesondert auszulegende Alternative, kein bloßer Lotaustausch. Ein bleifreies Trinkwasserlot allein belegt nicht die Eignung der gesamten Spüle.
- Ungeklärt bleibt die Eignung der gesamten Werkstoffkombination aus blankem Kupfer, Lot, Ablauf und Reinigungsmitteln für die geplante Küchennutzung. Keine pauschale Lebensmittelkontaktfreigabe aus den Werkstoffnamen ableiten.

### Ergänzende gelesene Quellen

Alle am 2026-11-30 im Volltext abgerufen; Herstellerdaten gelten für die genannten Produkte, nicht als Freigabe des Eigenbaus.

- Kupferinstitut, Cu-DHP: https://kupfer.de/wp-content/uploads/2019/11/Cu-DHP.pdf
- Johnson Matthey, Ag 155/Ag 145: https://matthey.com/products-and-markets/pgms-and-circularity/pgm-industrial-products/metal-joining/silver-flo-filler-metals-new-page
- Armin Hain, CuP 179: https://www.armin-hain.de/web/hartlote/phosphorhaltige_kupferlote/CuP_179-CP_203-L-CuP6-760.pdf
- Armin Hain, CuP 279: https://armin-hain.de/web/hartlote/phosphorhaltige_kupferlote/Technisches-Datenblatt-Hartlot-AH-SiKuP-2-Kupfer-Messing-Bronze-CuP-279-CP-105-L-Ag2P-Armin-Hain-Loettechnik.pdf
- Armin Hain, CuP 281: https://www.armin-hain.de/web/hartlote/phosphorhaltige_kupferlote/CuP_281-CP_104-L-Ag5P-710.pdf
