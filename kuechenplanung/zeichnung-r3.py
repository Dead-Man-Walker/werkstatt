from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
GREEN, BEIGE, DARK = '#a4c9a6', '#e5d4b3', '#263b33'
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1500" viewBox="0 0 1600 1500">', '<rect width="1600" height="1500" fill="#faf9f6"/>', '<g font-family="DejaVu Sans, sans-serif" fill="#263b33">']
def line(x1,y1,x2,y2,color='#6c8178',width=1.5,dash=False):
    parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"'+(' stroke-dasharray="6 4"' if dash else '')+'/>')
def txt(x,y,value,size=18,bold=False,color=DARK):
    parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{"bold" if bold else "normal"}" fill="{color}">{escape(value)}</text>')
def box(x,y,w,h,fill,stroke='#957e5c',dash=False):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"'+(' stroke-dasharray="6 4"' if dash else '')+'/>')
def mmrect(x,y,w,h,fill,stroke='#957e5c',dash=False):
    box(100+x*.2,170+y*.2,w*.2,h*.2,fill,stroke,dash)
def dim(x1,y1,x2,y2,label):
    line(x1,y1,x2,y2)
    if y1==y2:
        line(x1,y1-5,x1,y1+5); line(x2,y2-5,x2,y2+5); txt((x1+x2)/2-24,y1-9,label,15)
    else:
        line(x1-5,y1,x1+5,y1); line(x2-5,y2,x2+5,y2); txt(x1+10,(y1+y2)/2,label,15)
txt(55,55,'Variante 3 · U-Küche mit Spüle rechts',34,True)
txt(55,87,'R3 · genauerer Möbelentwurf · alle Maße mm · kein Aufmaß / keine Ausführungsfreigabe',19)
txt(100,119,'Nordkette: 3140 Platte + 30 Blende + 400 Vorrat + 20 Trennung + 600 Kühlen + 50 Wandblende = 4240',17)
txt(1050,119,'Draufsicht: 200 px/m',17)
dim(100,148,948,148,'4240')
mmrect(0,0,600,600,BEIGE)
mmrect(600,0,600,600,BEIGE)
mmrect(1200,200,1940,400,GREEN)
mmrect(1200,0,120,200,GREEN)
mmrect(3000,0,140,200,GREEN)
mmrect(1320,0,1680,50,BEIGE)
mmrect(1320,50,1680,150,'#dae1df','#6a8278')
for x in range(1350,3000,60):
    line(100+x*.2,183,100+x*.2,207,'#7b9690',2)
