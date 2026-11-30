from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
BG, BEIGE, GREEN, TALL = '#faf9f6', '#e5d4b3', '#a4c9a6', '#d1b992'
TITLES = ['L-Küche mit freiem Fenster', 'Zwei Zeilen + Ostspüle', 'Flaches U mit freiem Fenster', 'Geteilte Zeile + Arbeitstisch', 'Wohnküche mit freiem Fenster']
AREAS = ['0,54', '1,04', '0,75', '1,44', '1,80 bedingt']
def text(x,y,value,size=12,bold=False,color='#23302c'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{"bold" if bold else "normal"}" fill="{color}">{escape(value)}</text>'
def rect(x,y,w,h,color):
    return f'<rect x="{150+x*100:g}" y="{140+y*100:g}" width="{w*100:g}" height="{h*100:g}" fill="{color}" stroke="#987e56" stroke-width="1.5"/>'
def patch_for(filename,content):
    path=ROOT/filename
    if path.exists():
        return f'*** Update File: {path}\n@@\n'+''.join('-'+x+'\n' for x in path.read_text().splitlines())+''.join('+'+x+'\n' for x in content.splitlines())
    return f'*** Add File: {path}\n'+''.join('+'+x+'\n' for x in content.splitlines())
outputs={}
for i in range(1,6):
    west = i in (1,3)
    drawing=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="650" viewBox="0 0 900 650">',f'<rect width="900" height="650" fill="{BG}"/>','<g font-family="DejaVu Sans, sans-serif">']
    drawing += [text(42,55,f'R2 · {i} · {TITLES[i-1]}',26,True),text(42,82,'Heizkörper berücksichtigt · Spüle aus Fensterzone verlegt',15),text(150,117,'4,24 m licht',14)]
    drawing += ['<text x="65" y="300" font-size="14" fill="#23302c" transform="rotate(-90 65 300)">3,14 m licht</text>']
    drawing += ['<rect x="272" y="140" width="190" height="60" fill="#f5e9df" stroke="#b68666" stroke-dasharray="4 3"/>','<rect x="297" y="148" width="138" height="12" rx="3" fill="#d7bda8"/>']
    drawing += [text(279,179,'Heizkörper · Maße offen',11),text(289,194,'Reserve: keine Möbel',10)]
    drawing += [rect(0,0,.6,.6,BEIGE if west else GREEN),rect(.6,0,.6,.6,BEIGE),rect(3.14,0,.5,.6,TALL),rect(3.64,0,.6,.6,TALL)]
    if west:
        drawing += [rect(0,.6,.6,.6,BEIGE)]
        if i==1:
            drawing += [rect(0,1.2,.6,.6,GREEN),rect(0,1.8,.6,.3,GREEN)]
        else:
            drawing += [rect(0,1.2,.6,.45,GREEN),rect(0,1.65,.6,.4,BEIGE),rect(.6,1.65,.6,.4,GREEN),rect(1.2,1.65,.6,.4,GREEN)]
    else:
        drawing += [rect(3.64,.6,.6,.6,BEIGE),rect(3.64,1.2,.6,.6,GREEN)]
    if i==2:
        drawing += [rect(.96,2.69,.7,.45,GREEN),text(252,435,'70 × 45',11)]
    if i==4:
        drawing += [rect(1.25,1.6,1.2,.6,GREEN),text(282,326,'Arbeitstisch',11,True),text(279,343,'1,20 × 0,60 m',10)]
    drawing += ['<g fill="none" stroke="#343e39" stroke-width="2"><circle cx="240" cy="170" r="14"/><circle cx="240" cy="170" r="7"/>']
    sx,sy=(163,213) if west else (527,213)
    drawing += [f'<rect x="{sx}" y="{sy}" width="34" height="34" rx="7"/></g>']
    drawing += ['<g fill="none" stroke="#323b38" stroke-width="8" stroke-linecap="square"><path d="M150 140 H282 M450 140 H574 M150 140 V357 M150 448 V454 M150 454 H322 M406 454 H574 M574 140 V339 M574 430 V454"/></g>','<line x1="282" y1="140" x2="450" y2="140" stroke="#4f9bc3" stroke-width="8"/>','<g fill="none" stroke="#687d80" stroke-width="2" stroke-dasharray="5 5"><path d="M150 448 H241 M150 357 A91 91 0 0 1 241 448"/><path d="M406 454 V538 M322 454 A84 84 0 0 0 406 538"/><path d="M574 339 H483 M574 430 A91 91 0 0 1 483 339"/></g>']
    drawing += [text(315,133,'Fenster 1,68 m',12,color='#2c759b'),text(212,220,'Kochfeld',12),text(470,172,'Vorrat 50',9),text(520,172,'Kühlen',10),text(216 if west else 455,240,'Spüle*',12),text(70,470,'Treppe',12),text(325,561,'Wohnen',12),text(605,461,'Flur',12)]
    if i==1:
        drawing += [text(230,307,'0,90 m Westplatte',12),text(265,370,'Mitte frei',13)]
        notes=['L Nordwest + West','Westplatte 0,90 × 0,60 m','= ca. 0,54 m² freie Platte','Nur wenig freie Arbeitsfläche.','Westende 7 cm vor Türhülle.']
    elif i==2:
        drawing += [text(280,307,'2,09 m Arbeitsgasse',13),text(275,328,'Nordfront bis Südblock',11)]
        notes=['Nord unterbrochen + Südblock','Ostspüle mit 0,60 m Ablage','= ca. 1,04 m² freie Platte','Südblock nur 70 × 45 cm.','Türreserven nur 5 / 6 cm.']
    elif i==3:
        drawing += [text(265,270,'1,05 m Gasse',12),text(215,329,'Flügel 1,20 × 0,40',10),text(330,407,'Südquerweg 1,09 m',11)]
        notes=['West 0,45 m freie Länge','Flügel 1,20 × 0,40 m','= ca. 0,75 m² freie Platte','Flügel flach, Sondertiefe.','Zwei Ecken nicht gerechnet.']
    elif i==4:
        drawing += [text(300,279,'Nord 1,00 m',12),text(285,405,'Süd 0,94 m',12),text(406,302,'1,19 m Ost',11)]
        notes=['Nord + Ost: 0,72 m²','Tisch: +0,72 m²','= ca. 1,44 m² freie Platte','Ostzeile → Tisch: 1,19 m.','Osttür offen: 0,88 m.']
    else:
        drawing += [text(270,307,'Küchenmitte frei',13),text(430,480,'Wohnbereich ⑤+⑥ · Schema ohne Maßstab',12),'<rect x="430" y="498" width="150" height="40" fill="#a4c9a6" stroke="#987e56"/><rect x="600" y="498" width="50" height="40" fill="#d1b992" stroke="#987e56"/>',text(438,523,'Platte 1,80 × 0,60 m',12),text(610,523,'60er',12),text(430,557,'Lage/Wege unvermessen; Öffnung nur Option.',11),text(430,578,'Öffnungsbreite und Statik unbestimmt.',11)]
        notes=['Küche: 0,72 m² freie Platte','Wohnraum optional: +1,08 m²','= ca. 1,80 m² nur bedingt','Bestandsöffnung gezeichnet.','Keine feste Durchbruchbreite.']
    drawing += [text(610,160,'Entwurfsmaße / Grenzen',15,True)]
    drawing += [text(610,186+j*22,n,12) for j,n in enumerate(notes)]
    drawing += [text(610,314,'Reserve 1,90 × 0,60 m:',12,True),text(610,335,'x=1,22–3,12 m frei.',12),text(610,356,'Kein Heizkörper-Aufmaß.',12),text(610,377,'Tatsächliche Breite kann',12),text(610,398,'größer sein → aufmessen.',12)]
    if i!=5:
        drawing += [text(610,500,'Grün: freie Platte',12),text(610,520,'Beige: Möbel/Geräte',12),text(610,540,'Rosé: freie Entwurfsreserve',12)]
    drawing += [text(42,604,'Entwurf · Anschlüsse/Brüstung ungeprüft',14,True),text(42,628,'Quelle: gaiberg122_eg.svg (02.11.2026), Raum ③; Heizkörper: User-Angabe 30.11.2026; * Spüle neu, Anschluss offen.',10),'</g></svg>']
    outputs[f'r2-{i}.svg']='\n'.join(drawing)
    lines=[f'R2 · {i}: {TITLES[i-1]}; Konzeptrevision mit unterbrochener Nordzeile, keine Montageplanung.',
           'Bestand: Küche 4,24 × 3,14 m, Fenster x=1,32–3,00 m und drei Türen wie Original; Koordinaten x links, y oben, Meter.',
           'Heizkörper laut User unter Fenster; Maße/Ventil unbekannt. Reserve x=1,22–3,12/y=0–0,60 komplett frei von Möbeln, Platte, Spüle/Geräten und Hängeschränken.',
           'Reserve 1,90 × 0,60 m ist Entwurfsannahme, kein Heizkörpermaß/Herstellerabstand; tatsächlicher Heizkörper kann breiter sein, Aufmaß zwingend.',
           'Nordwest x=0,60–1,20/y=0–0,60: 60er Kochfeld. Nordost x=3,14–3,64: 50er Vorrats-Hochschrank; x=3,64–4,24: 60er Kühlen, jeweils 0,60 m tief.',
           'Nordost beginnt 0,02 m östlich der Reserve; dies ist eine Konzeptreserve, tatsächliche Seiten-/Montageabstände offen.']
    if west:
        lines+=['Nordwestecke x=0–0,60/y=0–0,60: Eckzone, nicht als freie Platte gerechnet; West x=0–0,60/y=0,60–1,20: 60er Spüle, Anschlusslage nur Entwurf.']
    else:
        lines+=['Nordwest x=0–0,60/y=0–0,60: 60er freie Platte. Ost x=3,64–4,24/y=0,60–1,20: 60er Spüle; y=1,20–1,80: 60er freie Platte, Anschlusslage nur Entwurf.']
    if i==1:
        lines+=['West y=1,20–1,80: 60er freie Platte; y=1,80–2,10: 30er freie Platte; Tiefe jeweils 0,60 m.',
                'Freie Platte: 0,90 × 0,60 = ca. 0,54 m²; Ecke/Spüle/Kochfeld/Hochschränke ausgeschlossen.',
                'Stauraum: Kochfeld, Spüle, 60er+30er Unterschrank und Eckzone; 50er Vorrat und 60er Kühlen. Heizkörper verdrängt die früheren Nord-Unterschränke.',
                'Wege: vor Westfront 4,24−0,60=3,64 m bis Ostwand; freie Mitte. Westende y=2,10 hält nur 0,07 m vor Westtürhülle y=2,17.']
    elif i==2:
        lines+=['Südblock x=0,96–1,66/y=2,69–3,14: 0,70 × 0,45 m freie Platte, flacher Sondermaß-Unterschrank; keine Insel.',
                'Freie Platte: Nord 0,60×0,60 + Ost 0,60×0,60 + Süd 0,70×0,45 = 1,035 ≈ 1,04 m² ohne Spüle/Kochfeld/Hochschränke.',
                'Stauraum: vier 60er Unterschränke inklusive Spüle/Kochfeld, flacher 70er Südblock, 50er Vorrat und 60er Kühlen; weniger Nord-Stauraum durch Heizkörper.',
                'Wege: Nordfront bis Südblock 2,69−0,60=2,09 m; rechts des Blocks bis Ostfront 3,64−1,66=1,98 m; nur 5 cm neben Westschwenk und 6 cm vor Südöffnung.']
    elif i==3:
        lines+=['West freie Platte y=1,20–1,65: 45er Modul, 0,60 m tief; Ecke y=1,65–2,05 nicht gerechnet. Flügel x=0,60–1,80/y=1,65–2,05: zwei flache 60er, Tiefe0,40 m Sondermaß.',
                'Freie Platte: West 0,45×0,60 + Flügel 1,20×0,40 = ca. 0,75 m²; beide Ecken/Spüle/Kochfeld/Hochschränke ausgeschlossen.',
                'Stauraum: Kochfeld, Spüle, 45er West, zwei flache 60er, zwei Eckzonen, 50er Vorrat und 60er Kühlen; weniger Nord-Stauraum durch Heizkörper.',
                'Wege: Nordfront bis Flügel 1,65−0,60=1,05 m; Südquerweg 3,14−2,05=1,09 m; Flügel bis offener Osttür 3,33−1,80=1,53 m; Westende 0,12 m vor Westhülle.']
    elif i==4:
        lines+=['Arbeitstisch x=1,25–2,45/y=1,60–2,20: 1,20 × 0,60 m, verschiebbar und ohne Anschlüsse; keine Sitzplätze.',
                'Freie Platte: Nord 0,60×0,60 + Ost 0,60×0,60 + Tisch 1,20×0,60 = ca. 1,44 m² ohne Spüle/Kochfeld/Hochschränke.',
                'Stauraum: vier 60er Unterschränke inklusive Spüle/Kochfeld, 50er Vorrat und 60er Kühlen; Tisch offen; Heizkörper verringert Nord-Stauraum.',
                'Wege: Nordfront bis Tisch1,00 m; Süd0,94 m; Westwand1,25 m; Ostplattenfront3,64−2,45=1,19 m; offene Osttürblattspitze3,33−2,45=0,88 m.']
    else:
        lines+=['Wohnraum unvermessenes Schema: Kommode1,80 × 0,60 m mit drei60er Unterschränken plus60er Hochschrank; Lage und Wege offen, im Bild außerhalb Südtürschwenk.',
                'Freie Platte: Küche Nord0,60×0,60 + Ost0,60×0,60 =0,72 m²; Wohnen bedingt1,80×0,60=1,08 m²; bedingt gesamt1,80 m² ohne Spüle/Kochfeld/Hochschränke.',
                'Stauraum: Küche vier60er Unterschränke inkl. Spüle/Kochfeld,50er Vorrat+60er Kühlen; Wohnen bedingt drei60er+ein60er Hochschrank. Weniger Nord-Stauraum durch Heizkörper.',
                'Wege: Küchenmitte frei, vor Ostfront bis Westwand3,64 m; Wohnraumwege nicht vermessen. Bestandsöffnung bleibt; breitere Öffnung/Verbindung⑤+⑥ nur Option, Breite/Statik/Stellplatz offen.']
    lines+=['Türfreiheit: Westhülle x=0–0,91/y=2,17–3,08 und Osthülle x=3,33–4,24/y=1,99–2,90 möbelfrei; Ost oben nach innen, Süd rechts nach außen angeschlagen.',
            'Stil/Vorteil: helle, ruhige Fronten; Fenster und Heizkörper bleiben zugänglich, Grundidee erhalten. Keine Heizkörperversetzung oder Verkleidung geplant.',
            'Nachteile: weniger feste Arbeits-/Stauraumfläche, keine durchgehende Nordplatte; neue Spülenlage verlangt Leitungsprüfung; bei Flügel/Tisch offene Geräte und Engstellen beachten.',
            'Abhängigkeiten: Heizkörper inklusive Ventil/Abständen, Fensterflügel/Brüstung, Anschlüsse, Geräteöffnungen und Beschläge aufmessen; keine belegte Verbesserung gegenüber heutiger Küche.']
    outputs[f'r2-{i}.txt']='\n'.join(lines)+'\n'
print('*** Begin Patch\n'+''.join(patch_for(n,c) for n,c in outputs.items())+'*** End Patch')
