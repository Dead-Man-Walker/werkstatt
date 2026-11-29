from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'ausgabe'
OUT.mkdir(exist_ok=True)

def start(title, subtitle):
    return [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="900" viewBox="0 0 1200 900">
    <style>text{{font-family:DejaVu Sans,sans-serif;fill:#21333d;font-size:17px}} .title{{font-size:30px;font-weight:bold}} .small{{font-size:14px}} .dim{{stroke:#324c60;stroke-width:1.3;fill:none}} .fold{{stroke:#2476aa;stroke-width:2;stroke-dasharray:8 5;fill:none}}</style>
    <rect width="1200" height="900" fill="#fffdf8"/>
    <text x="40" y="48" class="title">{title}</text><text x="40" y="80">{subtitle}</text>''']

def rect(p,x,y,w,h,fill='#e1ac83',stroke='#744d36'):
    p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')

def line(p,x1,y1,x2,y2,cls='dim'):
    p.append(f'<path d="M{x1},{y1} L{x2},{y2}" class="{cls}"/>')

def txt(p,x,y,s,cls=''):
    p.append(f'<text x="{x}" y="{y}" class="{cls}">{escape(s)}</text>')

def dh(p,x1,x2,y,label):
    line(p,x1,y,x2,y)
    for x in (x1,x2): line(p,x,y-6,x,y+6)
    p.append(f'<text x="{(x1+x2)/2}" y="{y-10}" text-anchor="middle">{label}</text>')

def dv(p,x,y1,y2,label):
    line(p,x,y1,x,y2)
    for y in (y1,y2): line(p,x-6,y,x+6,y)
    txt(p,x+10,(y1+y2)/2,label)

def save(p,name):
    p.append('</svg>')
    (OUT/name).write_text('\n'.join(p))

p=start('Kupferspüle · Ansichten v1', 'Entwurf zur Vorlage · alle Maße mm · Innenmaße vom User, weitere Maße Entwurfsannahmen')
txt(p,50,125,'DRAUFSICHT · nominelle Geometrie')
rect(p,80,180,650,490)
rect(p,105,205,600,440,'#f5dfc5')
rect(p,111,211,588,428,'#f9eedf','#c99972')
for x in (105,705):
    for y1,y2 in ((180,205),(645,670)): line(p,x,y1,x,y2)
p.append('<circle cx="405" cy="425" r="35" fill="white" stroke="#547589" stroke-width="2" stroke-dasharray="5 4"/>')
line(p,360,425,450,425);line(p,405,380,405,470)
txt(p,255,500,'Ablauf mittig: Position 300 / 220')
txt(p,255,525,'Kreis nur Symbol, Lochmaß offen')
dh(p,105,705,160,'600 innen'); dv(p,750,205,645,'440 innen')
dh(p,80,730,705,'650 außen, mit 25 Rand je Seite')
txt(p,255,733,'Außenbreite: 490 einschließlich Rand')
txt(p,850,180,'SEITENSCHNITT · schematisch')
p.append('<path d="M840,250 H865 V400 Q865,410 875,410 L1020,415 L1155,410 Q1165,410 1165,400 V250 H1190" fill="none" stroke="#a96942" stroke-width="5"/>')
dv(p,820,250,410,'150')
txt(p,850,455,'Wände senkrecht')
txt(p,850,485,'Blech: Cu-DHP weich, 1,5')
txt(p,850,515,'Bodenradius innen: ca. 6')
txt(p,850,545,'Randradius innen: ca. 3')
txt(p,850,575,'Gefälle zur Mitte: 3–5')
txt(p,850,600,'Tiefe dort ca. 153–155')
txt(p,850,640,'Rand umlaufend auflegen;')
txt(p,850,665,'Boden passend unterstützen.')
txt(p,50,765,'Boden und Wände: ein Hauptbauteil. Vier Ecknähte hartgelötet, Laschen außen.')
txt(p,50,795,'Rand: mitgebogen; vier Stöße mit kleinen Kupferstreifen aus Verschnitt unterlegt.')
txt(p,50,835,'Geometrischer Inhalt: 39,6 l vor Radien/Gefälle. Ablaufgarnitur vor Lochschnitt auswählen.')
txt(p,50,870,'Kein Überlauf vorgesehen · keine Fertigungsfreigabe · praktische Dichtheit noch ungeprüft','small')
save(p,'ansichten_v1.svg')

p=start('Kupferspüle · Zuschnittprinzip v1', 'Kaufblech 1000 × 850 × 1,5 · Schema ohne Biegekorrektur, nicht als Schnittschablone verwenden')
s=.73; ox=55; oy=165
def rr(x,y,w,h,color): rect(p,ox+x*s,oy+y*s,w*s,h*s,color)
rr(0,0,1000,850,'#f0f2f0')
rr(200,205,600,440,'#edc7a7')
rr(200,55,600,150,'#dcaa80');rr(200,645,600,150,'#dcaa80')
rr(50,205,150,440,'#dcaa80');rr(800,205,150,440,'#dcaa80')
rr(25,205,25,440,'#aad3bb');rr(950,205,25,440,'#aad3bb')
rr(175,30,650,25,'#aad3bb');rr(175,795,650,25,'#aad3bb')
for x in (180,800):
    for y in (55,645): rr(x,y,20,150,'#e9c66a')
for y in (205,645): line(p,ox+200*s,oy+y*s,ox+800*s,oy+y*s,'fold')
for x in (200,800): line(p,ox+x*s,oy+205*s,ox+x*s,oy+645*s,'fold')
for y in (55,795): line(p,ox+200*s,oy+y*s,ox+800*s,oy+y*s,'fold')
for x in (50,950): line(p,ox+x*s,oy+205*s,ox+x*s,oy+645*s,'fold')
txt(p,310,445,'Boden · 600 × 440 nominell')
txt(p,330,270,'lange Wand · 150')
txt(p,330,695,'lange Wand · 150')
for x in (ox+125*s,ox+875*s):
    p.append(f'<text x="{x}" y="{oy+425*s}" text-anchor="middle" transform="rotate(-90 {x} {oy+425*s})">kurze Wand · 150 × 440</text>')
dh(p,ox,ox+1000*s,135,'1000 Kaufmaß');dv(p,810,oy,oy+850*s,'850')
txt(p,875,180,'RECHNUNG')
txt(p,875,215,'600 + 300 + 50 = 950')
txt(p,875,245,'440 + 300 + 50 = 790')
txt(p,875,285,'+ Reserve 50 / 60')
txt(p,875,315,'= 1000 × 850')
txt(p,875,365,'Braun: Wände / Boden')
txt(p,875,395,'Grün: Rand 25')
txt(p,875,425,'Gelb: Laschen-Rohzugabe')
txt(p,875,455,'Blau gestrichelt: Biegen')
txt(p,875,505,'Laschen: außen anlegen,')
txt(p,875,530,'ca. 10 Überlappung.')
txt(p,875,575,'Eckfreischnitte erst nach')
txt(p,875,600,'Kupferprobe festlegen!')
txt(p,875,645,'Randecken aus verlängerten')
txt(p,875,670,'langen Randstreifen.')
txt(p,875,710,'Graue Ecken liefern')
txt(p,875,735,'Proben / Hinterlegungen.')
txt(p,50,830,'Abgebildet: idealisierte Kreuzform. Biegeradien, Blechdicke und Hammerschlag verändern die Abwicklung.')
txt(p,50,865,'Endmaße nach Probe anreißen; Arbeitsreserve nicht vorab wegschneiden. Kaufblech rechnerisch 11,42 kg.','small')
save(p,'zuschnitt_v1.svg')

plan=escape((ROOT/'bauplan_v1.md').read_text())
page='''<!doctype html><html lang="de"><meta charset="utf-8"><title>Kupferspüle – Bauplan v1</title>
<style>body{max-width:1200px;margin:30px auto;padding:0 20px;background:#f5f1e9;color:#253740;font:17px/1.6 sans-serif}h1{margin-bottom:0}img{width:100%;background:white;margin:20px 0;box-shadow:0 2px 14px #0002}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:16px/1.6 sans-serif;background:white;padding:28px}strong{color:#834c2e}@media print{body{background:white}img{break-after:page;box-shadow:none}pre{font-size:11px}}</style>
<h1>Gehämmerte Kupferspüle</h1><p>Entwurf v1 · innen 600 × 440 × 150 mm · Biegen und Hartlöten</p>
<p><strong>Kaufvorschlag: 1000 × 850 × 1,5 mm Kupferblech, Cu-DHP weichgeglüht.</strong><br>25 mm Auflagerand angenommen. Endgültige Eckabwicklung durch Kupferprobe bestimmen.</p>
<img src="ansichten_v1.svg" alt="Bemaßte Draufsicht und Schnitt"><img src="zuschnitt_v1.svg" alt="Kreuzförmiger Zuschnitt mit Laschen und Rand"><pre>'''+plan+'</pre></html>'
(OUT/'bauplan_v1.html').write_text(page)
print('Kaufmaß 1000 × 850 × 1,5 mm; 11,424 kg; geometrischer Inhalt 39,6 l')
