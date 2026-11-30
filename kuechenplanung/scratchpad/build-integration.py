from pathlib import Path
from html import escape
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ROWS = [
    ('1 · L-Küche', '1,44 m²', 'Freie Mitte', 'Eckzugriff; Leitungsführung prüfen'),
    ('2 · Zwei Zeilen', '1,40 m²', '2,09 m Arbeitsgasse', 'Südblock nur 70 × 45 cm; knappe Reserven'),
    ('3 · U / Halbinsel', '1,83 m²', 'Mehr Stauraum', '1,05 m Arbeitsgasse; Sondertiefe'),
    ('4 · Arbeitstisch', '1,80 m²', 'Verschiebbar; ohne Wandöffnung', '1,00 m Nord / 0,94 m Süd; Osttür offen 0,88 m'),
    ('5 · Wohnküche', '2,16 m² bedingt', 'Zusätzliche Wohnraumplatte', 'Küche allein 1,08 m²; Durchbruch/Stellplatz offen'),
]
ET.register_namespace('', 'http://www.w3.org/2000/svg')
svg = ET.Element('{http://www.w3.org/2000/svg}svg', width='1800', height='1950', viewBox='0 0 1800 1950')
def node(tag, **attrs):
    return ET.SubElement(svg, '{http://www.w3.org/2000/svg}'+tag, {k.replace('_','-'):str(v) for k,v in attrs.items()})
def label(x, y, value, size=22, weight='normal', color='#23302c'):
    el = node('text', x=x, y=y, font_family='DejaVu Sans, sans-serif', font_size=size, font_weight=weight, fill=color)
    el.text = value
