#!/usr/bin/env python3
"""Infographies des carrousels jour-sans (js-) et regles-douloureuses (rd-). Charte : crème, encre, vert, menthe, jaune."""
import os
D = os.path.join(os.path.dirname(__file__), 'svg')
INK, GREEN, MINT, MINT2, YEL, CREAM = '#12301F', '#1F7A4F', '#CFE8D6', '#E7EFDC', '#FFD84A', '#FAF4E8'
F = 'font-family="Figtree,sans-serif"'
B = 'font-family="Bricolage Grotesque,Figtree,sans-serif" font-weight="800"'

def save(name, w, h, body, label):
    open(os.path.join(D, name), 'w').write(
        f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">{body}</svg>')

# 1. Courbe d'énergie sur une journée de travail (jour-sans, slide 2)
save('js-courbe.svg', 936, 430, f'''
<rect x="0" y="0" width="936" height="430" fill="none"/>
<text x="20" y="46" {B} font-size="40" fill="{INK}">Énergie</text>
<path d="M60,130 C200,110 330,120 430,172 S640,282 880,312 L880,350 L60,350 Z" fill="{MINT}"/>
<path d="M60,130 C200,110 330,120 430,172 S640,282 880,312" fill="none" stroke="{GREEN}" stroke-width="10" stroke-linecap="round"/>
<line x1="40" y1="350" x2="900" y2="350" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
<line x1="430" y1="112" x2="430" y2="350" stroke="{INK}" stroke-width="3" stroke-dasharray="3 12" stroke-linecap="round"/>
<circle cx="430" cy="172" r="17" fill="{YEL}" stroke="{INK}" stroke-width="5"/>
<rect x="266" y="62" width="328" height="58" rx="29" fill="{YEL}"/>
<text x="430" y="102" text-anchor="middle" {F} font-weight="800" font-size="34" fill="{INK}">La douleur monte</text>
<text x="110" y="402" text-anchor="middle" {F} font-weight="700" font-size="34" fill="{INK}">Matin</text>
<text x="430" y="402" text-anchor="middle" {F} font-weight="700" font-size="34" fill="{INK}">Midi</text>
<text x="800" y="402" text-anchor="middle" {F} font-weight="700" font-size="34" fill="{INK}">Fin de journée</text>
''', "Courbe d'énergie sur une journée de travail : elle baisse après midi, quand la douleur monte")

# 2. Ligne de flottaison : ce qu'on voit / ce qu'on ressent (jour-sans, slide 3)
wave = 'M0,214 ' + ' '.join(['q58,-26 117,0 t117,0'] * 4)
wave = 'M0,214 q58.5,-26 117,0 t117,0 t117,0 t117,0 t117,0 t117,0 t117,0 t117,0'
pill = lambda x, y, w, t, fill, col: (f'<rect x="{x}" y="{y}" width="{w}" height="64" rx="32" fill="{fill}"/>'
    f'<text x="{x + w/2}" y="{y + 43}" text-anchor="middle" {F} font-weight="700" font-size="34" fill="{col}">{t}</text>')
save('js-surface.svg', 936, 440, f'''
<text x="10" y="52" {B} font-size="40" fill="{INK}">Ce qu'on voit</text>
{pill(0, 84, 250, "Un sourire", MINT, INK)}{pill(270, 84, 290, "Des réponses", MINT, INK)}{pill(580, 84, 356, "Un mail envoyé", MINT, INK)}
<path d="{wave} L936,440 L0,440 Z" fill="{INK}"/>
<text x="10" y="292" {B} font-size="40" fill="{CREAM}">Ce qu'on ressent</text>
{pill(0, 324, 250, "Douleur", YEL, INK)}{pill(270, 324, 250, "Fatigue", YEL, INK)}{pill(540, 324, 250, "Tension", YEL, INK)}
''', "Ligne de flottaison : au-dessus ce qu'on voit, au-dessous ce qu'on ressent")

# 3. Minuteur de 5 minutes, 3 gestes (jour-sans, slide 4)
import math
cx, cy, r = 190, 190, 128
a = 2 * math.pi * 5 / 60  # 5 minutes sur 60
x2, y2 = cx + r * math.sin(a), cy - r * math.cos(a)
step = lambda n, y, t: (f'<circle cx="500" cy="{y}" r="36" fill="{YEL}"/><text x="500" y="{y + 15}" text-anchor="middle" {B} font-size="44" fill="{INK}">{n}</text>'
    f'<text x="560" y="{y + 15}" {F} font-weight="700" font-size="44" fill="{INK}">{t}</text>')
save('js-minuteur.svg', 936, 380, f'''
<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CREAM}" stroke="{MINT}" stroke-width="34"/>
<path d="M{cx},{cy - r} A{r},{r} 0 0 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{GREEN}" stroke-width="34" stroke-linecap="round"/>
<text x="{cx}" y="{cy + 14}" text-anchor="middle" {B} font-size="64" fill="{INK}">5 min</text>
<line x1="500" y1="90" x2="500" y2="290" stroke="{INK}" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round"/>
{step(1, 90, "Quitter la pièce")}{step(2, 190, "Respirer")}{step(3, 290, "Revenir")}
''', "Minuteur de cinq minutes : quitter la pièce, respirer, revenir")

# 4. Un mois : journées tenues / journées qui sautent (rd, slide 4)
days = ['L', 'M', 'M', 'J', 'V']
skip = {(0, 2), (1, 0), (1, 1), (2, 3), (3, 1)}
cells = ''
for i, d in enumerate(days):
    cells += f'<text x="{i*182 + 84}" y="34" text-anchor="middle" {F} font-weight="700" font-size="32" fill="{INK}">{d}</text>'
for rw in range(4):
    for c in range(5):
        x, y = c * 182, 56 + rw * 80
        if (rw, c) in skip:
            cells += (f'<rect x="{x}" y="{y}" width="168" height="64" rx="18" fill="{YEL}"/>'
                      f'<path d="M{x+70},{y+22} l28,20 m0,-20 l-28,20" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
        else:
            cells += f'<rect x="{x}" y="{y}" width="168" height="64" rx="18" fill="{MINT}"/>'
save('rd-mois-semaines.svg', 936, 450, f'''
<g transform="translate(13,0)">{cells}</g>
<rect x="13" y="396" width="40" height="40" rx="12" fill="{MINT}"/><text x="66" y="427" {F} font-weight="700" font-size="32" fill="{INK}">Journée tenue</text>
<rect x="400" y="396" width="40" height="40" rx="12" fill="{YEL}"/><text x="453" y="427" {F} font-weight="700" font-size="32" fill="{INK}">Journée qui saute</text>
''', "Un mois de semaines de travail : quelques journées sautent à cause de la douleur")

# 5. Une page de carnet à remplir : date, intensité, effet au travail (rd, slide 7)
rows = ''
fill_n = [2, 4, 3]
for k in range(3):
    y = 120 + k * 104
    rows += f'<text x="30" y="{y + 40}" {F} font-weight="700" font-size="36" fill="{INK}">__ / __</text>'
    for d in range(5):
        on = d < fill_n[k]
        rows += f'<circle cx="{360 + d*54}" cy="{y + 28}" r="19" fill="{GREEN if on else CREAM}" stroke="{GREEN}" stroke-width="5"/>'
    rows += f'<line x1="660" y1="{y + 40}" x2="906" y2="{y + 40}" stroke="{INK}" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round"/>'
    if k < 2:
        rows += f'<line x1="24" y1="{y + 76}" x2="912" y2="{y + 76}" stroke="{MINT}" stroke-width="4"/>'
save('rd-carnet.svg', 936, 420, f'''
<rect x="0" y="0" width="936" height="420" rx="34" fill="#FFFDF8" stroke="{MINT}" stroke-width="4"/>
<text x="30" y="70" {B} font-size="38" fill="{GREEN}">Date</text>
<text x="360" y="70" {B} font-size="38" fill="{GREEN}">Intensité</text>
<text x="660" y="70" {B} font-size="38" fill="{GREEN}">Au travail</text>
<line x1="24" y1="92" x2="912" y2="92" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
{rows}
''', "Une page de carnet à remplir : la date, l'intensité de la douleur, l'effet au travail")
print('ok')