mmrect(3140,0,30,600,'#c4bcae')
mmrect(3170,0,400,600,'#d1b992')
mmrect(3570,0,20,600,'#c4bcae')
mmrect(3590,0,600,600,'#d1b992')
mmrect(4190,0,50,600,'#c4bcae')
mmrect(0,600,600,600,GREEN)
mmrect(0,1200,600,450,GREEN)
mmrect(0,1650,600,400,BEIGE)
mmrect(600,1650,600,400,GREEN)
mmrect(1200,1650,600,400,GREEN)
mmrect(3640,1300,600,600,BEIGE)
box(843,454,90,70,'none',DARK)
parts.append('<g fill="none" stroke="#263b33" stroke-width="2"><circle cx="280" cy="230" r="26"/><circle cx="280" cy="230" r="13"/></g>')
box(100,170,628,120,'none',DARK)
txt(345,242,'Heizkörper darunter · Front unten frei',16)
txt(345,267,'Gitterfeld 1680 × 150 · netto offen',15)
txt(240,315,'Kochfeld 600',16)
txt(742,228,'Vorrat',14)
txt(744,251,'400',14)
txt(833,228,'Kühlen',16)
txt(846,252,'600',15)
txt(115,343,'Auszüge',16)
txt(122,367,'600',16)
txt(113,433,'Auszug 450',15)
txt(111,455,'GSP nur Option',14)
txt(235,548,'Flügel 1200 × 400',16)
txt(840,542,'Spüle 600',14)
parts.append('<g fill="none" stroke="#283a33" stroke-width="9" stroke-linecap="square"><path d="M100 170 H364 M700 170 H948 M100 170 V604 M100 786 V798 M100 798 H444 M612 798 H948 M948 170 V568 M948 750 V798"/></g>')
line(364,170,700,170,'#4f9bc3',9)
parts.append('<g fill="none" stroke="#718584" stroke-width="2" stroke-dasharray="7 5"><path d="M100 786 H282 M100 604 A182 182 0 0 1 282 786"/><path d="M612 798 V966 M444 798 A168 168 0 0 0 612 966"/><path d="M948 568 H766 M948 750 A182 182 0 0 1 766 568"/></g>')
parts.append('<g fill="none" stroke="#b17f46" stroke-width="2" stroke-dasharray="6 4"><path d="M938 290 V410 M818 290 A120 120 0 0 0 938 410"/><rect x="220" y="410" width="120" height="90"/></g>')
txt(767,379,'kein Durchgang',13)
dim(757,290,757,430,'700')
dim(960,430,960,550,'600')
dim(55,170,55,798,'3140')
dim(373,290,373,500,'1050')
dim(440,580,440,798,'1090')
dim(460,603,766,603,'1530 bei offener Osttür')
txt(450,420,'GSP offen: 600 tief,',14,color='#9b6e3c')
txt(450,442,'nur Tauschoption',14,color='#9b6e3c')
txt(53,824,'Treppe',16)
txt(954,780,'Flur',16)
txt(481,995,'Wohnen · Bestandsöffnung 840',16)
txt(1025,172,'Module / Fronten',24,True)
notes=[
    'Nordplatte 3140 × 600, bis Trennblende.',
    'Nordwest: Ecke 600 + Kochfeld 600.',
    'Offene Überbrückung: x 1200–3140.',
    'West: 600 Auszug + 450 Auszug,',
    'dann Ecke 600 × 400, Flügel 1200 × 400.',
    'Ostspüle: x 3640–4240 / y 1300–1900.',
    'Nur 90 Rest vor Osttür; kein GSP dort.',
    'Kühlfront: Anschlag rechts, 90° gezeigt.',
    '700 Nische, offen nur ca. 100 bis Spüle.',
    '50 zur Ostwand: gerätespezifisch prüfen.',
    'Kühlauszüge / größere Türwinkel offen.',
    'GSP 450 ersetzt nur West-Auszug 450.',
    'Leitungen aus rechtem Anschlussbereich',
    'nicht gelöst; Herstellerlängen prüfen.',
    'Kein Schlauch vor Heizkörper führen.',
]
for j,n in enumerate(notes): txt(1025,210+j*29,n,17)
txt(1025,693,'Freie Nutzplatte geschätzt: 1,94 m²',21,True)
txt(1025,724,'Ohne Gitter / schmalen Wandstreifen,',17)
txt(1025,750,'Spüle, Kochfeld, Ecken, Hochschränke.',17)
txt(1025,787,'Orange gestrichelt: optionale offene Fronten.',16,color='#9b6e3c')
txt(70,1040,'Heizkörper / Platte · Schnitt A–A, schematisch, ohne Maßstab',23,True)
line(110,1080,110,1390,DARK,5)
line(110,1390,760,1390,DARK,3)
box(110,1105,540,22,BEIGE)
box(150,1105,135,22,'#dae1df')
box(150,1200,120,145,'#d7bda8','#a37b5e',True)
line(270,1220,305,1220,'#a37b5e',3)
line(305,1220,305,1234,'#a37b5e',3)
parts.append('<path d="M320 1350 V1160 M313 1170 L320 1160 L327 1170 M220 1180 V1080 M213 1090 L220 1080 L227 1090" fill="none" stroke="#729d9a" stroke-width="3"/>')
line(110,1145,140,1145,'#7a8d82',3)
line(110,1185,140,1145,'#7a8d82',3)
txt(352,1093,'OK Platte 920 · Dicke 38 vorgeschlagen',17)
txt(352,1148,'UK Platte 882; Fensterflügel/Brüstung offen',17)
txt(352,1195,'Luftspalt = 882 − gemessene HK-Oberkante',17)
txt(352,1225,'HK-Breite/Tiefe/Höhe/Ventil: unbekannt',17)
txt(352,1262,'Front + unterer Lufteintritt frei, kein Sockel',17)
txt(352,1292,'Gitter demontierbar; Nettoquerschnitt offen',17)
txt(352,1322,'Wand-/Seitentragung: Statik/Material offen',17)
txt(352,1352,'Keine Last auf Heizkörper; Skizzenhalter ungeprüft',17)
txt(900,1050,'Vor Bestellung aufmessen',23,True)
for j,n in enumerate(['Heizkörper samt Ventil und Anschlussseite.', 'Fensterbank / Flügelkante / Arbeitshöhe.', 'Rechte Wasser-/Abwasserlage und Höhen.', 'Wände, Zargen, Sockel, Gerätefronten.', 'Kühlgerät: Türwinkel, Anschlag, Auszugweg.', 'Gitter und Tragkonzept mit Herstellern.', 'GSP-Schlauchweg / Abfluss bleiben optional.']): txt(900,1090+j*32,n,18)
txt(70,1440,'Grün: geschätzte Nutzplatte · Beige: Möbel/Funktion/Ecke · Grau: Lüftungsfeld · Maße Möbelentwurf',18)
txt(70,1472,'Quelle: gaiberg122_eg.svg (02.11.2026), User-Vorgabe 30.11.2026; Anschlüsse/Heizung/Fenster ungeprüft.',15)
parts.append('</g></svg>')
svg='\n'.join(parts)
modules=[
 ('Nordwest-Ecke','x 0–600 / y 0–600','600','600','Eckzone; Platte nicht gerechnet','Entwurf; Zugriff offen'),
 ('Kochfeld','x 600–1200 / y 0–600','600','600','Kochfeld-Unterschrank','Entwurf; Geräteöffnung prüfen'),
 ('HK-Überbrückung','x 1200–3140 / y 0–600','1940','600','Platte, darunter frei','Tragung/Heizkörpermaße ungeprüft'),
 ('Trennblende','x 3140–3170 / y 0–600','30','600','Abschluss zur Arbeitsplatte','Entwurf; Seitenaufbau abgleichen'),
 ('Vorrat-Hochschrank','x 3170–3570 / y 0–600','400','600','Vorrat; Front nach Süden','Gerätemaße/Fronttyp offen'),
 ('Zwischenblende','x 3570–3590 / y 0–600','20','600','Trennung Vorrat/Kühlen','Keine zugesagte Montagefuge'),
 ('Kühl-Hochschrank','x 3590–4190 / y 0–600','600','600','Kühlen, Front Süd','Anschlag rechts/90° nur Vorschlag'),
 ('Wandblende','x 4190–4240 / y 0–600','50','600','Reserve gegen Ostwand','Gerätespezifische Öffnung ungeprüft'),
 ('West-Auszug','x 0–600 / y 600–1200','600','600','Geschirr/Töpfe','Entwurf statt früherer Spüle'),
 ('West-Auszug schmal','x 0–600 / y 1200–1650','450','600','Vorräte; optional GSP450-Tausch','Basis Stauraum; Leitungen offen'),
 ('West-Südecke','x 0–600 / y 1650–2050','400 an West','600','Eckzone, Fläche ausgeschlossen','Zugriff/Frontaufteilung offen'),
 ('Flügel A/B','x 600–1800 / y 1650–2050','2 × 600','400','Flache Unterschränke','Sondertiefe; keine Sitzplätze'),
 ('Spüle rechts','x 3640–4240 / y 1300–1900','600 an Ost','600','Spülenunterschrank, Front West','Rechte Anschlüsse laut User; genaue Lage offen'),
]
table=''.join('<tr>'+''.join('<td>'+escape(v)+'</td>' for v in row)+'</tr>' for row in modules)
css='body{margin:0;background:#f4f2ed;color:#263b33;font:17px/1.6 system-ui,sans-serif}main{max-width:1420px;margin:auto;padding:36px 24px}h1{font-size:36px;line-height:1.25}h2{font-size:25px}section{background:#faf9f6;border:1px solid #d9ded6;border-radius:14px;padding:24px;margin:24px 0}.drawing{overflow:auto}.drawing svg{display:block;width:100%;height:auto;min-width:1050px}table{width:100%;border-collapse:collapse;min-width:1000px}td,th{text-align:left;vertical-align:top;padding:11px;border-bottom:1px solid #d8ddd4}th{background:#e3eddf}.scroll{overflow:auto}a{color:#2e6954}.note{border-left:5px solid #b4865e;padding-left:18px}li{margin:10px 0}'
html=f'''<!doctype html><html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Variante 3 · U-Küche mit Spüle rechts</title><style>{css}</style><main>
<h1>Variante 3 · U-Küche mit Spüle rechts</h1><p>R3 · Vertiefung der ausgewählten U-Grundform. Durchgehende Nordplatte über dem Heizkörper mit vorgeschlagenem Lüftungsfeld; davor und darunter frei. Raummaße aus Originalplan; sämtliche Möbel-, Platten- und Gittermaße sind Entwurf, keine gemessenen Einbaumaße.</p>
<p class="note">Aufmaß noch offen. Keine ausreichende Heizleistung, Lüftungsfläche, Plattentragfähigkeit oder Geräteöffnung nachgewiesen. Die Maßketten sind eine prüfbare Anordnung, keine Bestellliste.</p>
<section class="drawing">{svg}</section>
<section><h2>Module und Positionen</h2><p>Lokale Koordinaten in mm, x von links, y von oben. Tiefe jeweils Gesamt-Entwurfsmaß, nicht zugesagte Korpus-/Service-/Plattenmaße. Hochschrankhöhen und Sockelaufbau noch offen.</p><div class="scroll"><table><thead><tr><th>Modul</th><th>Lage</th><th>Breite mm</th><th>Tiefe mm</th><th>Funktion</th><th>Status</th></tr></thead><tbody>{table}</tbody></table></div></section>
<section><h2>Maßketten und Bedienräume</h2><ul>
<li>Nord: 3140 Platte + 30 Trennblende + 400 Vorrat + 20 Zwischenblende + 600 Kühlen + 50 Wandblende = 4240 mm. Blenden sind vorgeschlagene Reserven; Wandlot, Seitenteile, Griffe, tatsächliche Geräte und Herstellerabstände können die Kette ändern.</li>
<li>West: 600 Eckzone + 600 Auszug + 450 Auszug + 400 Südecke = 2050 mm. Bis Westtürbeginn bei 2170 mm bleiben 120 mm; Hülle der einwärts öffnenden Tür x 0–910 / y 2170–3080 frei.</li>
<li>Flügel: 1200 × 400 mm bei x 600–1800 / y 1650–2050. Nord-Arbeitsgasse 1650−600=1050 mm, Südquerweg 3140−2050=1090 mm. Flügelspitze bis offener Osttürblattspitze 3330−1800=1530 mm. Offene Geräte/Auszüge können die Gassen zeitweise sperren.</li>
<li>Ost: Nordblock bis y 600, danach 700 mm Bediennische, Spüle y 1300–1900, 90 mm bis Osttürbeginn y 1990. Spüle samt Platte bleibt bei x 3640–4240 vor dem Türschwenkbereich y 1990–2900. Die 90 mm sind unbesetzter Wandrest, keine nachgewiesene Montagefuge.</li>
<li>Kühlfront nach Süden: rechter Anschlag bei x 4190, 90° schematisch dargestellt; 600-mm-Blatt reicht bis y 1200, vor Spüle bleiben nominell 100 mm. Die 700-mm-Nische ist eng und kein Durchgang. Zugriff auf Kühlauszüge, erforderlicher Öffnungswinkel und 50-mm-Wandabstand nicht bewiesen; erst mit konkretem Gerät prüfen. Vorratsfront liegt links außerhalb der Ostspüle, Fronttyp/Griffe offen.</li>
<li>Basis: West-Auszug 450, kein Geschirrspüler zugesagt. Optionaler Tausch gegen GSP 450: Frontöffnung nach Osten, angenommene Türprojektion 600 mm bis x 1200 / y 1200–1650; im Plan orange. Leitungs-/Schlauchweg aus rechtem Anschlussbereich über mehrere Meter, Herstellerlängen, Abfluss und Kollisionen ungeprüft. Kein Schlauch im freien Heizkörperfront-/Lufteintrittsbereich. Rechts verbleibt kein zusätzlicher regulärer GSP-Stellplatz.</li>
</ul></section>
<section><h2>Arbeitsfläche und Stauraum</h2><p>Nordüberbrückung 1,940×0,600=1,164 m². Vorgeschlagenes Gitterfeld 1,680×0,150=0,252 m² abziehen; geometrische freie Nordplatte 0,912 m². Zusätzlich schmalen 50-mm-Wandstreifen hinter dem Gitter 1,680×0,050=0,084 m² nicht als brauchbare Arbeitsfläche ansetzen: Nord netto geschätzt 0,828 m².</p><p>West 1,050×0,600=0,630 m², Flügel 1,200×0,400=0,480 m². Nutzplatte zusammen 0,828+0,630+0,480=1,938 ≈ <strong>1,94 m²</strong>; geometrisch nach Gitter, vor Wandstreifenabzug 2,022 ≈ 2,02 m². Beide Eckzonen, Kochfeld, Spüle und Hochschränke ausgeschlossen. Loch-/Gitterfeld wird vollständig als Arbeitsfläche abgezogen; tatsächlicher freier Luft-Nettoquerschnitt davon unabhängig und unbekannt. Nutzbarkeit der Überbrückung bleibt von Tragung/Heizung abhängig.</p><p>Stauraum: Kochfeld-Unterschrank, West-Auszüge 600+450, zwei flache 600er im Flügel, Spülenmodul sowie zwei ungeklärte Eckzonen; Vorrat-Hochschrank 400 und Kühl-Hochschrank 600. GSP-Option verdrängt den West-450er. Unter dem Heizkörperabschnitt keine Schränke. Ablauf: Kochzone links, zusätzliche Vorbereitung über offenem Heizkörperbereich, Spülen rechts; das verbindet mehr Platte mit längeren Nasswegen.</p></section>
<section><h2>Heizkörper und durchgehende Platte</h2><ul>
<li>Plattenoberkante 920 mm und Dicke 38 mm ausschließlich Vorschlag; Unterkante daraus 882 mm. Freier Abstand = 882 mm minus gemessene Heizkörperoberkante. Fensterbank-/Flügelhöhe, Ventil und realer Vorsprung unbekannt; keine passende Einbauhöhe behauptet.</li>
<li>Überbrückung x 1200–3140 bleibt von Schränken/Fronten/Sockel/Rückwand frei. Heizkörper darf keine Plattenlast tragen. Wandkonsolen oder seitliche Tragprofile nur Konstruktionsansatz: Material, Wandbefestigung, Lasten, Spannweite und Durchbiegung ungeprüft; keine endgültigen Trägerquerschnitte festgelegt. Ventil-/Reinigungszugang und unterer Luftzutritt müssen frei bleiben.</li>
<li>Demontierbares Gitter-/Schlitzfeld x 1320–3000 / y 50–200, 1680×150 mm, nur vorgeschlagener Bruttoausschnitt. Schlitzanzahl/-breite und freier Nettoquerschnitt nicht dimensioniert. Lage/Breite erst nach Heizkörperaufmaß; Ausschnitt schwächt Platte und muss mit Tragkonzept und Plattenhersteller abgestimmt werden.</li>
<li>Gelesen am 30.11.2026: <a href="https://www.purmo.com/de-de/service-support/haeufig-gestellte-fragen/">Purmo FAQ, Abschnitt Heizkörperverkleidungen</a>: ausreichender Freiraum über/unter dem Heizkörper und ungestörte Luftzirkulation erforderlich. Daraus folgt keine Freigabe dieser Arbeitsplatte oder des Gitters; spezifische Vorgaben des vorhandenen Heizkörpers fehlen.</li>
</ul></section>
<section><h2>Noch benötigtes Aufmaß</h2><p>Heizkörperbreite/-vorsprung/-oberkante einschließlich Ventil; lichte Fensterbank-/Flügelhöhe; rechte Wasser-/Abwasserposition und Höhen; Wandmaße/Lot/Zargen; konkrete Koch-/Kühl-/GSP-Geräte samt Öffnungs-/Leitungsanforderungen. Aus den Messwerten folgen endgültige Plattenhöhe, Gitterlage, Träger und Blenden. Alte R2-Zeichnungen bleiben historisch unverändert.</p><p><a href="variante3-r3.svg">Einzelzeichnung</a> · <a href="../../wissen/immobilien/gaiberg-hauptstr-122/bauplan/gaiberg122_eg.svg">Originalplan</a></p></section></main></html>'''
outputs={'variante3-r3.svg':svg,'variante3-r3.html':html}
patch='*** Begin Patch\n'
for filename,content in outputs.items():
    target=ROOT/filename
    if target.exists():
        patch+=f'*** Update File: {target}\n@@\n'+''.join('-'+s+'\n' for s in target.read_text().splitlines())
    else:
        patch+=f'*** Add File: {target}\n'
    patch+=''.join('+'+s+'\n' for s in content.splitlines())
print(patch+'*** End Patch')