node('rect', width=1800, height=1950, fill='#f4f2ed')
label(55,48,'Fünf Küchenkonzepte · Wohnung W2 / Raum ③',34,'bold')
label(55,80,'Konzeptskizzen · 4,24 × 3,14 m · Anschlüsse/Brüstung ungeprüft · Flächen geschätzt',21)
for i in range(1,6):
    x = 40 if i%2 else 930
    y = 100 + ((i-1)//2)*510
    node('rect', x=x, y=y, width=830, height=495, rx=14, fill='#faf9f6', stroke='#d8dcd4')
    child = ET.parse(ROOT/f'v{i}.svg').getroot()
    child.set('x',str(x+5)); child.set('y',str(y+2)); child.set('width','820'); child.set('height','490')
    svg.append(child)
label(970,1180,'Einordnung der Konzepte',28,'bold')
for y,text in [(1224,'1: ausgewogener Ausgangspunkt, freie Mitte.'),(1258,'4: mehr flexible Platte; Tisch ohne Anschlüsse.'),(1315,'3: mehr fester Stauraum, engere Arbeitsgasse.'),(1372,'5: bei geprüfter breiter Öffnung und Stellplatz.'),(1429,'Keine belastbare Vorherfläche dokumentiert:'),(1463,'Flächen sind Entwurfsschätzungen, kein belegter Gewinn.'),(1520,'Original: gaiberg122_eg.svg · 02.11.2026'),(1554,'Nebenraum ③a gehört nicht zur Küche.')]:
    label(970,y,text,20)
label(55,1655,'Vergleich · freie Platte ohne Spüle, Kochfeld und Hochschränke',25,'bold')
node('rect',x=55,y=1674,width=1685,height=36,fill='#e3eddf')
for x,text in [(65,'Konzept'),(365,'Freie Platte'),(675,'Schwerpunkt'),(1130,'Grenze / Abhängigkeit')]:
    label(x,1700,text,21,'bold')
for idx,row in enumerate(ROWS):
    y=1740+idx*35
    node('line',x1=55,y1=y+11,x2=1740,y2=y+11,stroke='#d8dcd4')
    for x,text in zip([65,365,675,1130],row):
        label(x,y,text,18)
label(55,1940,'Bestandsgeometrie aus lokalem Original; Wohnraumerweiterung nur schematisch und bedingt. Keine Ausführungsplanung.',18)
overview = ET.tostring(svg,encoding='unicode')
css = '''body{margin:0;background:#f4f2ed;color:#23302c;font:17px/1.6 system-ui,sans-serif}main{max-width:1250px;margin:auto;padding:42px 28px}h1{font-size:40px;line-height:1.2;margin:0 0 14px}h2{font-size:27px;margin:0 0 16px}p{margin:12px 0}a{color:#2e6954}header,.recommendation,article,.comparison{margin-bottom:30px}nav{display:flex;flex-wrap:wrap;gap:18px}article,.comparison,.recommendation{background:#faf9f6;border:1px solid #d8dcd4;border-radius:16px;padding:26px}.recommendation{border-left:7px solid #659477}article svg{display:block;width:100%;height:auto;max-width:1100px;margin:auto}details{margin-top:18px}summary{font-weight:650;cursor:pointer}.text p{margin:10px 0}table{width:100%;border-collapse:collapse;text-align:left}th,td{padding:13px 10px;border-bottom:1px solid #d8dcd4;vertical-align:top}.scroll{overflow:auto}.muted{color:#5a6861;font-size:15px}@media(max-width:650px){main{padding:24px 12px}h1{font-size:30px}article,.comparison,.recommendation{padding:16px}article svg{min-width:700px}.diagram{overflow-x:auto}table{min-width:780px}}'''
parts=['<!doctype html><html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Fünf Küchenkonzepte · W2</title><style>'+css+'</style><main><header><h1>Fünf Küchenkonzepte</h1><p>Wohnung W2 · Raum ③ · 4,24 × 3,14 m. Konzeptskizzen für Arbeitsfläche, Stauraum und freie Wege.</p><p class="muted">Quelle gelesen: lokaler Originalplan vom 02.11.2026. Alle Möbel Entwurf; Anschlüsse, Brüstung und heutige Einrichtung ungeprüft. Flächen geschätzt, kein belegter Vorhergewinn.</p><nav>'+''.join(f'<a href="#v{i}">Variante {i}</a>' for i in range(1,6))+'<a href="../../wissen/immobilien/gaiberg-hauptstr-122/bauplan/gaiberg122_eg.svg">Originalplan</a><a href="uebersicht.svg">Gesamtübersicht</a></nav></header>']
parts[0]=parts[0].replace('</style>','thead{background:#e3eddf}</style>')
parts.append('<aside class="recommendation"><h2>Einordnung der Konzepte</h2><p><strong>1 · L-Küche:</strong> ausgewogener Ausgangspunkt mit freier Mitte und kurzen Arbeitswegen; Eckzugriff prüfen. <strong>4 · beweglicher Arbeitstisch:</strong> mehr flexible Platte ohne Wandöffnung und ohne Anschlüsse am Tisch. In der Standposition: 1,00 m Nordgasse, 0,94 m Südgasse; bei offener Osttür 0,88 m an der Blattspitze.</p><p><strong>3 · Halbinsel:</strong> mehr fester Stauraum; 1,05 m Arbeitsgasse, Sondertiefe und Eckzugriff begrenzen die Nutzung. <strong>2 · zwei Zeilen:</strong> klare, weite Gasse, aber nur kurzer flacher Südblock mit knappen Türreserven. <strong>5 · Wohnküche:</strong> bei geprüftem Durchbruch und nachgewiesenem Wohnraum-Stellplatz; Breite der Öffnung unbestimmt. Die Wahl hängt von Aufmaß, Geräteöffnungen und gewünschter Bewegungsfreiheit ab.</p></aside>')
parts.append('<section class="comparison"><h2>Vergleich</h2><div class="scroll"><table><thead><tr><th>Konzept</th><th>Freie Platte, geschätzt</th><th>Schwerpunkt</th><th>Grenze / Abhängigkeit</th></tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+escape(c)+'</td>' for c in row)+'</tr>' for row in ROWS)+'</tbody></table></div><p class="muted">Spüle, Kochfeld und Hochschränke ausgeschlossen. Variante 5: 1,08 m² Küche plus bedingt 1,08 m² Wohnraum. Nebenraum ③a bleibt außerhalb der Küche.</p></section>')
for i,row in enumerate(ROWS,1):
    drawing=(ROOT/f'v{i}.svg').read_text().split('?>',1)[-1].strip()
    paragraphs=''.join('<p>'+escape(line)+'</p>' for line in (ROOT/f'v{i}.txt').read_text().splitlines() if line)
    parts.append(f'<article id="v{i}"><h2>{escape(row[0])}</h2><div class="diagram">{drawing}</div><details open><summary>Konzept, Maße und Grenzen</summary><div class="text">{paragraphs}</div></details><p class="muted"><a href="v{i}.svg">Einzelzeichnung</a> · <a href="v{i}.txt">Konzepttext</a></p></article>')
parts.append('<footer class="muted">Erstellt 30.11.2026 · Entwürfe, keine Montageplanung. Die Original-Südöffnung bleibt in allen Zeichnungen erhalten; breitere Öffnung und Wohnraumzusammenlegung sind ungeprüfte Optionen.</footer></main></html>')
outputs={'uebersicht.svg':overview,'konzepte.html':'\n'.join(parts)}
patch='*** Begin Patch\n'
for filename,content in outputs.items():
    destination=ROOT/filename
    if destination.exists():
        patch+=f'*** Update File: {destination}\n@@\n'+''.join('-'+line+'\n' for line in destination.read_text().splitlines())
        patch+=''.join('+'+line+'\n' for line in content.splitlines())
    else:
        patch+=f'*** Add File: {destination}\n'+''.join('+'+line+'\n' for line in content.splitlines())
patch+='*** End Patch\n'
print(patch,end='')
